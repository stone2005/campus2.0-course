from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.util import Inches, Pt
import theme as T


def _style_shape(shape, fill=None, line=None, line_width=0.75, dash=None):
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is not None:
        shape.line.color.rgb = line
        shape.line.width = Pt(line_width)
        if dash is not None:
            shape.line.dash_style = dash
    else:
        shape.line.fill.background()
    try:
        shape.shadow.inherit = False
    except Exception:
        pass


def add_rect(slide, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE,
             radius=None, line_width=0.75, dash=None):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    _style_shape(shp, fill, line, line_width, dash)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = min(max(radius, 0.0), 0.5)
    return shp


def add_round_rect(slide, x, y, w, h, fill=None, line=None, radius=0.08):
    return add_rect(slide, x, y, w, h, fill=fill, line=line,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius)


def add_text(slide, x, y, w, h, text, size=T.BODY_PT, color=T.BODY, bold=False,
             font=T.FONT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP,
             spacing=1.15, margin=0.0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    lines = str(text).split('\n')
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return box


def add_rich_text(slide, x, y, w, h, runs, size=T.BODY_PT, align=PP_ALIGN.LEFT,
                  valign=MSO_ANCHOR.TOP, spacing=1.15):
    """runs: list of (text, color, bold) for one paragraph, or list of paragraphs."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = valign
    paragraphs = runs if runs and isinstance(runs[0], list) else [runs]
    for pidx, para_runs in enumerate(paragraphs):
        p = tf.paragraphs[0] if pidx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        for text, color, bold in para_runs:
            r = p.add_run()
            r.text = text
            r.font.name = T.FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
    return box


def add_bullets(slide, x, y, w, h, items, size=T.BODY_PT, gap=0.10,
                marker='· ', color=T.BODY, marker_color=T.BLUE):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(gap * 72)
        p.line_spacing = 1.18
        if isinstance(item, (list, tuple)):
            text, level = item[0], item[1] if len(item) > 1 else 0
            bold = item[2] if len(item) > 2 else False
        else:
            text, level, bold = item, 0, False
        indent = '    ' * level
        mr = p.add_run()
        mr.text = indent + (marker if level == 0 else '– ')
        mr.font.name = T.FONT
        mr.font.size = Pt(size)
        mr.font.color.rgb = marker_color if level == 0 else T.MUTED
        mr.font.bold = True
        tr = p.add_run()
        tr.text = text
        tr.font.name = T.FONT
        tr.font.size = Pt(size)
        tr.font.bold = bold
        tr.font.color.rgb = color
    return box


def add_pill(slide, x, y, w, h, text, fill=T.BLUE, color=T.WHITE, size=10.5, bold=True):
    add_round_rect(slide, x, y, w, h, fill=fill, radius=0.5)
    add_text(slide, x, y + 0.03, w, h - 0.04, text, size, color, bold=bold,
             align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def add_arrow(slide, x1, y1, x2, y2, color=T.MID_BLUE, width=1.5,
              dash=None, arrowhead=True):
    connector = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    connector.line.color.rgb = color
    connector.line.width = Pt(width)
    if dash is not None:
        connector.line.dash_style = dash
    if arrowhead:
        connector.line.end_arrowhead = 1
    return connector


def add_card(slide, x, y, w, h, title, body, accent=T.BLUE, fill=T.PANEL,
             title_size=14.0, body_size=11.5):
    add_round_rect(slide, x, y, w, h, fill=fill, line=T.BORDER, radius=0.06)
    add_rect(slide, x, y, 0.06, h, fill=accent)
    add_text(slide, x + 0.18, y + 0.12, w - 0.3, 0.28, title, title_size, T.DARK_BLUE, bold=True)
    add_text(slide, x + 0.18, y + 0.48, w - 0.3, h - 0.55, body, body_size, T.BODY, spacing=1.15)


def add_base(slide, page, total, act_label):
    add_rect(slide, 0, 0, 13.333, 7.5, fill=T.WHITE)
    add_rect(slide, 0, 0, 13.333, 0.08, fill=T.BLUE)
    add_rect(slide, 0, 0.08, 13.333, 0.52, fill=T.DARK_BLUE)
    add_text(slide, 0.42, 0.18, 6.0, 0.28, '校内网 2.0 · 第 6 周', 10.5, T.WHITE)
    add_text(slide, 6.4, 0.18, 6.5, 0.28, act_label, 10.5, T.HEADER_SUB, align=PP_ALIGN.RIGHT)
    add_text(slide, 0.42, 7.08, 5.0, 0.22, '校内网 2.0 项目组', 10.5, T.MUTED)
    add_text(slide, 11.0, 7.08, 1.9, 0.22, f'{page} / {total}', 10.5, T.BLUE,
             align=PP_ALIGN.RIGHT)


def add_title(slide, title, subtitle='', number=None):
    if number:
        add_rect(slide, 0.42, 0.78, 0.62, 0.34, fill=T.BLUE)
        add_text(slide, 0.42, 0.83, 0.62, 0.24, number, 12.8, T.WHITE,
                 bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, 1.18, 0.76, 11.4, 0.42, title, T.TITLE_PT, T.TEXT, bold=True)
    else:
        add_text(slide, 0.42, 0.76, 12.2, 0.42, title, T.TITLE_PT, T.TEXT, bold=True)
    if subtitle:
        add_text(slide, 0.42, 1.22, 12.2, 0.32, subtitle, T.SUB_PT, T.BODY)


def add_cover(slide, page, total):
    add_base(slide, page, total, '第 4 周 · 全栈实践')
    add_rect(slide, 0.42, 0.72, 0.06, 0.23, fill=T.BLUE)
    add_text(slide, 0.6, 0.73, 5.4, 0.24, '校内网 2.0 · 全栈实践 · 第四阶段',
             12.75, T.BODY)
    add_text(slide, 0.42, 1.12, 6.6, 1.55, '全栈链路：\n从页面到数据库再回来',
             44.0, T.DARK_BLUE, bold=True, spacing=1.08)
    add_text(slide, 0.42, 3.08, 6.4, 0.32, 'From Click to Database and Back',
             16.5, T.MID_BLUE)
    add_rect(slide, 0.42, 3.56, 0.92, 0.04, fill=T.BLUE)
    add_text(slide, 0.42, 3.86, 6.1, 0.95,
             '一次点击，穿过 Nginx、Express、\n中间件与 MySQL，再回到页面。',
             15.75, T.BODY, spacing=1.25)
    add_text(slide, 0.42, 6.12, 0.7, 0.2, '主讲', 9.75, T.BODY)
    add_text(slide, 0.42, 6.33, 1.2, 0.26, '郑学明', 14.25, T.TEXT, bold=True)
    add_rect(slide, 1.55, 6.18, 0.01, 0.35, fill=T.BORDER)
    add_text(slide, 1.85, 6.12, 0.8, 0.2, '时长', 9.75, T.BODY)
    add_text(slide, 1.85, 6.33, 1.2, 0.26, '200 分钟', 14.25, T.TEXT, bold=True)
    add_rect(slide, 3.05, 6.18, 0.01, 0.35, fill=T.BORDER)
    add_text(slide, 3.35, 6.12, 0.8, 0.2, '时间', 9.75, T.BODY)
    add_text(slide, 3.35, 6.33, 1.4, 0.26, '2026.11', 14.25, T.TEXT, bold=True)

    add_round_rect(slide, 7.05, 1.55, 5.55, 5.0, fill=T.PANEL, line=None, radius=0.04)
    items = [
        ('需求 · Why', '角色、功能与 P0 边界', T.WHITE, T.DARK_BLUE),
        ('架构 · How', 'Nginx + Express + MySQL', T.WHITE, T.DARK_BLUE),
        ('链路 · Flow', '一次登录的十个站点', T.WHITE, T.DARK_BLUE),
        ('数据 · Store', '连接池、事务、学校隔离', T.BLUE, T.WHITE),
    ]
    y = 2.0
    for idx, (title, body, fill, color) in enumerate(items):
        add_round_rect(slide, 7.45 + idx * 0.12, y, 4.75, 0.82, fill=fill, line=T.BORDER, radius=0.08)
        add_text(slide, 7.68 + idx * 0.12, y + 0.16, 2.2, 0.3, title, 16.5, color, bold=True)
        add_text(slide, 9.65 + idx * 0.12, y + 0.2, 2.35, 0.26, body, 10.8,
                 T.HEADER_SUB if fill == T.BLUE else T.BODY, align=PP_ALIGN.RIGHT)
        y += 0.98
    add_text(slide, 7.45, 5.95, 4.9, 0.5,
             '今天不背 API。先把一条请求走通，再回头看每一层代码。',
             11.5, T.BODY, spacing=1.2)


def add_section_slide(prs, page, total, number, title, english, cards,
                      toc=None, demo=None, opening=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_base(slide, page, total, f'{number} · {title}')
    add_text(slide, 0.5, 0.58, 2.0, 1.3, number, 88.0, T.PALE_BLUE, bold=True)
    add_text(slide, 2.25, 0.85, 10.3, 0.65, title, 27.0, T.DARK_BLUE, bold=True)
    add_text(slide, 2.28, 1.52, 10.2, 0.32, english, 14.0, T.MID_BLUE)

    if toc:
        add_text(slide, 0.55, 2.02, 4.0, 0.3, '全课目录', 15.0, T.DARK_BLUE, bold=True)
        add_text(slide, 2.2, 2.07, 7.0, 0.24, '章节 01–09 · 蓝色为当前章', 9.0, T.MUTED)
        for col, chunk in enumerate((toc[:5], toc[5:9])):
            x = 0.55 + col * 6.2
            for row, (num, label, start, end) in enumerate(chunk):
                y = 2.5 + row * 0.62
                active = num == number
                add_round_rect(slide, x, y, 5.95, 0.54,
                               fill=T.BLUE if active else T.PANEL,
                               line=None if active else T.BORDER, radius=0.05)
                add_text(slide, x + 0.14, y + 0.12, 0.48, 0.28, num, 10.8,
                         T.WHITE if active else T.MID_BLUE, bold=True)
                add_text(slide, x + 0.72, y + 0.09, 3.5, 0.32, label, 13.0,
                         T.WHITE if active else T.TEXT, bold=active)
                add_text(slide, x + 4.2, y + 0.15, 1.55, 0.24,
                         f'P{start:02d}–P{end:02d}', 9.0,
                         T.HEADER_SUB if active else T.MUTED, align=PP_ALIGN.RIGHT)
        for idx, (label, text) in enumerate(cards):
            x = 0.55 + idx * 4.1
            add_round_rect(slide, x, 5.82, 3.9, 0.5, fill=T.WHITE, line=T.BORDER, radius=0.05)
            add_pill(slide, x + 0.1, 5.92, 0.82, 0.28, label, fill=T.BLUE, size=8.8)
            add_text(slide, x + 1.02, 5.9, 2.75, 0.26, text, 9.8, T.TEXT)
        if opening:
            add_text(slide, 0.55, 6.42, 6.0, 0.22,
                     f'开场：软件世界  P{opening[0]:02d}–P{opening[1]:02d}',
                     8.6, T.MUTED)
        if demo:
            add_text(slide, 6.7, 6.42, 6.05, 0.22,
                     f'演示 + 收尾  P{demo[0]:02d}–P{demo[1]:02d}',
                     8.6, T.MUTED, align=PP_ALIGN.RIGHT)
    else:
        add_text(slide, 8.95, 1.3, 3.6, 0.3, '本幕路线', 13.0, T.DARK_BLUE, bold=True)
        add_text(slide, 8.95, 1.75, 3.6, 4.3,
                 '\n'.join(f'{i:02d}  {label}  ·  {text}' for i, (label, text) in enumerate(cards, 1)),
                 11.5, T.BODY, spacing=1.6)
    return slide


def add_code_block(slide, x, y, w, h, code, highlights=(), annotations=(), path_label=''):
    add_round_rect(slide, x, y, w, h, fill=T.CODE_BG, line=T.BORDER, radius=0.03)
    if path_label:
        add_text(slide, x + 0.15, y - 0.27, w - 0.3, 0.22, path_label, 9.5, T.MUTED)
    lines = code.splitlines() or ['']
    line_h = min(0.225, (h - 0.22) / max(len(lines), 1))
    max_len = max((len(line) for line in lines), default=1)
    base_size = T.CODE_PT if len(lines) <= 18 else 9.8
    fit_width = (w - 0.4) * 72 / (0.62 * max(max_len, 1))
    fit_height = (h - 0.22) / max(len(lines), 1) * 72 / 1.18
    font_size = max(8.2, min(base_size, fit_width, fit_height))
    for i, line in enumerate(lines, start=1):
        color = T.CODE_KEYWORD if i in highlights else T.CODE_TEXT
        add_text(slide, x + 0.16, y + 0.11 + (i - 1) * line_h, w - 0.32, line_h,
                 line if line else ' ', font_size, color, font=T.MONO, spacing=1.0)
    for line_no, text in annotations:
        add_text(slide, x + w + 0.18, y + 0.11 + (line_no - 1) * line_h,
                 2.6, 0.3, text, 10.0, T.DARK_BLUE, spacing=1.0)


def add_table(slide, x, y, w, h, rows, col_widths, header=True, font_size=10.6):
    table = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y),
                                   Inches(w), Inches(h)).table
    for cidx, cw in enumerate(col_widths):
        table.columns[cidx].width = Inches(cw)
    for row in table.rows:
        row.height = Inches(h / len(rows))
    for ridx, row in enumerate(rows):
        for cidx, value in enumerate(row):
            cell = table.cell(ridx, cidx)
            cell.text = str(value)
            for p in cell.text_frame.paragraphs:
                p.line_spacing = 1.05
                for r in p.runs:
                    r.font.name = T.FONT
                    r.font.size = Pt(font_size if ridx else font_size + 0.4)
                    r.font.bold = bool(header and ridx == 0)
                    r.font.color.rgb = T.WHITE if (header and ridx == 0) else T.TEXT
            cell.fill.solid()
            cell.fill.fore_color.rgb = T.DARK_BLUE if (header and ridx == 0) else (
                T.PANEL if ridx % 2 == 0 else T.WHITE)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.035)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    return table


def add_note(slide, text):
    slide.notes_slide.notes_text_frame.text = text
