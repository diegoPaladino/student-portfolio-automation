"""Editable layout drafts; local edge-density heuristic, never semantic recognition."""
import copy
import math
import uuid
from PIL import Image, ImageFilter, ImageOps, ImageStat
from src import core, pedagogy
from src.rendering import typography
from src.template_editor import model


def overlaps(a, b, gap=.009):
    return (a['x'] < b['x'] + b['width'] + gap and b['x'] < a['x'] + a['width'] + gap
            and a['y'] < b['y'] + b['height'] + gap and b['y'] < a['y'] + a['height'] + gap)


def generate(template, protected=(), contrast_aware=False):
    """Preserve all existing regions; return a new draft and unresolved fields."""
    model.validate_template(template)
    for box in protected:
        model.validate_box(box)
    draft = copy.deepcopy(template)
    fields = pedagogy.text_fields(draft['project_id'])
    requirements = core.rows('SELECT id FROM requirements WHERE project_id=? ORDER BY id', (draft['project_id'],))
    ratio = draft['background']['width'] / draft['background']['height']
    page_height = 1080 / ratio
    with Image.open(model.background_path(draft['background']['file'])) as source:
        luminance = ImageOps.exif_transpose(source).convert('L').resize((80,120))
        edges = luminance.filter(ImageFilter.FIND_EDGES)
    occupied = list(draft['regions']) + list(protected)
    notices = []

    def put(kind, source, width, height, target, low, high, style=None, left=.04, right=.96):
        best = None
        for yi in range(math.ceil(low*200), math.floor((high-height)*200)+1, 3):
            y = yi/200
            for xi in range(math.ceil(left*200), math.floor((right-width)*200)+1, 3):
                box = dict(x=xi/200, y=y, width=width, height=height)
                if any(overlaps(box, r) for r in occupied):
                    continue
                crop = edges.crop((round(box['x']*80),round(y*120),max(round(box['x']*80)+1,round((box['x']+width)*80)),max(round(y*120)+1,round((y+height)*120))))
                score = ImageStat.Stat(crop).mean[0] + 85*abs(y-target) + 12*abs(box['x']+width/2-.5)
                dark_fraction=0
                if contrast_aware and kind in ('body_text','caption'):
                    sample=luminance.crop((round(box['x']*80),round(y*120),max(round(box['x']*80)+1,round((box['x']+width)*80)),max(round(y*120)+1,round((y+height)*120))))
                    histogram=sample.histogram()
                    dark_fraction=sum(histogram[:145])/max(1,sum(histogram))
                    score+=dark_fraction*1200
                if best is None or score < best[0]:
                    best = score, box, dark_fraction
        if best is None:
            return None
        region = dict(id=uuid.uuid4().hex,type=kind,**best[1],source=source,fit='contain',
                      focus_x=.5,focus_y=.5,zoom=1,shape='circle' if draft['project_id']==0 and kind=='photo' else 'rect',
                      auto_height=False,text_style=style or {})
        if contrast_aware and kind in ('body_text','caption') and best[2]>.015:
            region['text_style']=dict(region['text_style'],background='#fff4dc')
        draft['regions'].append(region)
        occupied.append(region)
        return region

    def text(field, cursor, high=.96, width=.82, left=.04, right=.96):
        existing = next((r for r in draft['regions'] if r['source'].get('field_id')==field['id']),None)
        if existing:
            return existing
        style = typography.preset(field['type'])
        style['font_size'] = min(style['font_size'],43 if field['type']=='title' else 26)
        style['align'] = 'center' if field['type'] in ('title','subtitle','student_name') else 'left'
        value, _ = pedagogy.resolve_text(field['id'])
        if field['type'] in ('title','subtitle'): value=value.upper()
        if field['type']=='student_name': value='CRIANÇA DEMONSTRATIVA'
        for w in (width, .9) if width==.82 else (width,):
            h = (typography.text_metrics(value,style,round(w*1080))['required_height']+10)/page_height
            placed = put(field['type'],dict(kind='pedagogical',field_id=field['id']),w,max(.018,h),cursor,cursor,high,style,left,right)
            if placed:
                return placed
        notices.append('Sem espaço legível para '+pedagogy.field_label(field['id']))
        return None

    cursor = .035
    # The header order is mandatory; existing manual coordinates are never moved.
    for key in ('heading','title','subtitle','student_name','introduction'):
        field = next((f for f in fields.values() if f['id'].endswith('.'+key)),None)
        if not field:
            continue
        region = text(field,cursor,.65)
        if not region or region['y'] < cursor-.001:
            notices.append('Cabeçalho sem espaço ou fora de ordem; ajuste manual necessário.')
            if not template['regions']: return copy.deepcopy(template),notices
            if not region: continue
        cursor = max(cursor,region['y'] + region['height'] + .012)
    call=next((f for f in fields.values() if f['id'].endswith('.individual_call')),None)
    if call:
        region=text(call,cursor,.78)
        if region: cursor=max(cursor,region['y']+region['height']+.012)
    highlight=next((f for f in fields.values() if f['id'].endswith('.highlight')),None)
    reserve=0
    if highlight:
        value,_=pedagogy.resolve_text(highlight['id'])
        style=typography.preset(highlight['type']);style['font_size']=min(style['font_size'],26)
        reserve=(typography.text_metrics(value,style,round(.82*1080))['required_height']+10)/page_height+.012
    remaining = max(.01,.94-cursor-reserve)
    columns = 1 if len(requirements)==1 else 3 if len(requirements)>=5 else 2
    rows = math.ceil(len(requirements)/columns) if requirements else 0
    slot_h = remaining/max(1,rows)
    for index, requirement in enumerate(requirements):
        old = next((r for r in draft['regions'] if r['type']=='photo' and model.resolve_requirement(r['source']['requirement_id'])['id']==requirement['id']),None)
        if old:
            continue
        caption = next((f for f in fields.values() if f['id'].endswith('.caption_'+str(index+1))),None)
        max_width=.28 if columns==3 else .42 if columns==2 else .60
        cap_h=0
        if caption:
            caption_text,_=pedagogy.resolve_text(caption['id'])
            caption_style=typography.preset(caption['type']);caption_style['font_size']=min(caption_style['font_size'],26)
            cap_h=(typography.text_metrics(caption_text,caption_style,round(max_width*1080))['required_height']+20)/page_height
        # Reserve measured caption space before sizing the evidence region.
        # A contain-fit photo can use a wider/shorter box without cropping evidence.
        w=max_width
        h=max(.025,min(w*ratio*4/3,slot_h-cap_h-.035))
        low = cursor+(index//columns)*slot_h
        cell_width=(.92-(columns-1)*.02)/columns
        left=.04+(index%columns)*(cell_width+.02)
        right=left+cell_width
        photo = put('photo',dict(kind='approved_photo',requirement_id=requirement['id']),w,h,low,low,min(.96,low+slot_h-cap_h),left=left,right=right)
        if not photo and template['regions']:
            # A persisted partial layout can have useful space before the body.
            # Add missing photos there without moving any manual region.
            for fallback_width in (.34,.28,.22):
                photo=put('photo',dict(kind='approved_photo',requirement_id=requirement['id']),fallback_width,fallback_width*ratio*4/3,low,.035,.96)
                if photo:
                    notices.append('Fotografia '+requirement['id']+' inserida em área livre; confira a proximidade da legenda.')
                    break
        if not photo:
            notices.append('Sem espaço para fotografia '+requirement['id'])
        elif caption:
            text(caption,photo['y']+photo['height']+.01,min(.97,low+slot_h),w,left,right)
    if highlight: text(highlight,.95-reserve,.98)
    model.validate_template(draft)
    return draft, notices
