import pathlib
import sys

from pptx import Presentation
from pptx.util import Inches

HERE = pathlib.Path(__file__).resolve().parent
PPTX = HERE.parent / '第6周-AI应用与Agent.pptx'
EXPECTED = 15


def check():
    errors = []
    if not PPTX.exists():
        return [f'missing pptx: {PPTX}']
    prs = Presentation(PPTX)
    if len(prs.slides) != EXPECTED:
        errors.append(f'slide count {len(prs.slides)} != {EXPECTED}')
    tol = Inches(0.02)
    for idx, slide in enumerate(prs.slides, 1):
        if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame.text.strip():
            errors.append(f'slide {idx}: missing speaker notes')
        for shape in slide.shapes:
            if (shape.left < -tol or shape.top < -tol
                    or shape.left + shape.width > prs.slide_width + tol
                    or shape.top + shape.height > prs.slide_height + tol):
                errors.append(f'slide {idx}: shape out of bounds: {shape.name}')
    return errors


if __name__ == '__main__':
    problems = check()
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print('QA OK')
