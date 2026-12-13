import pathlib
import sys

from pptx import Presentation
from pptx.enum.text import PP_ALIGN

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import theme as T
import helpers as H

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / '第4周-全栈链路.pptx'


def _render(slide, spec):
    kind = spec['kind']
    if kind == 'cover':
        H.add_cover(slide, spec['page'], spec['total'])
        if spec.get('notes'):
            H.add_note(slide, spec['notes'])
        return
    if kind == 'section':
        return  # handled before slide creation
    if kind == 'custom':
        H.add_base(slide, spec['page'], spec['total'], spec.get('act_label', '全栈链路'))
        H.add_title(slide, spec['title'], spec.get('subtitle', ''), spec.get('number'))
        spec['draw'](slide, spec)
        if spec.get('notes'):
            H.add_note(slide, spec['notes'])
        return
    H.add_base(slide, spec['page'], spec['total'], spec.get('act_label', '全栈链路'))
    H.add_title(slide, spec['title'], spec.get('subtitle', ''), spec.get('number'))
    if kind == 'code':
        code_lines = spec['code'].splitlines()
        show_bullets = bool(spec.get('bullets')) and len(code_lines) <= 13
        code_h = min(4.35, 0.42 + len(code_lines) * 0.225) if show_bullets else 4.35
        H.add_code_block(slide, 0.6, 1.85, 8.2, code_h, spec['code'],
                         spec.get('highlights', ()), spec.get('annotations', ()),
                         spec.get('path_label', ''))
        if show_bullets:
            H.add_bullets(slide, 0.62, 1.85 + code_h + 0.22, 8.15,
                          max(0.5, 6.3 - (1.85 + code_h + 0.22)), spec['bullets'], size=11.5)
    elif kind == 'table':
        H.add_table(slide, 0.6, 1.85, 12.1, spec.get('table_h', 4.6),
                    spec['rows'], spec['col_widths'], font_size=spec.get('font_size', 10.6))
    elif kind == 'bullets':
        H.add_bullets(slide, 0.6, 1.85, spec.get('bullets_w', 7.2), 4.9,
                      spec['bullets'], size=spec.get('bullet_size', T.BODY_PT))
        if spec.get('panel'):
            px, py, pw, ph = spec.get('panel_rect', (8.1, 1.85, 4.6, 4.9))
            H.add_round_rect(slide, px, py, pw, ph, fill=T.PANEL, line=T.BORDER, radius=0.04)
            H.add_text(slide, px + 0.25, py + 0.2, pw - 0.5, 0.3,
                       spec['panel'].get('title', ''), 14.0, T.DARK_BLUE, bold=True)
            H.add_bullets(slide, px + 0.25, py + 0.62, pw - 0.5, ph - 0.8,
                          spec['panel'].get('items', []), size=11.5, gap=0.08)
    if spec.get('takeaway'):
        H.add_round_rect(slide, 0.6, 6.55, 12.1, 0.42, fill=T.INFO, line=None, radius=0.3)
        H.add_text(slide, 0.85, 6.62, 11.6, 0.28, spec['takeaway'], 11.5,
                   T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)
    if spec.get('notes'):
        H.add_note(slide, spec['notes'])


def _toc_entries(slides):
    total = len(slides)
    sections = [(idx, spec) for idx, spec in enumerate(slides, 1)
                if spec.get('kind') == 'section']
    if not sections:
        return [], (3, total), (total - 1, total)
    demo_start = next(
        (idx for idx, spec in enumerate(slides, 1)
         if str(spec.get('act_label', '')).startswith('演示')),
        total - 1,
    )
    opening = (3, sections[0][0] - 1)
    entries = []
    for pos, (idx, spec) in enumerate(sections):
        end = sections[pos + 1][0] - 1 if pos + 1 < len(sections) else demo_start - 1
        title = spec['title'].split('：')[0]
        if spec['number'] == '05':
            title = '请求链路'
        entries.append((spec['number'], title, idx, end))
    return entries, opening, (demo_start, total)


def build(slides, out=OUT):
    prs = Presentation()
    prs.slide_width = T.SLIDE_W
    prs.slide_height = T.SLIDE_H
    total = len(slides)
    toc, opening, demo = _toc_entries(slides)
    for idx, spec in enumerate(slides, start=1):
        spec = dict(spec)
        spec['page'] = idx
        spec['total'] = total
        if spec['kind'] == 'section':
            slide = H.add_section_slide(prs, idx, total, spec['number'], spec['title'],
                                        spec.get('english', ''), spec['cards'],
                                        toc, demo, opening)
            H.add_note(slide, spec.get('notes', ''))
            continue
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        _render(slide, spec)
    prs.save(out)
    print(f'saved {out} with {total} slides')
    return out


if __name__ == '__main__':
    from content_intro import SLIDES as INTRO
    from content_act0_2 import SLIDES as ACT0_2
    from content_act1 import SLIDES as ACT1
    from content_act2 import SLIDES as ACT2
    from content_act3 import SLIDES as ACT3
    from content_act4 import SLIDES as ACT4
    from content_act5 import SLIDES as ACT5
    from content_database import SLIDES as DATABASE
    from content_act6_8 import SLIDES as ACT6_8
    from content_act7 import SLIDES as ACT7
    build([ACT0_2[0], ACT0_2[1]] + INTRO + ACT1 + ACT2 + ACT3 + ACT4
          + ACT5 + DATABASE + ACT6_8[:7] + ACT7 + ACT6_8[11:])
