"""Paginated artwork PDF with a Unicode searchable, embedded-font text layer."""
import io
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader


def save_pdf(path, pages, scenes):
    fonts=Path(__file__).resolve().parents[2]/'web/fonts'
    for name,file in [('DIPE-Nunito','nunito.ttf'),('DIPE-Fredoka','fredoka.ttf'),('DIPE-Bree','breeserif.ttf')]:
        if name not in pdfmetrics.getRegisteredFontNames():pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
    pdf=canvas.Canvas(str(path),pageCompression=1)
    pdf.setTitle('Individual pedagogical portfolio 2026')
    pdf.setAuthor('Portfolio Studio')
    for image,scene in zip(pages,scenes):
        scale=.5;w,h=image.width*scale,image.height*scale
        pdf.setPageSize((w,h))
        encoded=io.BytesIO();image.save(encoded,format='JPEG',quality=88,optimize=True)
        pdf.drawImage(ImageReader(encoded),0,0,w,h)
        # Visual typography is canonical artwork; invisible Unicode text preserves
        # search/copy without introducing a second divergent visible composition.
        for item in scene['text']:
            box=item['box'];kind=item['type']
            face='DIPE-Fredoka' if kind in ('title','subtitle','student_name') else 'DIPE-Bree' if kind=='highlight' else 'DIPE-Nunito'
            text=pdf.beginText(box['x']*w,(1-box['y'])*h-12)
            text.setFont(face,12);text.setTextRenderMode(3)
            for line in item['text'].splitlines():text.textLine(line)
            pdf.drawText(text)
        pdf.showPage()
    pdf.save()
