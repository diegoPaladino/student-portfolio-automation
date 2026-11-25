"""Layout e composicao compartilhados, exclusivamente com dados sinteticos."""
import copy
import io
from PIL import Image
from test_core import local, student
from test_templates import background
from src import core, pedagogy
from src.template_editor import model
from src.rendering import typography
from src.rendering.preview import layout_template, region_layers, render_preview


def draft():
    result=model.new_template(model.import_background(background((1080,1800))),4,'SINTETICO')
    result['regions']=[dict(id='text',type='caption',x=.1,y=.1,width=.35,height=.01,
        source={'kind':'literal','text':'Uma descoberta sintetica. '*12},text_style=typography.preset('caption'))]
    return result


def test_auto_height_manual_recalculation_and_fixed_font(local):
    data=draft();original=copy.deepcopy(data)
    fitted,metrics,warnings=layout_template(data)
    r=fitted['regions'][0]
    assert r['height']>data['regions'][0]['height']
    assert r['text_style']==data['regions'][0]['text_style']
    assert all(r[k]==data['regions'][0][k] for k in ('x','y','width','source'))
    assert data==original and not warnings
    data['regions'][0]['auto_height']=False
    manual,_,warnings=layout_template(data)
    assert manual['regions'][0]['height']==.01 and any('excede' in w for w in warnings)
    data['regions'][0]['auto_height']=True
    assert layout_template(data)[0]['regions'][0]['height']==r['height']
    data['regions'][0]['y']=.99
    bounded,_,warnings=layout_template(data)
    assert bounded['regions'][0]['height']<=.010001 and any('limite da arte' in w for w in warnings)


def test_transparency_layers_final_equivalence_and_allowed_overlap(local):
    data=draft();data['regions'][0]['source']['text']='TITULO SINTETICO'
    data['regions'][0]['type']='title'
    # Ilustracao sintetica colorida; texto pode ficar sobre ela.
    artwork=io.BytesIO();Image.new('RGB',(1080,1800),'#cceedd').save(artwork,format='PNG')
    data['background']=model.import_background(artwork.getvalue())
    fitted,layers,warnings=region_layers(data)
    layer=layers['text'];assert layer.getpixel((0,0))[3]==0
    expected=Image.new('RGBA',(1080,1800),'#cceedd')
    expected.alpha_composite(layer,(108,180))
    final,_=render_preview(data)
    assert final.tobytes()==expected.convert('RGB').tobytes()
    assert not any('excede' in w for w in warnings)
    second=copy.deepcopy(data['regions'][0]);second['id']='overlap';data['regions'].append(second)
    assert any('sobreposição' in w for w in region_layers(data)[2])
    model.save_template(data)  # Colisao informativa, nunca bloqueia.
    data['regions'][0]['text_style']['background']='#abcdef'
    assert region_layers(data)[1]['text'].getpixel((0,0))==(171,205,239,255)


def test_personalization_precedence_literal_and_shared_template(local):
    data=draft();sid=student(local);core.save_student('101','OUTRA SINTETICA')
    other=core.rows('SELECT id FROM students WHERE id<>?',(sid,))[0]['id']
    r=data['regions'][0];r['source']={'kind':'pedagogical','field_id':'P04.caption_1'}
    pedagogy.save_text('P04.caption_1','Global para ______. codigo______literal',None)
    pedagogy.save_text('P04.caption_1','Individual para ______.',sid)
    original=copy.deepcopy(data)
    assert layout_template(data,sid)[1]['text']['text']=='Individual para CRIANCA.'
    assert layout_template(data,other)[1]['text']['text']=='Global para OUTRA. codigo______literal'
    assert '______' in layout_template(data)[1]['text']['text']
    r['source']={'kind':'literal','text':'______ literal'}
    assert layout_template(data,sid)[1]['text']['text']=='______ literal'
    assert pedagogy.personalize('a______b ______ ___','NOME',['______'])=='a______b NOME ___'
    r['source']=original['regions'][0]['source']
    fitted,_,_=layout_template(data,sid)
    saved=model.save_template(fitted)
    assert saved['regions'][0]['source']==r['source']
    assert 'CRIANCA' not in (model.template_dir()/(saved['id']+'.json')).read_text(encoding='utf-8')
    assert model.load_template(saved['id'])==saved
    assert pedagogy.resolve_text('P04.caption_1',sid)[0]=='Individual para ______.'
    assert pedagogy.resolve_text('P04.caption_1',other)[0].startswith('Global')


def test_legacy_and_width_line_metrics(local):
    data=draft();data['schema_version']=1
    first,metrics,_=layout_template(data)
    data['regions'][0]['width']=.7
    second,wider,_=layout_template(data)
    assert second['regions'][0]['height']<first['regions'][0]['height']
    data['regions'][0]['text_style'].update(wrap=False)
    assert any('excede' in w for w in layout_template(data)[2])
    data['regions'][0]['text_style'].update(wrap=True)
    saved=model.save_template(data)
    assert saved['schema_version']==2 and model.load_template(saved['id'])==saved
