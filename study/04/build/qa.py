import os
import pathlib
import re
import sys

from pptx import Presentation
from pptx.util import Inches

ROOT = pathlib.Path(__file__).resolve().parents[3]
APP_ROOT = pathlib.Path(os.environ.get('APP_ROOT', ROOT.parent / 'app'))
HERE = pathlib.Path(__file__).resolve().parents[1]
PPTX = HERE / '第4周-全栈链路.pptx'
EXPECTED = int(os.environ.get('EXPECTED_SLIDES', '133'))
REF = re.compile(r'([\w./\-一-鿿]+\.(?:js|sql|conf|sh|service|md|py)):(\d+)(?:-(\d+))?')


def _check_toc(idx, slide):
    texts = [shape.text_frame.text.strip() for shape in slide.shapes
             if shape.has_text_frame]
    if '全课目录' not in texts:
        return []
    current = next((re.match(r'^(\d{2}) · ', text).group(1)
                    for text in texts if re.match(r'^(\d{2}) · ', text)), None)
    if not current:
        return [f'slide {idx}: TOC page missing chapter number']
    active = []
    for shape in slide.shapes:
        if not (Inches(4.5) < shape.width < Inches(6.5)
                and Inches(0.45) < shape.height < Inches(0.65)):
            continue
        try:
            if shape.fill.type == 1 and str(shape.fill.fore_color.rgb) == '1E4FA8':
                active.append(shape)
        except Exception:
            pass
    if len(active) != 1:
        return [f'slide {idx}: expected 1 highlighted TOC row, found {len(active)}']
    row = active[0]
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        if not (row.left < shape.left < row.left + Inches(0.8)):
            continue
        if abs(shape.top - row.top) > Inches(0.2):
            continue
        text = shape.text_frame.text.strip()
        if re.fullmatch(r'\d{2}', text):
            if text != current:
                return [f'slide {idx}: TOC highlight {text} != chapter {current}']
            return []
    return [f'slide {idx}: highlighted TOC row has no chapter number']


def check(path=PPTX):
    errors = []
    if not path.exists():
        return [f'missing pptx: {path}']
    prs = Presentation(path)
    if len(prs.slides) != EXPECTED:
        errors.append(f'slide count {len(prs.slides)} != {EXPECTED}')
    toc_pages = sum(
        1 for slide in prs.slides
        if any(shape.has_text_frame and shape.text_frame.text.strip() == '全课目录'
               for shape in slide.shapes)
    )
    if toc_pages != 9:
        errors.append(f'TOC pages {toc_pages} != 9')
    tolerance = Inches(0.02)
    for idx, slide in enumerate(prs.slides, 1):
        if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame.text.strip():
            errors.append(f'slide {idx}: missing speaker notes')
        errors.extend(_check_toc(idx, slide))
        for shape in slide.shapes:
            if (shape.left < -tolerance or shape.top < -tolerance
                    or shape.left + shape.width > prs.slide_width + tolerance
                    or shape.top + shape.height > prs.slide_height + tolerance):
                errors.append(f'slide {idx}: shape out of bounds: {shape.name}')
            if not shape.has_text_frame:
                continue
            text = shape.text_frame.text
            for match in REF.finditer(text):
                rel, start, end = match.group(1), int(match.group(2)), match.group(3)
                file_path = APP_ROOT / rel
                if not file_path.exists():
                    file_path = ROOT / rel
                if not file_path.exists():
                    errors.append(f'slide {idx}: missing file {rel}')
                    continue
                line_count = len(file_path.read_text(encoding='utf-8', errors='ignore').splitlines())
                if start > line_count or (end and int(end) > line_count):
                    errors.append(f'slide {idx}: line range {rel}:{match.group(2)}-{end} exceeds {line_count}')
    return errors


if __name__ == '__main__':
    problems = check()
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print('QA OK')
