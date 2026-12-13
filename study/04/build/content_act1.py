import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from content_act0_2 import draw_roles, draw_function_map


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P16
def draw_funnel(slide, spec):
    layers = [
        ('01', '客户要求 / 调研', '访谈、问卷、竞品、客户原话——这不是需求', 5.9, T.MUTED, T.WHITE),
        ('02', '用户需求', '谁在什么场景下，要解决什么问题', 5.4, T.MID_BLUE, T.WHITE),
        ('03', '产品定义', '做什么、不做什么、优先级与范围', 4.9, T.BLUE, T.WHITE),
        ('04', '详细规格', '用户故事/用例、验收标准、非功能、异常', 4.4, T.DARK_BLUE, T.WHITE),
    ]
    center = 3.45
    y = 1.8
    for num, title, desc, width, fill, color in layers:
        x = center - width / 2
        H.add_rect(slide, x, y, width, 0.95, fill=fill, line=None)
        H.add_text(slide, x + 0.15, y + 0.12, 0.45, 0.26, num, 11.0, T.ACCENT, bold=True)
        H.add_text(slide, x + 0.65, y + 0.1, width - 0.8, 0.3, title, 12.5, color, bold=True)
        H.add_text(slide, x + 0.65, y + 0.5, width - 0.8, 0.3, desc, 9.5, color)
        y += 1.05
    H.add_text(slide, 0.55, 6.0, 6.2, 0.3, '上一层是下一层的输入；越往下越具体、越可验证。',
               9.8, T.DARK_BLUE, bold=True)
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, '从收集到规格：六步', 14.0, T.DARK_BLUE, bold=True)
    steps = [
        ('1', '收集原始诉求', '访谈、问卷、客服记录、竞品'),
        ('2', '归类与去重', '按角色、场景、频率合并'),
        ('3', '写用户故事 / 用例', '角色+目标+价值；主流程+异常流'),
        ('4', '评审', '客户确认、开发评估、测试可验'),
        ('5', '写详细规格', '范围、非功能、边界、错误码'),
        ('6', '验收标准', 'Given-When-Then，能直接测试'),
    ]
    y = 2.2
    for num, title, desc in steps:
        H.add_pill(slide, 6.95, y, 0.38, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, 7.45, y - 0.02, 2.2, 0.26, title, 10.8, T.TEXT, bold=True)
        H.add_text(slide, 9.75, y - 0.02, 2.7, 0.26, desc, 9.0, T.BODY)
        y += 0.63
    _takeaway(slide, '调研不是需求；需求要能被别人理解、被开发实现、被测试验收。')


# ---------------------------------------------------------------- P17
def draw_user_story(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 4.45, 4.3, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 3.95, 0.3, '用户故事模板', 14.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.8, 2.45, 3.95, 0.9,
               '作为 <角色>，\n我希望 <目标>，\n以便 <价值>。',
               15.0, T.BLUE, bold=True, spacing=1.3)
    H.add_text(slide, 0.8, 3.55, 3.95, 2.2,
               '3C：Card（卡片）、Conversation（对话）、\nConfirmation（确认）。\n\n'
               'INVEST：独立、可协商、有价值、\n可估算、足够小、可测试。\n\n'
               '用户故事不是规格，是对话的起点。',
               9.8, T.BODY, spacing=1.25)
    H.add_round_rect(slide, 5.25, 1.8, 7.3, 4.3, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 5.5, 1.95, 6.8, 0.3, '校园网例子：上传真题', 14.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 5.5, 2.4, 6.8, 0.6,
               '作为学生，我希望上传真题后能看到审核状态，\n以便知道什么时候可以下载。',
               11.5, T.TEXT, bold=True, spacing=1.25)
    H.add_text(slide, 5.5, 3.15, 6.8, 0.3, '验收标准（Given-When-Then）', 10.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 5.5, 3.55, 6.8, 2.3, [
        'Given 已登录且文件为 PDF ≤20MB，When 提交，Then 状态为 pending。',
        'Given 管理员审核通过，When 学生查看，Then 状态 approved 且可下载。',
        'Given 文件类型错误，When 提交，Then 返回 422 并提示支持格式。',
    ], size=10.0, gap=0.1)
    H.add_text(slide, 5.5, 5.85, 6.8, 0.25,
               '坏故事：学生要能上传。好故事：角色、目标、价值、验收标准都清楚。',
               9.2, T.DANGER, bold=True)
    _takeaway(slide, '用户故事写“谁要什么、为什么”；验收标准写“怎样算做到”。')


# ---------------------------------------------------------------- P18
def draw_use_case(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.5, 4.3, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 6.0, 0.3, '用例：上传真题', 14.0, T.DARK_BLUE, bold=True)
    rows = [
        ('参与者', '学生（已登录、active）'),
        ('前置条件', '登录有效；学校可用；用户未被禁用'),
        ('主流程', '① 选择文件 ② 填标题/科目/学期 ③ 提交 ④ 校验类型与大小 ⑤ 写 files/exams，状态 pending'),
        ('异常流', '文件过大 422；类型不对 422；未登录 401；学校停用 403；数据库失败回滚'),
        ('后置条件', '真题状态 pending；管理员待审核列表可见'),
    ]
    y = 2.4
    for label, text in rows:
        H.add_text(slide, 0.8, y, 1.2, 0.26, label, 9.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, 2.0, y - 0.02, 4.85, 0.5, text, 9.2, T.BODY, spacing=1.15)
        y += 0.7
    H.add_text(slide, 7.35, 1.75, 5.2, 0.3, '用例图（简化）', 13.0, T.DARK_BLUE, bold=True)
    H.add_rect(slide, 7.5, 3.6, 0.6, 1.2, fill=T.BLUE, shape=MSO_SHAPE.RECTANGLE)
    H.add_text(slide, 7.45, 4.85, 0.7, 0.24, '学生', 9.5, T.TEXT, align=PP_ALIGN.CENTER)
    H.add_rect(slide, 11.2, 3.6, 0.6, 1.2, fill=T.DARK_BLUE, shape=MSO_SHAPE.RECTANGLE)
    H.add_text(slide, 11.1, 4.85, 0.8, 0.24, '管理员', 9.5, T.TEXT, align=PP_ALIGN.CENTER)
    use_cases = [
        ('登录', 2.05, T.BLUE),
        ('上传真题', 2.85, T.BLUE),
        ('下载真题', 3.65, T.BLUE),
        ('审核真题', 4.45, T.DARK_BLUE),
    ]
    for name, y, color in use_cases:
        H.add_rect(slide, 8.6, y, 1.9, 0.48, fill=T.WHITE, line=color,
                   shape=MSO_SHAPE.OVAL)
        H.add_text(slide, 8.65, y + 0.1, 1.8, 0.26, name, 9.0, T.TEXT, align=PP_ALIGN.CENTER)
    for y in [2.24, 3.04, 3.84]:
        H.add_arrow(slide, 8.1, 3.9, 8.6, y, color=T.MUTED, width=1.0)
    H.add_arrow(slide, 11.2, 4.0, 10.5, 2.24, color=T.MUTED, width=1.0)
    H.add_arrow(slide, 11.2, 4.5, 10.5, 4.69, color=T.MUTED, width=1.0)
    _takeaway(slide, '用例 = 参与者 + 目标 + 主流程 + 异常流；异常流是完整性的关键。')


# ---------------------------------------------------------------- P19
def draw_template(slide, spec):
    items = [
        ('01 背景与目标', '解决什么问题；成功指标是什么'),
        ('02 用户与角色', '学生、管理员、平台；各自目标'),
        ('03 范围', 'P0 做什么、不做什么；优先级'),
        ('04 功能需求', '用户故事/用例编号；主流程与异常'),
        ('05 非功能需求', '性能、安全、可用性、兼容性'),
        ('06 异常与边界', '未登录、待审核、文件错、跨校'),
        ('07 验收标准', 'Given-When-Then；可直接测试'),
        ('08 依赖与风险', '邮件、存储、上线窗口、回滚'),
    ]
    for idx, (title, body) in enumerate(items):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 6.0
        y = 1.8 + row * 1.08
        H.add_round_rect(slide, x, y, 5.75, 0.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.1, 2.4, 0.26, title, 11.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 2.55, y + 0.12, 3.0, 0.5, body, 9.3, T.BODY, spacing=1.15)
    _takeaway(slide, '模板不是形式，是防遗漏的检查表；没有验收标准的需求等于没写。')


# ---------------------------------------------------------------- P20
def draw_req_vs_solution(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.75, 3.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.2, 0.3, '需求：谁 + 场景 + 目标 + 约束', 13.5, T.DARK_BLUE, bold=True)
    reqs = [
        '学生能快速找到本校本学期的高数真题',
        '管理员审核注册时能看出风险',
        '跨校数据不能互看',
    ]
    y = 2.45
    for text in reqs:
        H.add_text(slide, 0.8, y, 5.25, 0.45, f'· {text}', 10.5, T.BODY)
        y += 0.95
    H.add_round_rect(slide, 6.75, 1.8, 5.75, 3.9, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.2, 0.3, '解决方案：具体怎么做', 13.5, T.MID_BLUE, bold=True)
    sols = [
        '按科目 + 学期筛选的列表页',
        '显示校园邮箱域名、学号、待审核列表',
        '每条 SQL 带 school_id，跨校返回 404',
    ]
    y = 2.45
    for text in sols:
        H.add_text(slide, 7.0, y, 5.25, 0.45, f'· {text}', 10.5, T.BODY)
        y += 0.95
    H.add_text(slide, 0.55, 5.9, 11.95, 0.4,
               '常见错误：把“做一个搜索框”当成需求。搜索框是方案；需求是“学生要能快速找到真题”。',
               10.2, T.DANGER, bold=True)
    _takeaway(slide, '先写需求，再写方案；方案可以换，需求不能丢。')


# ---------------------------------------------------------------- P21
def draw_nfr(slide, spec):
    nfr = [
        ('性能', '首页 2 秒内；列表分页'),
        ('安全', '密码哈希、CSRF、权限、文件鉴权'),
        ('可用性', '99.5%；故障可恢复'),
        ('兼容性', 'Chrome/Edge；移动端可用'),
        ('可维护性', '日志、审计、备份、迁移'),
        ('合规', '隐私、数据保留、访问控制'),
    ]
    for idx, (title, body) in enumerate(nfr):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 3.1
        y = 1.8 + row * 1.1
        H.add_round_rect(slide, x, y, 2.95, 0.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.14, y + 0.1, 2.6, 0.26, title, 11.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.14, y + 0.45, 2.65, 0.4, body, 8.8, T.BODY, spacing=1.1)
    H.add_text(slide, 6.55, 1.75, 5.9, 0.3, '出错情况：必须写清楚“发生什么、返回什么”', 11.0, T.DARK_BLUE, bold=True)
    errors = [
        '未登录 → 401，跳登录页',
        '会话过期 → 401，清 Cookie',
        '待审核 → 403 USER_PENDING',
        '被驳回 → 403，显示原因',
        '学校停用 → 403，禁止操作',
        '文件过大 → 422，提示 20MB',
        '类型错误 → 422，提示 PDF/JPG/PNG',
        '跨校访问 → 404，不暴露存在',
    ]
    y = 2.15
    for text in errors:
        H.add_text(slide, 6.6, y, 5.8, 0.28, f'· {text}', 9.5, T.BODY)
        y += 0.42
    H.add_text(slide, 0.55, 5.55, 5.9, 0.3, '三条硬约束：学校隔离 · 安全 · 可运维', 11.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 6.55, 5.55, 5.9, 0.3, '它们不是“附加项”，是需求的一部分。', 10.0, T.BODY)
    _takeaway(slide, '功能需求决定“能做什么”；非功能需求与错误情况决定“能不能放心用”。')


# ---------------------------------------------------------------- P22
def draw_example(slide, spec):
    boxes = [
        (0.55, 1.8, '用户故事', '作为学生，我希望上传真题后\n能看到审核状态，以便知道\n什么时候可以下载。'),
        (6.75, 1.8, '用例（主流程 + 异常）', '主：选文件 → 填信息 → 提交 →\n校验 → 写 files/exams → pending\n异：过大/类型错/未登录/学校停用'),
        (0.55, 3.95, '验收标准', 'Given 已登录且 PDF ≤20MB\nWhen 提交 Then pending\nGiven 管理员通过 Then 可下载\nGiven 类型错 Then 422'),
        (6.75, 3.95, '非功能 + 错误码', '文件 ≤20MB；PDF/JPG/PNG\n下载需鉴权；学校隔离\n401/403/404/422 各自明确'),
    ]
    for x, y, title, body in boxes:
        H.add_round_rect(slide, x, y, 5.9, 1.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 5.5, 0.28, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 5.5, 1.25, body, 9.5, T.BODY, spacing=1.25)
    _takeaway(slide, '一份能直接开发、直接测试的需求片段：故事 + 用例 + 验收 + 非功能 + 错误。')


SLIDES = [
    {'kind': 'section', 'number': '01', 'title': '需求：从客户要求到产品定义',
     'english': 'From Requests to a Product Spec',
     'cards': [('定义', '客户要求 → 产品定义'), ('描述', '用户故事 / 用例'), ('规格', '无歧义、可开发、可验收')],
     'notes': '这一幕从客户原话讲到可开发、可测试的产品规格。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '两个角色的一天',
     'subtitle': '先认识使用者：学生与管理员各自要完成什么',
     'draw': draw_roles, 'notes': '用角色的一天建立业务上下文，为后面的用户故事与用例提供 actor。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '功能地图与 P0 边界',
     'subtitle': '页面不是越多越好，先把主链路做闭环',
     'draw': draw_function_map, 'notes': '用户端 7 页、管理端 9 页；明确 P0 不做什么。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '需求四层漏斗：从客户要求到详细规格',
     'subtitle': '调研不是需求；需求要一层层变成可开发、可验收的规格',
     'draw': draw_funnel, 'notes': '讲清四层与六步：客户要求→用户需求→产品定义→详细规格。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '用户故事：谁要什么、为什么',
     'subtitle': '角色 + 目标 + 价值；再用验收标准把它变成可测试的',
     'draw': draw_user_story, 'notes': '用户故事是对话起点，验收标准才是可测试部分；用上传真题举例。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '用例与用例图：主流程 + 异常流',
     'subtitle': '参与者、前置条件、主流程、异常流、后置条件',
     'draw': draw_use_case, 'notes': '用例天然覆盖异常；用例图只看参与者与目标，不画顺序。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '产品需求模板：八个必填块',
     'subtitle': '背景、用户、范围、功能、非功能、异常、验收、风险',
     'draw': draw_template, 'notes': '模板是防遗漏检查表；没有验收标准等于没写。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '产品需求 vs 解决方案',
     'subtitle': '需求描述问题与目标；方案描述具体做法',
     'draw': draw_req_vs_solution, 'notes': '用三个校园例子区分需求与方案；方案可以换，需求不能丢。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '非功能需求、出错情况与三条硬约束',
     'subtitle': '性能、安全、可用性、兼容性、可维护性、合规；以及每一种错误怎么返回',
     'draw': draw_nfr, 'notes': '非功能与错误情况最容易被忽略；三条硬约束是它们的校园版。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '完整需求片段：上传真题',
     'subtitle': '故事 + 用例 + 验收 + 非功能 + 错误码，一页看懂“可开发”长什么样',
     'draw': draw_example, 'notes': '把前面的方法收束成一个可交付的需求片段。'},
]
