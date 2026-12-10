"""ATCE: evaluate heterogeneous pixels below each line; never paint a text panel."""
import math
from PIL import Image, ImageDraw
from src.rendering import typography

INK='#30281f'
CREAM='#fff3d7'


def luminance(rgb):
    channels=[v/255 for v in rgb[:3]]
    linear=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in channels]
    return sum(a*b for a,b in zip(linear,(.2126,.7152,.0722)))


def ratio(a,b):
    first,second=sorted((luminance(a),luminance(b)))
    return (second+.05)/(first+.05)


def render_text(art, region, metrics, width, height):
    layer=Image.new('RGBA',(width,height))
    draw=ImageDraw.Draw(layer);style=region.get('text_style',{})
    page_height=art.height
    origin=(round(region['x']*1080),round(region['y']*page_height))
    report=[]
    target=3 if region['type'] in ('title','subtitle','student_name') else 4.5
    for i,line in enumerate(metrics['lines']):
        y=metrics['padding']+i*metrics['line_height']
        if y>=height:break
        length=typography.measure(line,None,metrics['face'],metrics['spacing'])
        x={'left':metrics['padding'],'center':(width-length)/2,'right':width-length-metrics['padding']}[style.get('align','left')]
        box=(origin[0]+int(x),origin[1]+int(y),origin[0]+min(width,math.ceil(x+length)),origin[1]+min(height,int(y+metrics['line_height'])))
        # Dense local samples preserve dark/light variation rather than averaging artwork.
        patch=art.crop(box).convert('RGB');patch.thumbnail((96,32))
        pixels=[patch.getpixel((x,y)) for y in range(patch.height) for x in range(patch.width)] or [(255,255,255)]
        scores={color:sorted(ratio(tuple(bytes.fromhex(color[1:])),pixel) for pixel in pixels) for color in (INK,CREAM)}
        color=max(scores,key=lambda c:scores[c][0]);score=scores[color][0]
        opposite=CREAM if color==INK else INK
        stroke=2 if score<target else 0
        # A narrow contrasting glyph outline is the last-resort treatment; no rectangles.
        if metrics['spacing']==0:
            draw.text((x,y),line,font=metrics['face'],fill=color,anchor='la',stroke_width=stroke,stroke_fill=opposite)
        else:
            cursor=x
            for char in line:
                draw.text((cursor,y),char,font=metrics['face'],fill=color,anchor='la',stroke_width=stroke,stroke_fill=opposite)
                cursor+=typography.advance(metrics['face'],char)+metrics['spacing']
        report.append(dict(line=i,color=color,minimum_background_ratio=round(score,3),target=target,
                           outlined=bool(stroke),outline_ratio=round(ratio((48,40,31),(255,243,215)),3) if stroke else None))
    return layer,report
