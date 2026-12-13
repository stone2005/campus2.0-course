import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from content_act6_8 import SLIDES as A68


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P67
def draw_test_types(slide, spec):
    panels = [
        ('功能测试', T.BLUE, [
            '单元：函数、密码、TOTP、分页',
            '接口 / 集成：supertest + 真实 MySQL',
            'UI / 端到端：16 个页面冒烟',
            '回归：修 bug 后重跑关键路径',
            '验收：对照用户故事与验收标准',
        ]),
        ('非功能测试', T.MID_BLUE, [
            '性能：首页 2 秒内、列表分页',
            '安全：越权、CSRF、上传、文件鉴权',
            '兼容性：Chrome/Edge、移动端',
            '可用性：99.5%、故障可恢复',
            '可靠性：备份与恢复演练',
        ]),
        ('流程 / 方法', T.DARK_BLUE, [
            '冒烟：上线前 16 页能打开',
            '探索式：边用边找，补脚本想不到的',
            'A/B：灰度对比，验证产品假设',
            '用户验收：客户按真实场景走一遍',
            '自动化：单元/集成进 CI，冒烟进发布',
        ]),
    ]
    for idx, (title, color, items) in enumerate(panels):
        x = 0.55 + idx * 4.05
        H.add_round_rect(slide, x, 1.8, 3.85, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_rect(slide, x, 1.8, 3.85, 0.06, fill=color)
        H.add_text(slide, x + 0.18, 1.98, 3.5, 0.3, title, 13.5, T.DARK_BLUE, bold=True)
        H.add_bullets(slide, x + 0.18, 2.55, 3.5, 3.3, items, size=10.0, gap=0.12)
    _takeaway(slide, '课程项目优先：单元 + 集成 + 冒烟 + 验收；性能与安全至少覆盖关键路径。')


# ---------------------------------------------------------------- P68
def draw_case_design(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 4.1, 3.0, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 3.6, 0.3, '用例模板', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 3.6, 2.2, [
        '用例 ID / 标题', '前置条件', '操作步骤', '测试数据', '预期结果', '实际结果', '通过 / 失败', '证据（截图/日志）',
    ], size=9.8, gap=0.05)
    rows = [
        ['设计方法', '校园网例子'],
        ['等价类', 'PDF/JPG/PNG 有效；EXE 无效'],
        ['边界值', '20MB、20MB+1、0 字节'],
        ['判定表', '登录状态 × 文件类型 × 大小'],
        ['场景法', '上传→审核→下载完整路径'],
        ['状态迁移', 'pending→approved / rejected'],
    ]
    H.add_table(slide, 4.95, 1.8, 7.6, 3.0, rows, [1.8, 5.8], font_size=9.2)
    sample = [
        ['用例', '输入', '预期', '实际', '结果', '证据'],
        ['TC-01', '学生 + PDF 5MB', '201 pending', '201 pending', '通过', '响应 + DB 行'],
        ['TC-02', '学生 + 21MB PDF', '422 文件过大', '422', '通过', '响应截图'],
        ['TC-03', '学生 + EXE', '422 类型错误', '422', '通过', '响应截图'],
        ['TC-04', '待审核用户登录', '403 USER_PENDING', '200', '失败', '请求 ID + 日志'],
    ]
    H.add_table(slide, 0.55, 4.95, 12.1, 1.25, sample,
                [1.0, 3.0, 2.5, 2.5, 1.2, 1.9], font_size=8.5)
    _takeaway(slide, '好用例可复现、数据明确、预期可判定；失败用例要能直接转成 Bug。')


# ---------------------------------------------------------------- P69
def draw_execution(slide, spec):
    H.add_text(slide, 0.6, 1.75, 5.8, 0.3, '执行六步', 13.0, T.DARK_BLUE, bold=True)
    steps = [
        ('1', '准备环境与数据', '测试库、账号、文件样本'),
        ('2', '按步骤执行', '不跳步、不改步骤'),
        ('3', '记录实际结果', '状态码、响应体、页面'),
        ('4', '对比预期', '通过 / 失败 / 阻塞'),
        ('5', '留证据', '截图、请求 ID、日志、DB 行'),
        ('6', '回归', '修复后重跑，防止回退'),
    ]
    y = 2.2
    for num, title, desc in steps:
        H.add_pill(slide, 0.65, y, 0.36, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, 1.1, y - 0.02, 2.1, 0.26, title, 10.5, T.TEXT, bold=True)
        H.add_text(slide, 3.2, y - 0.02, 3.2, 0.26, desc, 9.2, T.BODY)
        y += 0.62
    rows = [
        ['用例', '输入', '预期', '实际', '结果', '证据'],
        ['TC-01', 'PDF 5MB', '201 pending', '201 pending', '通过', '响应 + DB 行'],
        ['TC-02', '21MB PDF', '422', '422', '通过', '响应截图'],
        ['TC-03', 'EXE 文件', '422', '422', '通过', '响应截图'],
        ['TC-04', '待审核登录', '403', '200', '失败', '请求 ID + 日志'],
        ['TC-05', '跨校下载', '404', '404', '通过', '响应头'],
    ]
    H.add_table(slide, 6.15, 1.8, 6.4, 3.9, rows, [0.9, 1.4, 1.2, 1.2, 0.8, 1.7], font_size=8.6)
    H.add_text(slide, 6.15, 5.8, 6.4, 0.4,
               '失败用例要能复现；证据要能定位到请求或数据库行。',
               9.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '测试执行不是“点一遍”，而是“按用例、记实际、留证据、可回归”。')


# ---------------------------------------------------------------- P70
def draw_bug(slide, spec):
    fields = [
        ('Bug ID', '唯一编号，便于追踪'),
        ('标题', '一句话说清“谁在什么条件下出错”'),
        ('模块 / 版本 / 环境', '登录 / v1.0.0 / local 或生产'),
        ('严重级别', 'S1 崩溃 / S2 主流程错 / S3 一般 / S4 建议'),
        ('优先级', 'P0 立即 / P1 本迭代 / P2 下迭代 / P3 可延后'),
        ('复现步骤', '可照做的 1-2-3；含测试数据'),
        ('预期 / 实际', '必须可判定，不写“不正常”'),
        ('附件', '截图、请求 ID、日志、DB 快照'),
        ('状态 / 指派', 'new→triaged→fixed→verified→closed'),
        ('回归结果', '修复后重跑，记录通过/失败'),
    ]
    for idx, (name, desc) in enumerate(fields):
        col, row = idx // 5, idx % 5
        x = 0.55 + col * 6.0
        y = 1.8 + row * 0.85
        H.add_round_rect(slide, x, y, 5.75, 0.72, fill=T.PANEL, line=T.BORDER, radius=0.04)
        H.add_text(slide, x + 0.15, y + 0.08, 1.7, 0.26, name, 9.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 1.95, y + 0.08, 3.6, 0.5, desc, 8.8, T.BODY, spacing=1.1)
    H.add_text(slide, 0.55, 5.9, 11.95, 0.3,
               '例：标题“待审核用户登录返回 200”；预期 403 USER_PENDING；实际 200；附件 requestId + 日志。',
               9.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '好 Bug = 可复现 + 可定位 + 可验证；字段不是形式，是协作语言。')


# ---------------------------------------------------------------- P71
def draw_tdd(slide, spec):
    circles = [
        ('Red', '写一个失败测试', 0.6, 1.85, T.DANGER),
        ('Green', '最小实现通过', 3.0, 1.85, T.rgb('70AD47')),
        ('Refactor', '重构保持通过', 5.4, 1.85, T.BLUE),
    ]
    for label, desc, x, y, color in circles:
        H.add_rect(slide, x, y, 2.0, 0.9, fill=color, shape=MSO_SHAPE.OVAL)
        H.add_text(slide, x + 0.1, y + 0.12, 1.8, 0.3, label, 13.0, T.WHITE, bold=True,
                   align=PP_ALIGN.CENTER)
        H.add_text(slide, x + 0.1, y + 0.5, 1.8, 0.25, desc, 8.5, T.WHITE,
                   align=PP_ALIGN.CENTER)
    H.add_arrow(slide, 2.6, 2.3, 3.0, 2.3, color=T.MUTED, width=1.4)
    H.add_arrow(slide, 5.0, 2.3, 5.4, 2.3, color=T.MUTED, width=1.4)
    H.add_text(slide, 2.3, 3.0, 3.5, 0.25, '通过后回到 Red，继续下一个小需求', 8.5, T.MUTED)
    code = '''test('pending 用户不能登录', async () => {
  await registerUser(...);
  const res = await loginUser(...);
  assert.equal(res.status, 403);
  assert.equal(res.body.error.code, 'USER_PENDING');
});'''
    H.add_code_block(slide, 0.55, 3.35, 6.8, 1.9, code, (), (),
                     '先写失败测试（示例）')
    H.add_bullets(slide, 7.6, 1.8, 4.8, 4.1, [
        '1 写测试：先让它失败（Red）',
        '2 最小实现：加状态检查，让它通过（Green）',
        '3 重构：提取 errors.userPending，仍通过',
        '好处：快速反馈、设计压力、回归保护',
        '边界：不是“先写全部测试”，也要配探索式测试',
    ], size=9.5, gap=0.08)
    _takeaway(slide, 'TDD 是设计方法，不只是测试方法：先定义“怎样算对”，再写实现。')


# ---------------------------------------------------------------- P72
def draw_ai_testing(slide, spec):
    panels = [
        ('AI 能做', T.BLUE, [
            '从需求生成测试用例与边界数据',
            '生成单元/接口/UI 测试代码',
            '自愈选择器、视觉回归对比',
            '探索式/模糊测试，扩大覆盖面',
            'Bug 去重、失败摘要、初步定位',
        ]),
        ('人必须做', T.DARK_BLUE, [
            '定义“正确”的预期（oracle）',
            '判断风险、优先级与发布门槛',
            '测试数据隐私与合规',
            '业务正确性与用户体验判断',
            '最终签字与责任',
        ]),
        ('风险', T.DANGER, [
            '幻觉断言：看起来对，实际错',
            '覆盖率假象：用例多但没测关键路径',
            '脆弱/不稳定测试：频繁误报',
            '数据泄露：把生产数据喂给模型',
            '过度信任：没人再看预期结果',
        ]),
    ]
    for idx, (title, color, items) in enumerate(panels):
        x = 0.55 + idx * 4.05
        H.add_round_rect(slide, x, 1.8, 3.85, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_rect(slide, x, 1.8, 3.85, 0.06, fill=color)
        H.add_text(slide, x + 0.18, 1.98, 3.5, 0.3, title, 13.0, color, bold=True)
        H.add_bullets(slide, x + 0.18, 2.55, 3.5, 3.3, items, size=9.8, gap=0.1)
    H.add_text(slide, 0.55, 6.12, 11.95, 0.25,
               '例：AI 可生成“20MB/20MB+1/EXE/跨校”用例；但“待审核必须 403”要由需求定义，不能由模型猜。',
               9.3, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'AI 提升测试效率，不替代测试判断；终点仍是“可验证的预期 + 可复现的证据”。')


SLIDES = [
    {'kind': 'section', 'number': '08', 'title': '测试：从用例到 Bug 再到 AI',
     'english': 'Testing: Cases, Bugs, TDD and AI',
     'cards': [('类型', '功能、非功能、冒烟、验收'), ('执行', '用例设计、执行、Bug 录入'), ('演进', 'TDD 与 AI 辅助')],
     'notes': '这一幕从测试类型讲到用例执行、Bug 录入、TDD 与 AI。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '测试类型全景',
     'subtitle': '功能、非功能、流程/方法：课程项目先抓哪几类',
     'draw': draw_test_types, 'notes': '三类测试各讲 2-3 个例子；强调课程项目优先级。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '功能测试用例设计与执行',
     'subtitle': '等价类、边界值、判定表、场景法、状态迁移；模板与样例',
     'draw': draw_case_design, 'notes': '用上传真题讲等价类/边界值/状态；用例必须可判定。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '测试执行与证据',
     'subtitle': '准备、执行、记录实际、对比预期、留证据、回归',
     'draw': draw_execution, 'notes': '执行表要写实际与证据；失败用例必须能复现。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': 'Bug 录入：十个关键字段',
     'subtitle': '标题、模块/版本/环境、严重级别、优先级、复现步骤、预期/实际、附件、状态、回归',
     'draw': draw_bug, 'notes': '用“待审核登录返回 200”举例；好 Bug 可复现、可定位、可验证。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '测试驱动开发（TDD）',
     'subtitle': 'Red → Green → Refactor：先定义怎样算对，再写实现',
     'draw': draw_tdd, 'notes': '用待审核登录举例；TDD 是设计方法，不是“先写全部测试”。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': 'AI 介入后，测试变成什么样',
     'subtitle': 'AI 生成用例/代码/定位，人负责预期、风险与责任',
     'draw': draw_ai_testing, 'notes': '三栏：AI 能做、人必须做、风险；强调 oracle 与证据仍由人负责。'},
    A68[8],
    A68[9],
    A68[10],
]
