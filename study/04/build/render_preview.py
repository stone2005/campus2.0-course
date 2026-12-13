import os
import pathlib
import subprocess
import sys

import pypdfium2 as pdfium

HERE = pathlib.Path(__file__).resolve().parents[1]
PPTX = HERE / '第4周-全栈链路.pptx'
OUT = pathlib.Path(os.environ.get('PREVIEW_DIR', HERE / 'preview'))
PDF = OUT / 'deck.pdf'


def export_pdf():
    OUT.mkdir(parents=True, exist_ok=True)
    PDF.unlink(missing_ok=True)
    script = f'''
with timeout of 240 seconds
  tell application "Microsoft PowerPoint"
    close every presentation saving no
    delay 1
    open POSIX file "{PPTX}"
    delay 3
    save active presentation in POSIX file "{PDF}" as save as PDF
    close active presentation saving no
  end tell
end timeout
'''
    subprocess.run(['osascript', '-e', script], check=True)


def render(pages=None):
    export_pdf()
    pdf = pdfium.PdfDocument(str(PDF))
    total = len(pdf)
    if pages is None:
        pages = list(range(1, total + 1))
    for page_no in pages:
        if page_no < 1 or page_no > total:
            print(f'skip page {page_no}: only {total} pages')
            continue
        img = pdf[page_no - 1].render(scale=2).to_pil()
        img.save(OUT / f'p{page_no:02d}.png')
    print(f'rendered {len(pages)} pages to {OUT}')


if __name__ == '__main__':
    pages = [int(value) for value in sys.argv[1:]] or None
    render(pages)
