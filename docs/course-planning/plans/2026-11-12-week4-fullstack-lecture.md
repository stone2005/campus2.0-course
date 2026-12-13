# 第 4 周全栈链路 PPT 与讲解稿实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 按 `docs/superpowers/specs/2026-11-12-week4-fullstack-lecture-design.md` 产出 200 分钟、105 页的 `study/04/第4周-全栈链路.pptx` 与 `study/04/第4周-讲解稿.md`。

**Architecture:** 用 python-pptx 以数据驱动方式生成 PPT：`theme.py` 定义第 3 周视觉令牌，`helpers.py` 提供版式组件，按幕拆分的 `content_*.py` 提供每页数据，`build_deck.py` 装配，`qa.py` 做结构与代码引用校验，`render_preview.py` 通过 PowerPoint 导出 PDF 再用 pypdfium2 渲染 PNG 做视觉检查。讲解稿是唯一内容源，PPT 演讲者备注只留 1–2 句提示。

**Tech Stack:** Python 3、python-pptx 1.0.2、pypdfium2 5.15.2、Pillow 12.1、Microsoft PowerPoint（AppleScript 导出 PDF）、macOS 自带 PingFang SC / Menlo。

> 2026-11-13 增补：第 0 幕 10 页；Act 1 需求 10 页；Act 2 技术设计 12 页；Act 3 前端 14 页；Act 4 后端 17 页；Act 5 请求链路 10 页；Act 6 数据库 7 页（P76–P82）；Act 7 网站安全 7 页；Act 8 测试 10 页；Act 9 发布 4 页；总页数 105，时长 200 分钟。

## Global Constraints

- 课程时长 200 分钟；PPT 105 页（在 101 页基础上新增 Cookie、SPA/MPA、登录方式等 4 页）；不新增课后作业。
- 产出目录：`study/04/`；成品文件名固定为 `第4周-全栈链路.pptx`、`第4周-讲解稿.md`。
- 复用第 3 周视觉令牌：白底、主蓝 `#1E4FA8`、深蓝 `#0E3F8C`、强调 `#FFC107`、面板 `#F7F9FC`、信息块 `#E8EFF8`、提醒块 `#FFF8E1`、代码底 `#F6F8FA`、标题 `#1A2230`、正文 `#4A5568`、页脚 `#8B97A8`；字体 PingFang SC，代码 Menlo。
- 画布 16:9，13.333 × 7.5 英寸。
- 只精讲 5 段真实代码；单页连续代码 ≤ 25 行；必须简化时标注"简化示意"。
- 所有 `文件:行号` 引用必须在当前仓库真实存在且行号有效。
- 讲解稿每页固定五字段：本页目标、讲师讲稿、学生要点、板书/演示提示、易错点/提问。
- 不修改 `web/`、`server/`、`deploy/` 中的任何文件；本计划只读它们。
- 不提交 git，除非用户明确要求。

---

## File Structure

```text
study/04/
├── build/
│   ├── theme.py              # 颜色、字号、画布常量
│   ├── helpers.py            # 版式组件：页眉/页脚、标题、代码块、表格、箭头、便签
│   ├── content_act0_2.py     # 第 1–12 页
│   ├── content_act3_4.py     # 第 13–26 页
│   ├── content_act5.py       # 第 27–38 页
│   ├── content_act6_8.py     # 第 39–53 页
│   ├── build_deck.py         # 装配并保存 PPT
│   ├── qa.py                 # 页数、备注、代码行数、文件引用、越界、溢出检查
│   └── render_preview.py     # Keynote → PDF → PNG
├── preview/                  # 渲染出的检查图（可删除）
├── 第4周-全栈链路.pptx
└── 第4周-讲解稿.md
```

---

### Task 1: 构建脚手架与三页视觉样张

**Files:**
- Create: `study/04/build/theme.py`
- Create: `study/04/build/helpers.py`
- Create: `study/04/build/build_deck.py`
- Create: `study/04/build/qa.py`
- Create: `study/04/build/render_preview.py`

**Interfaces:**
- Produces: `theme.rgb()`, `theme.SLIDE_W/SLIDE_H`, 全部颜色与字号常量
- Produces: `helpers.add_base(slide, page, total, act_label)`, `add_title(slide, title, subtitle, number=None)`, `add_section_slide(prs, spec)`, `add_code_block(slide, x, y, w, h, code, highlights, annotations, path_label)`, `add_bullets(slide, x, y, w, h, items)`, `add_table(slide, x, y, w, h, rows, col_widths)`, `add_note(slide, text)`
- Produces: `build_deck.build(slides, out_path)`；`qa.check(pptx_path) -> list[str]`；`render_preview.render(pptx_path, pages, out_dir)`

- [ ] **Step 1: 写 `theme.py`**

```python
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

def rgb(value: str) -> RGBColor:
    return RGBColor.from_string(value.replace('#', '').upper())

WHITE = rgb('FFFFFF')
BLUE = rgb('1E4FA8')
DARK_BLUE = rgb('0E3F8C')
MID_BLUE = rgb('3D7BD9')
PALE_BLUE = rgb('EDF2FA')
PANEL = rgb('F7F9FC')
INFO = rgb('E8EFF8')
WARN = rgb('FFF8E1')
CODE_BG = rgb('F6F8FA')
TEXT = rgb('1A2230')
BODY = rgb('4A5568')
MUTED = rgb('8B97A8')
BORDER = rgb('D6DCE5')
ACCENT = rgb('FFC107')
DANGER = rgb('D9534F')
CODE_TEXT = rgb('24292E')
CODE_COMMENT = rgb('6A737D')
CODE_KEYWORD = rgb('D73A49')
CODE_STRING = rgb('032F62')
CODE_FUNC = rgb('6F42C1')
CODE_NUMBER = rgb('005CC5')

FONT = 'PingFang SC'
MONO = 'Menlo'
TITLE_PT = 25.5
SUB_PT = 13.5
BODY_PT = 13.5
SMALL_PT = 11.0
TINY_PT = 9.5
CODE_PT = 11.2
SECTION_NUM_PT = 172.5
SECTION_TITLE_PT = 37.5
```

- [ ] **Step 2: 写 `helpers.py`（核心版式组件）**

```python
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu
import theme as T

def _frame(shape, fill=None, line=None, width=0.75):
    if fill is not None:
        shape.fill.solid(); shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is not None:
        shape.line.color.rgb = line; shape.line.width = Pt(width)
    else:
        shape.line.fill.background()

def add_rect(slide, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    _frame(shp, fill, line)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    return shp

def add_text(slide, x, y, w, h, text, size=T.BODY_PT, color=T.BODY, bold=False,
             font=T.FONT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, spacing=1.15):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = spacing
    run = p.add_run(); run.text = text
    run.font.name = font; run.font.size = Pt(size); run.font.bold = bold
    run.font.color.rgb = color
    return box

def add_base(slide, page, total, act_label):
    add_rect(slide, 0, 0, 13.333, 7.5, fill=T.WHITE)
    add_rect(slide, 0, 0, 13.333, 0.08, fill=T.BLUE)
    add_rect(slide, 0, 0.08, 13.333, 0.52, fill=T.DARK_BLUE)
    add_text(slide, 0.42, 0.18, 6.0, 0.28, '校内网 2.0 · 全栈链路', 10.5, T.WHITE)
    add_text(slide, 7.0, 0.18, 5.9, 0.28, act_label, 10.5, T.rgb('C9D6EC'), align=PP_ALIGN.RIGHT)
    add_text(slide, 0.42, 7.08, 5.0, 0.22, '校内网 2.0 项目组', 10.5, T.MUTED)
    add_text(slide, 11.0, 7.08, 1.9, 0.22, f'{page} / {total}', 10.5, T.BLUE, align=PP_ALIGN.RIGHT)

def add_title(slide, title, subtitle, number=None):
    if number:
        add_rect(slide, 0.42, 0.78, 0.62, 0.34, fill=T.BLUE)
        add_text(slide, 0.42, 0.83, 0.62, 0.24, number, 12.8, T.WHITE, align=PP_ALIGN.CENTER)
        add_text(slide, 1.18, 0.78, 11.4, 0.42, title, T.TITLE_PT, T.TEXT, bold=True)
    else:
        add_text(slide, 0.42, 0.78, 12.2, 0.42, title, T.TITLE_PT, T.TEXT, bold=True)
    add_text(slide, 0.42, 1.24, 12.2, 0.32, subtitle, T.SUB_PT, T.BODY)

def add_section_slide(prs, page, total, number, title, english, cards):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_base(slide, page, total, f'{number} · {title}')
    add_text(slide, 0.42, 0.95, 3.8, 2.2, number, T.SECTION_NUM_PT, T.PALE_BLUE, bold=True)
    add_text(slide, 0.42, 2.75, 7.4, 0.8, title, T.SECTION_TITLE_PT, T.DARK_BLUE, bold=True)
    add_text(slide, 0.42, 3.55, 7.4, 0.35, english, 15.0, T.MID_BLUE)
    y = 4.15
    for label, text in cards:
        add_rect(slide, 0.42, y, 0.9, 0.32, fill=T.BLUE)
        add_text(slide, 0.42, y + 0.05, 0.9, 0.22, label, 10.5, T.WHITE, align=PP_ALIGN.CENTER)
        add_text(slide, 1.5, y + 0.03, 10.8, 0.3, text, 15.0, T.TEXT)
        y += 0.55
    return slide

def add_code_block(slide, x, y, w, h, code, highlights=(), annotations=(), path_label=''):
    add_rect(slide, x, y, w, h, fill=T.CODE_BG)
    if path_label:
        add_text(slide, x + 0.15, y - 0.28, w - 0.3, 0.22, path_label, 9.5, T.MUTED)
    lines = code.splitlines()
    line_h = 0.235
    for i, line in enumerate(lines, start=1):
        color = T.CODE_KEYWORD if i in highlights else T.CODE_TEXT
        add_text(slide, x + 0.18, y + 0.12 + (i - 1) * line_h, w - 0.36, line_h,
                 line if line else ' ', T.CODE_PT, color, font=T.MONO, spacing=1.0)
    if annotations:
        for i, (line_no, text) in enumerate(annotations):
            add_text(slide, x + w + 0.18, y + 0.12 + (line_no - 1) * line_h,
                     2.8, 0.3, text, 10.5, T.DARK_BLUE, spacing=1.0)

def add_bullets(slide, x, y, w, h, items, size=T.BODY_PT, gap=0.12):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(gap * 72); p.line_spacing = 1.15
        run = p.add_run(); run.text = f'· {item}'
        run.font.name = T.FONT; run.font.size = Pt(size); run.font.color.rgb = T.BODY
    return box

def add_table(slide, x, y, w, h, rows, col_widths):
    table = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h)).table
    for cidx, cw in enumerate(col_widths):
        table.columns[cidx].width = Inches(cw)
    for ridx, row in enumerate(rows):
        for cidx, value in enumerate(row):
            cell = table.cell(ridx, cidx)
            cell.text = str(value)
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = T.FONT
                    r.font.size = Pt(11.0 if ridx else 11.5)
                    r.font.bold = ridx == 0
                    r.font.color.rgb = T.WHITE if ridx == 0 else T.TEXT
            cell.fill.solid()
            cell.fill.fore_color.rgb = T.DARK_BLUE if ridx == 0 else (T.PANEL if ridx % 2 == 0 else T.WHITE)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
    return table

def add_note(slide, text):
    slide.notes_slide.notes_text_frame.text = text
```

- [ ] **Step 3: 写 `build_deck.py` 与三页样张**

```python
import sys, pathlib
from pptx import Presentation
import theme as T
import helpers as H

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / '第4周-全栈链路.pptx'

PROOF = [
    {'kind': 'cover', 'title': '全栈链路：从页面到数据库再回来', 'notes': '开场用 30 秒说明本讲主线。'},
    {'kind': 'section', 'number': '01', 'title': '需求：这个网站到底要解决什么',
     'english': 'What Are We Building?', 'cards': [('角色', '学生与管理员'), ('边界', 'P0 做什么、不做什么')],
     'notes': '章节页不停留，给地图。'},
    {'kind': 'code', 'number': '1a', 'title': '统一请求入口', 'subtitle': '所有页面只通过 api.js 发请求',
     'code': "export const api = {\n  get(path) {\n    return request('GET', path);\n  }\n};",
     'highlights': (1, 2), 'annotations': ((2, '统一出口'),),
     'path_label': 'web/assets/js/api.js:74-76（简化示意）', 'notes': '先让学生看到所有请求只有一个入口。'},
]

def build(slides, out=OUT):
    prs = Presentation()
    prs.slide_width = T.SLIDE_W; prs.slide_height = T.SLIDE_H
    total = len(slides)
    for idx, spec in enumerate(slides, start=1):
        if spec['kind'] == 'section':
            H.add_section_slide(prs, idx, total, spec['number'], spec['title'], spec['english'], spec['cards'])
            H.add_note(prs.slides[-1], spec.get('notes', ''))
            continue
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        H.add_base(slide, idx, total, spec.get('act_label', '全栈链路'))
        if spec['kind'] == 'cover':
            H.add_text(slide, 0.42, 1.3, 7.0, 1.8, spec['title'], 44, T.DARK_BLUE, bold=True)
            H.add_text(slide, 0.42, 3.25, 7.0, 0.4, 'From Click to Database and Back', 16.5, T.MID_BLUE)
            H.add_text(slide, 0.42, 4.0, 6.6, 1.0, '一次请求如何穿过 Nginx、Express 与 MySQL。', 15.75, T.BODY)
            H.add_text(slide, 0.42, 6.2, 3.0, 0.3, '主讲 · 郑学明    120 分钟', 14.25, T.TEXT)
        else:
            H.add_title(slide, spec['title'], spec.get('subtitle', ''), spec.get('number'))
            if spec['kind'] == 'code':
                H.add_code_block(slide, 0.6, 2.0, 8.2, 4.4, spec['code'], spec.get('highlights', ()),
                                 spec.get('annotations', ()), spec.get('path_label', ''))
        H.add_note(slide, spec.get('notes', ''))
    prs.save(out)
    print(f'saved {out} with {total} slides')

if __name__ == '__main__':
    build(PROOF)
```

- [ ] **Step 4: 运行并确认三页生成**

Run: `cd study/04 && python3 build/build_deck.py`
Expected: `saved .../study/04/第4周-全栈链路.pptx with 3 slides`

- [ ] **Step 5: 写 `qa.py` 并跑通**

```python
import sys, re, pathlib
from pptx import Presentation
from pptx.util import Emu

ROOT = pathlib.Path(__file__).resolve().parents[3]
PPTX = pathlib.Path(__file__).resolve().parents[1] / '第4周-全栈链路.pptx'
REF = re.compile(r'([\w./\-一-鿿]+\.(?:js|sql|conf|sh|service|md|py)):(\d+)(?:-(\d+))?')

def check(path=PPTX):
    errors = []
    prs = Presentation(path)
    if len(prs.slides) != 53:
        errors.append(f'slide count {len(prs.slides)} != 53')
    for idx, slide in enumerate(prs.slides, 1):
        if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame.text.strip():
            errors.append(f'slide {idx}: missing notes')
        for shape in slide.shapes:
            if shape.left < 0 or shape.top < 0 or shape.left + shape.width > prs.slide_width or shape.top + shape.height > prs.slide_height:
                errors.append(f'slide {idx}: shape out of bounds: {shape.name}')
            if shape.has_text_frame:
                text = shape.text_frame.text
                for match in REF.finditer(text):
                    rel, start, end = match.group(1), int(match.group(2)), match.group(3)
                    file_path = ROOT / rel
                    if not file_path.exists():
                        errors.append(f'slide {idx}: missing file {rel}')
                        continue
                    count = len(file_path.read_text(encoding='utf-8', errors='ignore').splitlines())
                    if start > count or (end and int(end) > count):
                        errors.append(f'slide {idx}: line range {rel}:{match.group(2)}-{end} exceeds {count}')
    return errors

if __name__ == '__main__':
    problems = check()
    print('\n'.join(problems) if problems else 'QA OK')
    sys.exit(1 if problems else 0)
```

> 三页样张阶段页数不是 53，先临时把页数校验注释掉或允许 `PROOF` 模式；Task 5 完成后必须恢复严格 53 页校验。

- [ ] **Step 6: 写 `render_preview.py` 并渲染三页**

```python
import pathlib, subprocess, sys
import pypdfium2 as pdfium

ROOT = pathlib.Path(__file__).resolve().parents[1]
PPTX = ROOT / '第4周-全栈链路.pptx'
PDF = ROOT / 'preview' / 'deck.pdf'
OUT = ROOT / 'preview'

def export_pdf():
    OUT.mkdir(exist_ok=True)
    script = f'''
tell application "Keynote"
  set theDoc to open POSIX file "{PPTX}"
  export theDoc to POSIX file "{PDF}" as PDF
  close theDoc saving no
end tell
'''
    subprocess.run(['osascript', '-e', script], check=True)

def render(pages=None):
    export_pdf()
    pdf = pdfium.PdfDocument(str(PDF))
    pages = pages or range(1, len(pdf) + 1)
    for page_no in pages:
        img = pdf[page_no - 1].render(scale=2).to_pil()
        img.save(OUT / f'p{page_no:02d}.png')
    print(f'rendered {len(list(pages))} pages to {OUT}')

if __name__ == '__main__':
    render([int(x) for x in sys.argv[1:]] or None)
```

Run: `cd study/04 && python3 build/render_preview.py 1 2 3`
Expected: `rendered 3 pages`, 生成 `preview/p01.png`–`p03.png`

- [ ] **Step 7: 查看三张 PNG，修正溢出与字号**

用 Read 工具打开 `preview/p01.png`、`p02.png`、`p03.png`。检查：标题不换行错位、代码块不超出面板、页脚页码正确、颜色与第 3 周一致。发现问题改 `helpers.py` 后重跑 Step 4–6。

**验收:** 三页样张可打开、无越界、视觉与第 3 周一致。

---

### Task 2: 第 1–12 页（开场 + 需求 + 技术设计）

**Files:**
- Create: `study/04/build/content_act0_2.py`
- Modify: `study/04/build/build_deck.py`（改为导入 `content_act0_2.SLIDES`）

**Interfaces:**
- Consumes: `helpers.add_section_slide`、`add_title`、`add_base`、`add_code_block`、`add_table`、`add_bullets`、`add_note`
- Produces: `content_act0_2.SLIDES: list[dict]`，长度 12

**每页内容契约：**

| # | 标题 | 内容要点 |
|---|---|---|
| 1 | 封面 | 全栈链路：从页面到数据库再回来；副题 From Click to Database and Back；主讲/120 分钟/2026.11 |
| 2 | 今天讲什么 | 8 幕路线 + 两条链路（用户登录、真题上传下载）；本讲结束时能回答的 8 个问题压缩成 4 条 |
| 3 | 01 需求 | 章节页；卡片：角色、边界、约束 |
| 4 | 两个角色的一天 | 学生 6 步、管理员 4 步；点出"审核"是两者的交汇点 |
| 5 | 功能地图与 P0 边界 | 用户端 7 页、管理端 9 页矩阵；P0 不做：评论/点赞/收藏/AI |
| 6 | 三条硬约束 | 学校隔离、安全、可运维；一句话：需求决定约束，约束决定架构 |
| 7 | 02 技术设计 | 章节页；卡片：分层、请求、数据 |
| 8 | 全景架构 | 浏览器→Nginx→Express→MySQL/upload；三条箭头：静态、API、内部文件 |
| 9 | 三类请求 | 页面请求、`/api` 请求、`/__files` 内部下载；每条给一个真实 URL |
| 10 | 选型与代码地图 | 选型表 4 行 + `web/`/`server/` 目录树；强调"没有框架、没有打包器" |
| 11 | 数据地图 | 简化 ER：schools 1—N users/exams/posts；users 1—N files/exams；exams N—1 files |
| 12 | 接口约定 | `{data,meta}`、`{error:{code,message}}`、分页参数、越权统一 404 |

**- [ ] Step 1: 写 `content_act0_2.py`**，按上表逐页写 dict；每页 `notes` 1–2 句讲师提示；第 8、9、11 页用原生形状画图，其余用 bullet/table。

**- [ ] Step 2: 改 `build_deck.py` 导入 12 页并生成**

Run: `cd study/04 && python3 build/build_deck.py`
Expected: `saved ... with 12 slides`

**- [ ] Step 3: QA（临时允许 12 页）**

Run: `cd study/04 && python3 build/qa.py`
Expected: 除页数外无错误；把页数期望改成 `12` 直到 Task 5。

**- [ ] Step 4: 渲染并检查第 1、3、8、9、11、12 页**

Run: `cd study/04 && python3 build/render_preview.py 1 3 8 9 11 12`
Expected: 六张 PNG；重点看架构图箭头不穿字、ER 图关系线清楚、表格不溢出。

**验收:** 12 页齐全、图示可读、无越界。

---

### Task 3: 第 13–26 页（前端 + 后端创建）

**Files:**
- Create: `study/04/build/content_act3_4.py`
- Modify: `study/04/build/build_deck.py`（拼接 12 + 14 页）

**Interfaces:**
- Produces: `content_act3_4.SLIDES: list[dict]`，长度 14

**每页内容契约：**

| # | 标题 | 内容要点 | 代码引用 |
|---|---|---|---|
| 13 | 03 前端 | 章节页；卡片：模块、请求、渲染 | — |
| 14 | 页面清单与模块化 | 每页一个 HTML + 一个 ES Module；共享 `api/auth/ui` | `web/assets/js/pages/` |
| 15 | 统一请求与 CSRF | `request()` 流程；写请求带 `X-CSRF-Token`；403 重取重试 | `api.js:13-20,28-72` |
| 16 | 登录态 auth.js | `/me` 取用户、缓存、渲染导航、退出 | `auth.js:6-84` |
| 17 | 页面模块三步 | home.js 并发取三块数据；空状态；渲染 | `home.js:5-18` |
| 18 | 表单页 | 前端校验、按钮三态、错误码转提示 | `login.js:24-58` |
| 19 | 安全渲染与管理端 | `textContent`/`createElement` 防 XSS；管理端共享 api.js | `ui.js`、`web/admin/` |
| 20 | 04 后端 | 章节页；卡片：启动、装配、分层 | — |
| 21 | 从零创建 6 步 | 装 Node→package→server.js→app.js→路由→启动 | — |
| 22 | 启动与配置 | 启动前 `SELECT 1`；监听 127.0.0.1；优雅退出；`.env` 缺项失败 | `server.js:6-27`、`env.js:17-65` |
| 23 | 中间件装配线 | 顺序图 + 代码；谁先拦截 | `app.js:26-89` |
| 24 | 会话存 MySQL | 两套 Cookie；Store 的 get/set；sid 哈希 | `session.js:36-50`、`mysql-session-store.js:19-62` |
| 25 | CSRF 与鉴权中间件 | 双提交；requireUser/requireSchool/requireAdminStage | `csrf.js:17-34`、`auth.js:4-64` |
| 26 | 路由→服务分层 | routes 只读参数/返回；service 规则；统一错误出口 | `auth/routes.js:46-79`、`auth/service.js:12-137` |

**- [ ] Step 1: 写 `content_act3_4.py`**，代码页每页 ≤25 行，保留 3–5 个高亮行；右侧 2–3 条标注。

**- [ ] Step 2: 拼接并生成 26 页**

Run: `cd study/04 && python3 build/build_deck.py`
Expected: `saved ... with 26 slides`

**- [ ] Step 3: QA，期望页数改为 26；无其他错误**

Run: `cd study/04 && python3 build/qa.py`

**- [ ] Step 4: 渲染检查第 15、17、19、22、23、24、25 页**

Run: `cd study/04 && python3 build/render_preview.py 15 17 19 22 23 24 25`
Expected: 代码不超框、右标注不压代码、装配线箭头顺序正确。

**验收:** 26 页齐全；五段核心代码中的前 3 段已出现且单页 ≤25 行。

---

### Task 4: 第 27–38 页（请求 → 数据库）

**Files:**
- Create: `study/04/build/content_act5.py`
- Modify: `study/04/build/build_deck.py`（拼接 26 + 12 页）

**Interfaces:**
- Produces: `content_act5.SLIDES: list[dict]`，长度 12

**每页内容契约：**

| # | 标题 | 内容要点 | 代码引用 |
|---|---|---|---|
| 27 | 05 一次请求的完整旅程 | 章节页；卡片：登录、上传、数据库 | — |
| 28 | 登录十站点 | 1 表单→2 api.js→3 Nginx→4 中间件→5 zod→6 service→7 SQL→8 session→9 响应→10 跳转 | — |
| 29 | 站点 1–3 | submit 拦截、JSON body、Cookie；Nginx proxy_pass 与转发头 | `login.js:24-44`、`campus2.local.conf:24-31` |
| 30 | 站点 4–5 | 中间件链；zod schema；422 错误结构 | `app.js:28-79`、`auth/routes.js:31-35,51-62` |
| 31 | 站点 6 | 邮箱/学号两条查询；参数化；学校状态；歧义账号 | `auth/service.js:86-105` |
| 32 | 站点 7 | argon2；5 次失败锁 15 分钟；pending/rejected/disabled | `auth/service.js:107-134` |
| 33 | 站点 8 | `session.regenerate`；写 MySQL；`Set-Cookie`；记住我 | `auth/routes.js:51-62`、`session.js:36-42` |
| 34 | 站点 9–10 | JSON 返回；前端跳转；后续请求带 Cookie；完整时序图 | `auth/service.js:136`、`login.js:38-43` |
| 35 | 上传链路 | multipart→multer 内存→file-type 魔数→写文件→files 表→事务 | `exams/routes.js:83-115`、`files/service.js:30-78` |
| 36 | 审核与下载 | `FOR UPDATE`、状态流转、鉴权、`X-Accel-Redirect` | `exams/routes.js:178-205`、`files/service.js:86-110` |
| 37 | 数据库专题一 | 连接池、query/queryOne、withTransaction、UTC | `db/pool.js:4-45` |
| 38 | 数据库专题二 | 每条 SQL 带 school_id；前端传值不可信；索引；越权 404 | `exams/routes.js:40-59,117-130` |

**- [ ] Step 1: 写 `content_act5.py`**；第 28、34 页画时序图；第 35、36 页画四泳道图；代码页保留第 4、5 段核心代码。

**- [ ] Step 2: 拼接并生成 38 页**

Run: `cd study/04 && python3 build/build_deck.py`
Expected: `saved ... with 38 slides`

**- [ ] Step 3: QA，期望页数改为 38**

**- [ ] Step 4: 渲染检查第 28、30、31、33、34、35、36、37、38 页**

Run: `cd study/04 && python3 build/render_preview.py 28 30 31 33 34 35 36 37 38`
Expected: 时序图箭头不穿字、事务代码高亮准确、SQL 对比页左右对齐。

**验收:** 38 页齐全；五段核心代码全部出现；链路图可从 1 读到 10。

---

### Task 5: 第 39–53 页（初版：管理后台 + 测试 + 发布 + 收尾）

> 下表的 53 页页码是初版拆分，现行页码以 PPT 与讲解稿为准（网站安全为 P83–P89）。

**Files:**
- Create: `study/04/build/content_act6_8.py`
- Modify: `study/04/build/build_deck.py`（拼接 53 页）
- Modify: `study/04/build/qa.py`（恢复严格 53 页校验）

**Interfaces:**
- Produces: `content_act6_8.SLIDES: list[dict]`，长度 15

**每页内容契约：**

| # | 标题 | 内容要点 | 代码引用 |
|---|---|---|---|
| 39 | 06 管理后台 | 章节页；卡片：状态机、TOTP、隔离 | — |
| 40 | 管理员登录状态机 | 默认密码→改密+TOTP 绑定→active；日常密码+TOTP；恢复码路径 | `admin-auth/service.js:26-57` |
| 41 | TOTP 与恢复码 | 密钥 AES 加密；时间步长防重放；8 个恢复码哈希 | `admin-auth/service.js:67-93,95-145` |
| 42 | 两套会话与安全清单 | 不同 Cookie；30 分钟；current_school_id；CSRF/限流/审计/文件鉴权 | `session.js:36-50`、`auth.js:53-64` |
| 43 | 学校隔离实战 | 跨校查询返回 404 的代码路径；本幕一句话 | `exams/routes.js:117-130` |
| 44 | 07 测试 | 章节页；卡片：单元、集成、冒烟 | — |
| 45 | 测试分层 | 10 单元 + 7 集成 + 16 页浏览器冒烟；金字塔 | `server/test/`、`smoke-frontend.mjs` |
| 46 | 一个用例走完闭环 | 注册→待审核→管理员审核→登录→发帖→改密 | `test/integration/auth.test.js:30-97` |
| 47 | 测试库与读失败 | resetDatabase、getCsrf、断言失败怎么读；测试边界 | `test/integration/helpers.js` |
| 48 | 08 发布部署 | 章节页；卡片：打包、入口、运维 | — |
| 49 | 发布包与流程 | release.sh 打包/排除/校验和→上传→迁移→重启→健康检查 | `deploy/scripts/release.sh` |
| 50 | Nginx 三类路由 | 静态 root、`/api` 反代、`/__files` internal | `deploy/nginx/campus2.conf` |
| 51 | systemd、健康检查、备份与验收 | 服务自启、`/api/health`、MySQL+uploads 备份、验收清单 | `deploy/systemd/`、`deploy/scripts/` |
| 52 | 现场演示七步 | 启动→登录看请求→查库→上传下载→跑测试→触发 403 | 讲义附录 A |
| 53 | 收尾：资料与提问 | 文档路径、代码索引、下一步；不布置新作业 | — |

**- [ ] Step 1: 写 `content_act6_8.py`**；第 40 页状态机用四个圆角矩形 + 箭头；第 45 页金字塔用梯形/矩形；第 52 页七步用编号卡片。

**- [ ] Step 2: 拼接并生成 53 页**

Run: `cd study/04 && python3 build/build_deck.py`
Expected: `saved ... with 53 slides`

**- [ ] Step 3: 恢复严格 53 页校验并跑 QA**

Run: `cd study/04 && python3 build/qa.py`
Expected: `QA OK`

**- [ ] Step 4: 渲染检查第 40、42、45、46、49、50、52、53 页**

Run: `cd study/04 && python3 build/render_preview.py 40 42 45 46 49 50 52 53`
Expected: 状态机箭头方向正确；金字塔层次清楚；收尾页无作业字样。

**验收:** 53 页齐全；`QA OK`；所有要求覆盖。

---

### Task 6: 讲解稿第 1–26 页

**Files:**
- Create: `study/04/第4周-讲解稿.md`

**Interfaces:**
- Consumes: 53 页标题与代码引用（来自 `content_*.py` 与规格第 5 节）
- Produces: 逐页五字段 + 每幕知识地图 + 每幕 3 道观察题

- [ ] **Step 1: 写文件头与使用说明**

```markdown
# 第 4 周讲解稿：全栈链路——从页面到数据库再回来

> 与 `第4周-全栈链路.pptx` 逐页对应。每页五字段：本页目标 / 讲师讲稿 / 学生要点 / 板书与演示提示 / 易错点与提问。
> 标准时长 120 分钟；页边标注可压缩页。

## 使用说明
- 讲稿按页顺序排列，可直接照读；加粗处是停顿或提问点。
- 代码页只讲高亮行，完整代码见附录 D。
- 每幕结束有 3 道课堂观察题，不布置为课后作业。
```

- [ ] **Step 2: 写第 1–12 页（开场 + 需求 + 技术设计）**

每页按五字段写。讲师讲稿每页 250–450 字；第 8 页架构图讲稿要包含"校门—前台—档案室"比喻；第 10 页要解释"为什么不用框架"；第 11 页 ER 图要说明一对多方向。

- [ ] **Step 3: 写第 13–26 页（前端 + 后端）**

第 15 页讲清 CSRF 双提交的两次请求；第 18 页讲按钮三态；第 23 页用"装配线"讲中间件顺序；第 24 页回答"为什么不用 JWT"；第 25 页区分认证与授权。

- [ ] **Step 4: 自检**

Run:
```bash
cd study/04
grep -c '^## P' 第4周-讲解稿.md
grep -c '本页目标' 第4周-讲解稿.md
```
Expected: 至少 26 个页标题、26 个"本页目标"。

**验收:** 第 1–26 页每页五字段齐全；每幕有知识地图与 3 道观察题。

---

### Task 7: 讲解稿第 27–53 页与附录

**Files:**
- Modify: `study/04/第4周-讲解稿.md`（追加）

- [ ] **Step 1: 写第 27–38 页（请求 → 数据库）**

第 28 页十站点要逐站讲；第 31–34 页按"查库→验密→建会话→返回"顺序；第 35–36 页区分上传与下载两条路径；第 37–38 页讲连接池、事务、学校隔离。

- [ ] **Step 2: 写第 39–53 页（后台、测试、发布、收尾）**

第 40 页状态机要讲清"为什么管理员必须过 TOTP"；第 42 页对比两套 Cookie；第 46 页逐段读测试用例；第 49–51 页讲发布顺序；第 53 页只给资料与提问，不布置作业。

- [ ] **Step 3: 写附录 A–D**

- 附录 A：七步演示命令、预期输出、失败兜底（curl 输出/截图/预录屏）。
- 附录 B：术语表 10 条，每条一句人话。
- 附录 C：每幕 3 道观察题参考答案。
- 附录 D：完整代码索引，列出规格第 7 节 5 段代码与辅助引用的 `文件:行号`。

- [ ] **Step 4: 自检页数与字段**

Run:
```bash
cd study/04
grep -c '^## P' 第4周-讲解稿.md
grep -c '本页目标' 第4周-讲解稿.md
```
Expected: 53 与 53。

**验收:** 53 页逐页齐全；附录 A–D 完整；无课后作业。

---

### Task 8: 最终验证

**Files:**
- Modify: 按检查结果修正 `content_*.py`、`helpers.py`、`第4周-讲解稿.md`

- [ ] **Step 1: 全量构建与 QA**

Run:
```bash
cd study/04
python3 build/build_deck.py
python3 build/qa.py
```
Expected: `saved ... with 53 slides`、`QA OK`

- [ ] **Step 2: 跑项目测试，确认演示脚本里的 17/17 仍成立**

Run:
```bash
npm --prefix server test
```
Expected: `# pass 17` / `# fail 0`

- [ ] **Step 3: 跑演示脚本前四步，确认命令与输出**

Run:
```bash
docker ps --filter name=campus2-mysql --format '{{.Names}} {{.Status}}'
curl -s http://127.0.0.1:8088/api/health
npm --prefix server run dev:totp -- --username admin | head -5
```
Expected: 容器 Up；健康检查 `{"data":{"status":"ok","db":"ok"}}`；TOTP 命令输出动态码。若 Node/Nginx 未启动，按部署文档第 12 节启动后重试。

- [ ] **Step 4: 全量渲染并抽查 10 页**

Run:
```bash
cd study/04
python3 build/render_preview.py
```
Expected: `rendered 53 pages`；抽查 p01、p08、p15、p23、p28、p35、p40、p45、p50、p53，确认无缺字、无溢出、页码正确。

- [ ] **Step 5: 对照规格第 12 节验收清单逐项勾选**

用 `docs/superpowers/specs/2026-11-12-week4-fullstack-lecture-design.md` 第 12 节逐条检查；不通过项立即修正并重跑 Step 1/4。

**验收:** 53 页、`QA OK`、测试 17/17、演示命令可跑、渲染无版式错误。

---

### Task 9: 提交（仅在用户明确要求后执行）

**Files:**
- Add: `study/04/第4周-全栈链路.pptx`
- Add: `study/04/第4周-讲解稿.md`
- Add: `study/04/build/`（可选，保留生成脚本）
- Add: `docs/superpowers/specs/2026-11-12-week4-fullstack-lecture-design.md`
- Add: `docs/superpowers/plans/2026-11-12-week4-fullstack-lecture.md`

- [ ] **Step 1: 等用户确认**

不主动提交；用户确认后再执行 `git add` 与 `git commit`。提交信息建议：

```text
docs: 新增第 4 周全栈链路 PPT 与讲解稿
```

---

## Self-Review

**Spec coverage:** 规格第 4 节 53 页、第 5 节逐页清单、第 6 节讲稿五字段、第 7 节 5 段核心代码、第 8 节 9 张图、第 9 节演示脚本、第 12 节验收标准，分别对应 Task 2–8；无遗漏。

**Placeholder scan:** 所有任务均给出文件名、内容契约、运行命令与预期输出；未使用 TBD/TODO/“类似上文”。

**Type consistency:** `SLIDES` 均为 `list[dict]`，字段 `kind/title/subtitle/number/notes/...` 在 Task 1 定义，Task 2–5 复用；`build(slides, out)` 与 `qa.check(path)` 签名一致。
