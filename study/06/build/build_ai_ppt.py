import pathlib
import sys

from pptx import Presentation
from pptx.enum.text import PP_ALIGN

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import theme as T
import helpers as H

OUT = pathlib.Path(__file__).resolve().parents[1] / '第6周-AI应用与Agent.pptx'


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 12.2, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.7, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


def _header(slide, page, total):
    H.add_base(slide, page, total, 'AI 应用实战')


def _box(slide, x, y, w, h, title, body='', fill=T.PANEL, accent=T.BLUE, size=9.0):
    H.add_round_rect(slide, x, y, w, h, fill=fill, line=T.BORDER, radius=0.05)
    H.add_rect(slide, x, y, 0.05, h, fill=accent)
    H.add_text(slide, x + 0.12, y + 0.08, w - 0.2, 0.24, title, size + 0.8,
               T.DARK_BLUE, bold=True)
    if body:
        H.add_text(slide, x + 0.12, y + 0.36, w - 0.2, h - 0.42, body, size,
                   T.BODY, spacing=1.1)


# ---------------------------------------------------------------- 1 封面
def draw_cover(slide, page, total):
    H.add_rect(slide, 0, 0, 13.333, 7.5, fill=T.WHITE)
    H.add_rect(slide, 0, 0, 0.14, 7.5, fill=T.BLUE)
    H.add_text(slide, 0.75, 0.65, 8.5, 0.3, '校内网 2.0 · 第 6 周 · AI 应用实战', 13.0, T.BODY)
    H.add_text(slide, 0.75, 1.1, 8.2, 1.9,
               '从会用 AI\n到做 AI 应用', 40.0, T.DARK_BLUE, bold=True, spacing=1.08)
    H.add_text(slide, 0.78, 3.12, 8.2, 0.4,
               'Agent 放大个人，AI 服务放大系统', 16.0, T.MID_BLUE)
    H.add_rect(slide, 0.78, 3.6, 1.0, 0.04, fill=T.BLUE)
    H.add_text(slide, 0.78, 3.88, 7.9, 0.9,
               '今天讲两条路：怎样让 Agent 帮你做事，\n以及怎样把 AI 能力接进现有系统。',
               13.5, T.BODY, spacing=1.3)

    tags = [
        ('Agent 工具', T.BLUE),
        ('Skills', T.MID_BLUE),
        ('MCP', T.DARK_BLUE),
        ('RAG', T.rgb('70AD47')),
        ('新闻模块', T.rgb('C55A11')),
    ]
    x = 0.78
    for text, color in tags:
        H.add_pill(slide, x, 5.35, 1.55, 0.36, text, fill=color, size=9.5)
        x += 1.68

    H.add_round_rect(slide, 9.15, 1.3, 3.55, 4.7, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 9.4, 1.5, 3.0, 0.3, '今天两张地图', 13.0, T.DARK_BLUE, bold=True)
    rows = [
        ('01', '用 Agent 做事', 'Codex / WorkBuddy\nSkills / MCP'),
        ('02', '把 AI 嵌入系统', 'RAG / 新闻\nAI 服务 / 评估'),
    ]
    y = 2.15
    for num, title, desc in rows:
        H.add_pill(slide, 9.4, y, 0.45, 0.28, num, fill=T.BLUE, size=8.5)
        H.add_text(slide, 9.98, y - 0.02, 2.45, 0.28, title, 11.5, T.TEXT, bold=True)
        H.add_text(slide, 9.98, y + 0.32, 2.45, 0.55, desc, 8.8, T.BODY, spacing=1.15)
        y += 1.15
    H.add_text(slide, 9.4, 4.95, 3.0, 0.7,
               '先用 Agent 学会用 AI，\n再用 AI 服务把能力产品化。',
               9.0, T.MUTED, spacing=1.2)

    H.add_text(slide, 0.78, 6.72, 11.8, 0.3,
               '目标：下课时，你能判断一个需求该用 Agent 解决，还是该做成系统里的 AI 服务。',
               10.5, T.MUTED)
    H.add_text(slide, 11.0, 7.08, 1.9, 0.22, f'{page} / {total}', 10.5, T.BLUE,
               align=PP_ALIGN.RIGHT)


# ---------------------------------------------------------------- 2 两条路
def draw_two_paths(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '今天讲两条路：用 Agent，还是做 AI 服务？',
                '不是二选一；先理解边界，再选合适的入口')

    H.add_round_rect(slide, 0.55, 1.8, 5.95, 3.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.5, 0.3, '路径 A · 用 Agent 做事', 13.0, T.DARK_BLUE, bold=True)
    boxes = [('人', '提目标'), ('Agent', '计划/执行'), ('Skills / MCP', '方法与工具'), ('外部系统', 'GitHub/飞书/库')]
    xs = [0.8, 2.2, 3.65, 5.1]
    for (title, body), x in zip(boxes, xs):
        _box(slide, x, 2.5, 1.2, 0.95, title, body, fill=T.WHITE, size=7.8)
    for x in (2.02, 3.42, 4.87):
        H.add_arrow(slide, x, 2.97, x + 0.13, 2.97, color=T.MID_BLUE, width=1.2)
    H.add_text(slide, 0.8, 3.75, 5.4, 0.5,
               '人负责目标、授权和验收；Agent 负责拆解、调用工具、反复执行。',
               9.2, T.BODY, spacing=1.15)
    H.add_text(slide, 0.8, 4.45, 5.4, 0.5,
               '产物：代码、文档、表格、报告、PR。\n适合：个人提效、开发、资料整理。',
               9.2, T.BODY, spacing=1.2)

    H.add_round_rect(slide, 6.8, 1.8, 5.95, 3.9, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.5, 0.3, '路径 B · 把 AI 做成系统能力', 13.0, T.DARK_BLUE, bold=True)
    flow = [
        ('系统页面 / API', '用户在产品里触发'),
        ('Node：登录 / 学校隔离 / 审计', '权限与业务边界'),
        ('AI 服务：RAG / 摘要 / 分类', 'Prompt、检索、模型调用'),
        ('LLM / Embedding / 模型', '外部能力或自建模型'),
    ]
    y = 2.45
    for idx, (title, body) in enumerate(flow):
        _box(slide, 7.05, y, 5.4, 0.62, title, body, fill=T.PANEL, size=8.4)
        if idx < len(flow) - 1:
            H.add_arrow(slide, 9.75, y + 0.62, 9.75, y + 0.78, color=T.MID_BLUE, width=1.2)
        y += 0.78
    H.add_text(slide, 7.05, 5.45, 5.4, 0.3,
               'AI 是系统的一项能力，不是一个外挂聊天窗口。',
               8.8, T.MUTED)

    _takeaway(slide, 'A 解决“人怎么更快做事”，B 解决“产品怎么具备 AI 能力”。')


# ---------------------------------------------------------------- 3 Agent 是什么
def draw_agent_what(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, 'Agent 不是聊天框：目标 → 计划 → 工具 → 验证',
                '能行动、能观察结果、能修正，才叫 Agent')

    H.add_round_rect(slide, 0.55, 1.8, 6.0, 1.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.6, 0.3, '一个最小定义', 12.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.75, 2.35, 5.55, 0.95,
               'Agent = 目标 + 计划 + 工具 + 记忆 + 循环。\n它不只会回答，还会读文件、跑命令、查系统、改代码，再根据结果继续。',
               9.6, T.BODY, spacing=1.2)

    rows = [
        ['对比', '聊天工具', 'Agent'],
        ['输出', '一段文字', '可验收的结果'],
        ['动作', '人去做', '自己调用工具'],
        ['风险', '说错话', '做错事'],
    ]
    H.add_table(slide, 0.55, 3.85, 6.0, 2.1, rows, [1.3, 2.35, 2.35], font_size=9.0)

    H.add_round_rect(slide, 6.8, 1.8, 5.95, 4.1, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.5, 0.3, '一个最小循环', 12.5, T.DARK_BLUE, bold=True)
    loop = [
        ('1  目标', '说清楚要完成什么'),
        ('2  计划', '先拆步骤，不急着动手'),
        ('3  工具', '读文件、查库、调 API'),
        ('4  观察', '看测试、日志、diff'),
        ('5  修正', '失败就改，再验证'),
    ]
    y = 2.4
    for title, body in loop:
        H.add_round_rect(slide, 7.05, y, 5.35, 0.52, fill=T.PANEL, line=T.BORDER, radius=0.04)
        H.add_text(slide, 7.18, y + 0.08, 1.2, 0.24, title, 9.4, T.DARK_BLUE, bold=True)
        H.add_text(slide, 8.35, y + 0.09, 3.85, 0.24, body, 8.8, T.BODY)
        if y < 4.9:
            H.add_arrow(slide, 9.7, y + 0.52, 9.7, y + 0.62, color=T.MID_BLUE, width=1.0)
        y += 0.72

    H.add_text(slide, 0.55, 6.15, 12.2, 0.25,
               '例子：Codex 读代码、跑测试、改文件；WorkBuddy 读本地文件、做表格、生成报告。',
               9.2, T.MUTED)
    _takeaway(slide, 'Agent 的核心不是“会聊”，而是“有计划地调用工具，并对结果负责”。')


# ---------------------------------------------------------------- 4 用 Agent
def draw_agent_use(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '用 Agent 的正确姿势：先说清楚，再让它动手',
                '目标、边界、验收标准，比“帮我做个网站”更重要')

    H.add_text(slide, 0.55, 1.8, 5.8, 0.3, '五步工作法', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 2.2, 5.75, 3.8, [
        ('说清目标：要交付什么，不要什么', 0, False),
        ('限定范围：只改哪个目录、哪些文件', 0, False),
        ('先要计划：让它拆步骤，再批准执行', 0, False),
        ('小步执行：一次一件事，留下可检查的中间结果', 0, False),
        ('验证提交：跑测试、看 diff、写清楚做了什么', 0, False),
    ], size=9.6, gap=0.10)

    prompt = '''目标：给校园网 2.0 增加真题 RAG 问答
范围：只改 app/server 和 app/web，不动部署
验收：
- 回答必须带文件名和页码
- 10 个评估问题通过
- 不跨学校检索
先给计划，不要直接改代码。'''
    H.add_code_block(slide, 6.75, 1.8, 6.05, 2.3, prompt, ())
    H.add_text(slide, 6.8, 4.35, 5.95, 0.25, '工具侧的三个习惯', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.82, 4.7, 5.9, 1.3, [
        'Codex：用 /plan 先看计划，用 AGENTS.md 固定规则',
        'WorkBuddy：只授权必要目录，检查最终产物',
        '任何 Agent：密钥、生产库、发布权限都要隔离',
    ], size=8.8, gap=0.04)

    _takeaway(slide, '好的 Agent 任务 = 清晰目标 + 明确边界 + 可验证的验收标准。')


# ---------------------------------------------------------------- 5 Codex / WorkBuddy
def draw_agent_tools(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '两个典型入口：Codex 与 WorkBuddy',
                '一个偏代码工程，一个偏办公与多模态任务；共同点是“会执行”')

    H.add_round_rect(slide, 0.55, 1.8, 5.95, 3.65, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.5, 0.3, 'Codex 类：编码 Agent', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.35, 5.55, 2.35, [
        '读代码库、改文件、跑测试、看 diff',
        '支持计划模式、AGENTS.md、Skills',
        '有沙盒和权限审批，高危操作要确认',
        '适合：功能开发、修 bug、重构、代码审查',
    ], size=9.2, gap=0.08)
    H.add_text(slide, 0.77, 4.85, 5.4, 0.35,
               '例：修一个 bug → 补测试 → 开 PR → 等审查',
               8.6, T.MUTED)

    H.add_round_rect(slide, 6.8, 1.8, 5.95, 3.65, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.5, 0.3, 'WorkBuddy 类：办公 Agent', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.02, 2.35, 5.55, 2.35, [
        '一句话描述任务，自主拆解并执行',
        '读本地文件、做表格/PPT/报告',
        '通过连接器、MCP 接入企业系统',
        '适合：资料整理、周报、数据分析、课件',
    ], size=9.2, gap=0.08)
    H.add_text(slide, 7.02, 4.85, 5.4, 0.35,
               '例：把 10 份 PDF 整理成一张对比表',
               8.6, T.MUTED)

    H.add_round_rect(slide, 0.55, 5.65, 12.2, 0.62, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 0.78, 5.74, 11.8, 0.4,
               '共同底线：Agent 可以“动手”，但人必须保留授权、审查和回滚能力。',
               10.2, T.DARK_BLUE, bold=True)
    _takeaway(slide, '先用 Agent 放大自己，再把它当成“会用 AI”的入口，而不是自动上线按钮。')


# ---------------------------------------------------------------- 6 Skills / MCP
def draw_skills_mcp(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '方向一：给 Agent 写 Skills、接 MCP',
                'Agent 会执行；Skills 告诉它“怎么做”，MCP 告诉它“能连什么”')

    _box(slide, 0.55, 2.2, 2.0, 1.05, 'Agent', 'Codex / WorkBuddy', fill=T.PANEL, size=9.5)
    _box(slide, 3.0, 1.85, 2.45, 0.9, 'Skills', '可复用指令 + 脚本 + 资源', fill=T.WHITE, size=8.8)
    _box(slide, 3.0, 3.0, 2.45, 0.9, 'MCP', '标准工具/资源协议', fill=T.WHITE, size=9.0)
    H.add_round_rect(slide, 6.05, 1.85, 3.0, 2.15, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 6.2, 1.98, 2.7, 0.25, '外部系统', 10.0, T.DARK_BLUE, bold=True)
    ext = ['GitHub / Git', '飞书 / 文档', 'MySQL / 业务库', '浏览器 / 本地文件']
    y = 2.35
    for item in ext:
        H.add_text(slide, 6.2, y, 2.7, 0.26, '· ' + item, 8.6, T.BODY)
        y += 0.36
    H.add_arrow(slide, 2.55, 2.45, 2.95, 2.3, color=T.MID_BLUE, width=1.2)
    H.add_arrow(slide, 2.55, 2.95, 2.95, 3.35, color=T.MID_BLUE, width=1.2)
    H.add_arrow(slide, 5.45, 2.3, 6.0, 2.45, color=T.MID_BLUE, width=1.2)
    H.add_arrow(slide, 5.45, 3.45, 6.0, 3.4, color=T.MID_BLUE, width=1.2)

    H.add_text(slide, 0.55, 4.45, 8.5, 0.3, '什么时候用哪个？', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 4.8, 8.4, 1.25, [
        '重复出现的流程 → 写 Skill：发布检查、课件生成、代码审查',
        '要连接外部系统 → 做 MCP：查真题、查课程状态、读 GitHub Issue',
        'Skill 是“做事的方法”，MCP 是“能用的工具”，两者可以组合',
    ], size=8.8, gap=0.04)

    H.add_round_rect(slide, 9.3, 1.85, 3.45, 4.2, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 9.5, 1.98, 3.0, 0.25, '校园 2.0 的例子', 10.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 9.52, 2.35, 3.0, 3.3, [
        'Skill：release-check（发版前检查）',
        'Skill：ppt-review（课件质检）',
        'MCP：search_exams（按学校检索）',
        'MCP：get_course_status（课程状态）',
    ], size=8.2, gap=0.08)
    _takeaway(slide, '方向一的关键：把“人的经验”沉淀成 Skill，把“系统能力”暴露成 MCP。')


# ---------------------------------------------------------------- 7 系统调用 AI
def draw_system_ai(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '方向二：让系统调用 AI，而不是让人去开聊天窗',
                'AI 能力藏在产品后面：权限、数据、审计仍由系统负责')

    boxes = [
        (0.55, 2.0, 1.9, 'Browser', '页面/表单'),
        (2.95, 2.0, 1.75, 'Nginx', 'HTTPS/路由'),
        (5.15, 2.0, 2.25, 'Node API', '登录/学校/配额/审计'),
        (8.0, 2.0, 2.2, 'AI 服务', 'RAG/摘要/分类'),
        (10.75, 2.0, 2.0, 'LLM / 模型', '生成/Embedding'),
    ]
    for x, y, w, title, body in boxes:
        _box(slide, x, y, w, 0.9, title, body, fill=T.PANEL, size=8.6)
    for x in (2.48, 4.72, 7.43, 10.23):
        H.add_arrow(slide, x, 2.45, x + 0.18, 2.45, color=T.MID_BLUE, width=1.2)

    _box(slide, 8.0, 3.35, 2.2, 0.85, 'MySQL / 向量索引', '文档、切分、日志', fill=T.WHITE, size=8.4)
    H.add_arrow(slide, 9.1, 2.9, 9.1, 3.32, color=T.MUTED, width=1.0)
    H.add_text(slide, 10.35, 3.62, 2.4, 0.3, 'AI 服务可读写索引', 8.0, T.MUTED)

    H.add_text(slide, 0.55, 4.55, 12.2, 0.3, '系统侧必须守住四件事', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 4.95, 5.9, 1.35, [
        '身份与权限：用户能看什么，AI 才能检索什么',
        '学校隔离：school_id 必须进入检索和工具调用',
        '审计与配额：记录谁问了什么、花了多少 token',
    ], size=8.8, gap=0.04)
    H.add_bullets(slide, 6.8, 4.95, 5.9, 1.35, [
        '超时与降级：AI 挂了，主站不能挂',
        '密钥只在服务端：前端永远拿不到 API Key',
        '评估与回归：改 Prompt 要重跑评估集',
    ], size=8.8, gap=0.04)
    _takeaway(slide, '方向二的关键：系统拥有权限和数据，AI 只提供“生成/理解/检索”能力。')


# ---------------------------------------------------------------- 8 对比
def draw_compare(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '两条路怎么选？', '看入口、控制权、数据边界和风险，不看“哪个更酷”')

    rows = [
        ['维度', '路径 A：用 Agent', '路径 B：系统调用 AI'],
        ['入口', '人的工作台', '产品页面 / API'],
        ['控制权', '人提目标、审批、验收', '系统定义流程和权限'],
        ['数据边界', '本地文件、授权系统', '服务端数据、按用户隔离'],
        ['交付物', '代码、文档、PR、报告', '回答、摘要、分类、推荐'],
        ['主要风险', '误操作、密钥泄露、越权', '幻觉、注入、成本、延迟'],
        ['适合', '开发提效、资料整理、个人助理', '面向用户的 AI 产品能力'],
    ]
    H.add_table(slide, 0.55, 1.85, 12.2, 3.85, rows, [1.55, 5.3, 5.35], font_size=8.9)

    H.add_round_rect(slide, 0.55, 5.95, 5.9, 0.35, fill=T.INFO, line=None, radius=0.2)
    H.add_text(slide, 0.75, 6.0, 5.5, 0.25, '先用 Agent：学习成本低，反馈快', 9.2,
               T.DARK_BLUE, bold=True)
    H.add_round_rect(slide, 6.85, 5.95, 5.9, 0.35, fill=T.WARN, line=None, radius=0.2)
    H.add_text(slide, 7.05, 6.0, 5.5, 0.25, '再做 AI 服务：要评估、要隔离、要上线', 9.2,
               T.DARK_BLUE, bold=True)
    _takeaway(slide, 'Agent 让个人变快，AI 服务让产品变聪明；两者都要求“可验证”。')


# ---------------------------------------------------------------- 9 RAG 案例
def draw_rag_case(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '案例 1：真题 RAG 问答',
                '把“搜到哪几页”变成“有依据的回答”')

    steps = [
        ('提问', '用户问一道题'),
        ('权限', '登录 + school_id'),
        ('检索', 'Top-K 真题片段'),
        ('生成', '带上下文回答'),
        ('引用', '文件 + 页码'),
    ]
    xs = [0.55, 3.0, 5.45, 7.9, 10.35]
    for (title, body), x in zip(steps, xs):
        _box(slide, x, 1.95, 2.1, 0.9, title, body, fill=T.PANEL, size=8.8)
    for x in (2.68, 5.13, 7.58, 10.03):
        H.add_arrow(slide, x, 2.4, x + 0.25, 2.4, color=T.MID_BLUE, width=1.3)

    H.add_text(slide, 0.55, 3.25, 5.7, 0.3, '数据管道', 11.5, T.DARK_BLUE, bold=True)
    pipe = [('PDF', '真题文件'), ('解析', '文本 + 页码'), ('切分', 'chunk'), ('Embedding', '向量索引')]
    x = 0.55
    for title, body in pipe:
        _box(slide, x, 3.65, 1.35, 0.85, title, body, fill=T.WHITE, size=7.8)
        x += 1.5
    H.add_text(slide, 0.55, 4.7, 5.7, 0.55,
               '先做小：1 个 PDF、30 个问题、Top-5 检索。\n不要一开始上复杂向量数据库。',
               8.8, T.BODY, spacing=1.2)

    H.add_round_rect(slide, 6.8, 3.2, 5.95, 2.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 3.35, 5.5, 0.3, '产品要求', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.02, 3.75, 5.5, 1.8, [
        '回答必须带“依据：文件 + 页码”',
        '检索不到就拒答，不要编',
        '只检索本校资料，绝不跨学校',
        '记录问题、命中片段、回答和反馈',
    ], size=8.8, gap=0.04)
    _takeaway(slide, 'RAG 的价值不是“让模型知道更多”，而是“让回答有依据、可追溯”。')


# ---------------------------------------------------------------- 10 RAG 工程
def draw_rag_engineering(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, 'RAG 的四个工程问题', '切分、召回、引用、拒答；每一个都要评估')

    code = '''chunks = split(pdf, size=800, overlap=120)
chunks = attach_meta(chunks, school_id, file_id, page)
vectors = embed(chunks)
hits = top_k(query_vec, school_id, k=5)
answer = llm(system, hits, question)
return answer + citations(hits)'''
    H.add_code_block(slide, 0.55, 1.85, 6.15, 2.7, code, ())

    cards = [
        ('切分', '按题目/段落切，保留页码与标题'),
        ('召回', 'Top-K 先看 recall，不要只看最终回答'),
        ('引用', '引用到文件 + 页码，能点开原文'),
        ('拒答', '没有依据就说不知道，不猜'),
    ]
    positions = [(7.0, 1.85), (9.85, 1.85), (7.0, 3.35), (9.85, 3.35)]
    for (title, body), (x, y) in zip(cards, positions):
        _box(slide, x, y, 2.7, 1.3, title, body, fill=T.PANEL, size=8.5)

    H.add_round_rect(slide, 0.55, 5.45, 12.2, 0.75, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 0.75, 5.55, 11.8, 0.5,
               '评估：recall@5、引用准确率、回答正确率、拒答正确率；每次改 Prompt/切分都重跑。',
               9.8, T.DARK_BLUE, bold=True)
    _takeaway(slide, '没有评估集的 RAG 只是演示；有评估，才配叫功能。')


# ---------------------------------------------------------------- 11 新闻案例
def draw_news_case(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '案例 2：校园新闻模块',
                'AI 负责“理解与筛选”，代码负责“抓取、去重、发布”')

    top = [('来源白名单', 'RSS / 官网'), ('定时抓取', '后台任务'), ('去重', 'URL/标题/指纹'), ('AI 分类', '是否相关')]
    x = 0.55
    for title, body in top:
        _box(slide, x, 1.95, 2.85, 0.9, title, body, fill=T.PANEL, size=8.8)
        x += 3.05
    bottom = [('AI 摘要/标签', '标题、摘要、标签'), ('管理员审核', '通过/修改/拒绝'), ('发布', '新闻卡片 + 来源')]
    x = 0.55
    for title, body in bottom:
        _box(slide, x, 3.25, 3.7, 0.9, title, body, fill=T.WHITE, size=8.8)
        x += 4.0
    H.add_arrow(slide, 3.4, 2.85, 3.55, 3.2, color=T.MID_BLUE, width=1.0)
    H.add_arrow(slide, 7.25, 2.85, 7.4, 3.2, color=T.MID_BLUE, width=1.0)
    H.add_arrow(slide, 11.1, 2.85, 11.2, 3.2, color=T.MID_BLUE, width=1.0)

    H.add_text(slide, 0.55, 4.55, 5.8, 0.3, 'AI 做什么', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 4.9, 5.7, 1.25, [
        '判断新闻与学校/学生的相关性',
        '生成摘要、标签、推荐栏目',
        '发现重复或低质量内容，辅助审核',
    ], size=8.8, gap=0.04)
    H.add_text(slide, 6.8, 4.55, 5.8, 0.3, '代码必须做什么', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.82, 4.9, 5.7, 1.25, [
        '抓取、重试、限速、robots/版权检查',
        'URL/标题指纹去重，保留原始链接',
        '人工审核后才能发布，绝不自动上线',
    ], size=8.8, gap=0.04)
    _takeaway(slide, '新闻模块的核心不是“爬全网”，而是“可控来源 + AI 筛选 + 人工把关”。')


# ---------------------------------------------------------------- 12 新闻边界
def draw_news_boundary(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '新闻模块的边界：先做可控的校内新闻',
                'AI 可以提速，但不能替你对真实性、版权和声誉负责')

    H.add_text(slide, 0.55, 1.8, 6.0, 0.3, '上线前检查', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 2.2, 5.9, 3.2, [
        '来源白名单：学校官网、官方公众号、RSS',
        '遵守 robots、版权和转载规则',
        '摘要必须给原文链接，不伪造事实',
        '重复内容去重，低质量内容不进入审核队列',
        '人工审核通过后才发布，保留操作审计',
    ], size=9.2, gap=0.08)

    rows = [
        ['指标', '看什么'],
        ['相关性', '推给学生的新闻是否真的相关'],
        ['摘要忠实度', '摘要是否歪曲原文'],
        ['重复率', '同一新闻是否多次出现'],
        ['审核通过率', 'AI 推荐质量是否稳定'],
    ]
    H.add_table(slide, 6.6, 2.0, 6.1, 2.55, rows, [1.6, 4.5], font_size=8.8)

    H.add_round_rect(slide, 6.6, 4.85, 6.1, 0.9, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 6.8, 4.98, 5.75, 0.6,
               '先做“校内通知 + RSS”，不要一上来做全网爬虫；\n先人工审核，再逐步自动化。',
               9.2, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, 'AI 新闻的底线：来源可信、摘要忠实、人工可拦、发布可追溯。')


# ---------------------------------------------------------------- 13 路线
def draw_roadmap(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '4 周实施路线与两人分工',
                '一个做 RAG，一个做新闻；共用评估与网关，互相审查')

    weeks = [
        ('Week 1', '用 Agent + 立项', 'Codex/WorkBuddy 实战\n需求、边界、评估集'),
        ('Week 2', 'RAG v0', '1 个 PDF\nTop-5 检索 + 引用'),
        ('Week 3', '新闻管道', '抓取/去重\n分类 + 摘要 + 审核'),
        ('Week 4', '部署 + 答辩', '日志、成本、失败案例\n交叉评审'),
    ]
    x = 0.55
    for idx, (week, title, body) in enumerate(weeks):
        H.add_round_rect(slide, x, 1.9, 2.85, 1.85, fill=T.PANEL if idx % 2 == 0 else T.WHITE,
                         line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.15, 2.05, 0.9, 0.26, week, fill=T.BLUE, size=8.0)
        H.add_text(slide, x + 0.15, 2.42, 2.55, 0.28, title, 10.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.15, 2.8, 2.55, 0.8, body, 8.2, T.BODY, spacing=1.15)
        x += 3.05

    rows = [
        ['角色', '负责', '共同交付'],
        ['学生 A', '真题 RAG 问答', '评估集、失败案例、演示'],
        ['学生 B', '新闻抓取与审核', '评估集、失败案例、演示'],
        ['老师', 'AI 网关、评估规范、代码评审', '成本/安全/上线标准'],
    ]
    H.add_table(slide, 0.55, 4.15, 12.2, 1.7, rows, [1.3, 5.0, 5.9], font_size=8.8)
    _takeaway(slide, '两条线都要走完“数据 → 模型/检索 → 评估 → 安全 → 部署”，不是只做 demo。')


# ---------------------------------------------------------------- 14 练习
def draw_exercise(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '课堂练习与作业', '先会用，再做出来，最后用评估证明它可靠')

    cards = [
        ('1  用 Agent', '用 Codex 或 WorkBuddy 完成一个小任务，\n记录计划、改动、验证结果。'),
        ('2  做 RAG', '给 1 个 PDF 建索引，\n实现“回答 + 文件/页码引用”。'),
        ('3  写评估', '10 个问题：6 个可答、2 个不可答、\n2 个恶意/注入问题。'),
    ]
    x = 0.55
    for title, body in cards:
        H.add_round_rect(slide, x, 1.9, 3.85, 2.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, 2.05, 3.5, 0.3, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 2.55, 3.5, 1.2, body, 9.2, T.BODY, spacing=1.2)
        x += 4.0

    H.add_text(slide, 0.55, 4.45, 12.2, 0.3, '课后交付', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 4.85, 5.9, 1.3, [
        '3 个 PDF 入库，20 个评估问题',
        '1 份失败案例记录：错了什么、为什么',
        '1 张 AI 请求链路图',
    ], size=9.0, gap=0.05)
    H.add_bullets(slide, 6.8, 4.85, 5.9, 1.3, [
        '成本与延迟：每次请求多少 token、多少秒',
        '安全：跨学校、注入、密钥泄露的检查结果',
        '下次课先讲失败，不先讲成功',
    ], size=9.0, gap=0.05)
    _takeaway(slide, 'AI 课的作业不是“跑通”，而是“能说明它什么时候会错”。')


# ---------------------------------------------------------------- 15 总结
def draw_summary(slide, page, total):
    _header(slide, page, total)
    H.add_title(slide, '记住两句话', '会用 AI 是起点，把 AI 做成能力才是工程')

    H.add_round_rect(slide, 0.55, 1.95, 5.95, 2.0, fill=T.PANEL, line=T.BORDER, radius=0.06)
    H.add_text(slide, 0.78, 2.15, 5.5, 0.3, 'Agent 放大个人', 17.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.78, 2.65, 5.45, 1.0,
               '会描述目标、会计划、会给工具、\n会验收结果。',
               12.0, T.BODY, spacing=1.3)

    H.add_round_rect(slide, 6.8, 1.95, 5.95, 2.0, fill=T.WHITE, line=T.BORDER, radius=0.06)
    H.add_text(slide, 7.03, 2.15, 5.5, 0.3, 'AI 服务放大系统', 17.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 7.03, 2.65, 5.45, 1.0,
               '有数据、有权限、有评估、\n有日志、有成本边界。',
               12.0, T.BODY, spacing=1.3)

    H.add_text(slide, 0.55, 4.55, 12.2, 0.35, '下一步：先窄，再做深', 12.0, T.MID_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 4.95, 5.9, 1.2, [
        '拿一个真实 PDF，做 RAG v0',
        '拿一个真实需求，写 Agent 任务卡',
        '拿一个失败案例，做一次评估',
    ], size=9.0, gap=0.04)
    H.add_text(slide, 6.8, 4.95, 5.9, 1.0,
               '课程仓库：github.com/stone2005/campus2.0-course\n'
               '应用仓库：github.com/stone2005/campus2.0-app',
               8.8, T.MUTED, spacing=1.35)
    _takeaway(slide, '先用 Agent 学会用 AI，再用 AI 服务把能力变成产品；两条路，今天都打开。')


SLIDES = [
    {'draw': draw_cover, 'notes': '开场：今天不是讲模型原理，而是讲两条使用 AI 的路径。第一条是让 Agent 帮人做事，第二条是把 AI 能力接进系统。先建立这张地图，后面所有内容都挂在这两条路上。'},
    {'draw': draw_two_paths, 'notes': '两条路：A 是人的工作台，人在环里；B 是系统能力，权限和数据由系统控制。先说明它们不是二选一，而是两个入口。'},
    {'draw': draw_agent_what, 'notes': 'Agent 的本质是循环：目标、计划、工具、观察、修正。强调它和聊天工具的区别：聊天给建议，Agent 会动手，所以风险和验收要求更高。'},
    {'draw': draw_agent_use, 'notes': '用 Agent 之前先把目标、边界、验收写清楚。让学生记住这个任务卡模板；以后无论用 Codex 还是 WorkBuddy，都先要计划再执行。'},
    {'draw': draw_agent_tools, 'notes': 'Codex 偏代码工程，WorkBuddy 偏办公和多模态任务。不要陷入工具对比，重点是两者都需要授权、审查和回滚。'},
    {'draw': draw_skills_mcp, 'notes': '方向一：Skills 是沉淀方法，MCP 是连接系统。举校园 2.0 的例子：release-check 是 Skill，search_exams 是 MCP 工具。'},
    {'draw': draw_system_ai, 'notes': '方向二：系统调用 AI。浏览器、Nginx、Node、AI 服务、模型形成一条链路；Node 负责权限、学校隔离、审计和配额，AI 服务只做生成/检索。'},
    {'draw': draw_compare, 'notes': '对比两条路：入口、控制权、数据边界、交付物、风险。结论是先用 Agent 学习，再把稳定能力做成 AI 服务。'},
    {'draw': draw_rag_case, 'notes': '案例一：真题 RAG。提问、权限、检索、生成、引用五步；数据管道是 PDF、解析、切分、Embedding。第一版只做一个 PDF、30 个问题。'},
    {'draw': draw_rag_engineering, 'notes': 'RAG 的四个工程问题：切分、召回、引用、拒答。重点讲评估：recall@5、引用准确率、回答正确率、拒答正确率。没有评估不算完成。'},
    {'draw': draw_news_case, 'notes': '案例二：新闻模块。AI 做分类、摘要、标签；代码做抓取、去重、审核、发布。不要把抓取和发布交给模型。'},
    {'draw': draw_news_boundary, 'notes': '新闻的边界：来源白名单、版权、真实性、去重、人工审核。先做校内通知和 RSS，不要做全网爬虫。'},
    {'draw': draw_roadmap, 'notes': '4 周路线：第一周用 Agent 并立项，第二周 RAG，第三周新闻，第四周部署和答辩。两个学生分工，共用评估和网关，互相审查。'},
    {'draw': draw_exercise, 'notes': '课堂练习：用 Agent 完成一个小任务，做 RAG v0，写 10 个评估问题。作业重点不是成功案例，而是失败记录。'},
    {'draw': draw_summary, 'notes': '收尾：Agent 放大个人，AI 服务放大系统。先用 Agent 学会用 AI，再把能力产品化。最后留时间回答问题。'},
]


def build():
    prs = Presentation()
    prs.slide_width = T.SLIDE_W
    prs.slide_height = T.SLIDE_H
    total = len(SLIDES)
    for idx, spec in enumerate(SLIDES, start=1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        spec['draw'](slide, idx, total)
        H.add_note(slide, spec['notes'])
    prs.save(OUT)
    print(f'saved {OUT} with {total} slides')


if __name__ == '__main__':
    build()
