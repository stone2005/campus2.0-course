import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE


# ---------------------------------------------------------------- slide 2
def draw_roadmap(slide, spec):
    acts = [
        ('01', '需求', '18 min', '四层漏斗、用户故事、用例、规格'),
        ('02', '技术设计', '20 min', '架构设计、详细设计、ADR、示例'),
        ('03', '前端', '28 min', '交互、Cookie、CSRF、SPA、Vue'),
        ('04', '后端', '34 min', 'Nginx、应用服务器、会话、DAO、微服务'),
        ('05', '请求链路', '22 min', '登录十站点、上传下载'),
        ('06', '数据库', '19 min', '写入、查询、连接池、事务、选型'),
        ('07', '网站安全', '13 min', '登录、验证码、会话、越权'),
        ('08', '测试', '15 min', '类型、用例、执行、Bug、TDD、AI'),
        ('09', '发布部署', '5 min', '打包、Nginx、systemd、备份'),
    ]
    H.add_round_rect(slide, 0.55, 1.5, 11.95, 0.55, fill=T.INFO, line=None, radius=0.2)
    H.add_text(slide, 0.8, 1.59, 6.6, 0.28,
               '开场：软件世界  P03–P12 · 10 页 · 16 分钟', 10.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 7.4, 1.6, 4.85, 0.26,
               '先建立软件全景，再进入九章', 9.0, T.BODY, align=PP_ALIGN.RIGHT)
    for idx, (num, title, minutes, desc) in enumerate(acts):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.1
        y = 2.25 + row * 1.25
        highlight = num == '01'
        fill = T.BLUE if highlight else T.PANEL
        title_color = T.WHITE if highlight else T.DARK_BLUE
        body_color = T.HEADER_SUB if highlight else T.BODY
        H.add_round_rect(slide, x, y, 3.9, 1.02, fill=fill, line=T.BORDER, radius=0.08)
        if num == '05':
            H.add_rect(slide, x, y, 0.06, 1.02, fill=T.ACCENT)
        H.add_text(slide, x + 0.16, y + 0.12, 0.5, 0.24, num, 13.0,
                   T.ACCENT if highlight else T.MID_BLUE, bold=True)
        H.add_text(slide, x + 0.66, y + 0.1, 2.4, 0.26, title, 11.8, title_color, bold=True)
        H.add_text(slide, x + 0.16, y + 0.56, 3.0, 0.34, desc, 8.6, body_color, spacing=1.05)
        H.add_text(slide, x + 3.05, y + 0.12, 0.7, 0.22, minutes, 9.0,
                   T.ACCENT if highlight else T.MUTED, align=PP_ALIGN.RIGHT)
    H.add_round_rect(slide, 0.55, 6.43, 11.95, 0.32, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.48, 11.45, 0.24,
               '最后 10 分钟：现场演示 + 观察清单  ·  两条真实链路：用户登录 / 真题上传下载',
               9.5, T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 4
def draw_roles(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.6, 4.45, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.85, 1.98, 4.8, 0.3, '学生的一天', 16.0, T.DARK_BLUE, bold=True)
    student = [
        '选学校，填学号与校园邮箱注册',
        '等管理员审核（pending 不能登录）',
        '登录，进入首页',
        '看应用、真题、社区帖子',
        '上传真题、发社区帖',
        '个人中心改密、看我的内容',
    ]
    y = 2.45
    for idx, text in enumerate(student, 1):
        H.add_pill(slide, 0.85, y, 0.36, 0.26, str(idx), fill=T.BLUE, size=9.5)
        H.add_text(slide, 1.35, y + 0.01, 4.55, 0.28, text, 12.2, T.TEXT)
        y += 0.58
    H.add_round_rect(slide, 6.9, 1.8, 5.6, 4.45, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 7.2, 1.98, 4.8, 0.3, '管理员的一天', 16.0, T.DARK_BLUE, bold=True)
    admin = [
        '首次登录：默认密码 → 强制改密 + 绑定 TOTP',
        '日常登录：账号 + 密码 + 动态码',
        '审核注册、真题、帖子',
        '管理应用/学校/用户，查看审计日志',
    ]
    y = 2.45
    for idx, text in enumerate(admin, 1):
        H.add_pill(slide, 7.2, y, 0.36, 0.26, str(idx), fill=T.DARK_BLUE, size=9.5)
        H.add_text(slide, 7.7, y + 0.01, 4.5, 0.5, text, 12.2, T.TEXT)
        y += 0.8
    H.add_arrow(slide, 6.35, 4.0, 6.75, 4.0, color=T.DANGER, width=2.0)
    H.add_text(slide, 5.85, 4.12, 1.4, 0.25, '审核', 10.5, T.DANGER, bold=True,
               align=PP_ALIGN.CENTER)
    H.add_round_rect(slide, 0.55, 6.42, 11.95, 0.36, fill=T.WARN, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.47, 11.5, 0.26,
               '学生能不能进系统，由管理员的审核决定——这就是管理端存在的核心理由。',
               11.0, T.TEXT, bold=True, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 5
def _pills(slide, x, y, w, items, cols=2, fill=T.INFO, color=T.DARK_BLUE):
    col_w = (w - 0.12 * (cols - 1)) / cols
    for idx, text in enumerate(items):
        col, row = idx % cols, idx // cols
        px = x + col * (col_w + 0.12)
        py = y + row * 0.5
        H.add_round_rect(slide, px, py, col_w, 0.38, fill=fill, line=T.BORDER, radius=0.3)
        H.add_text(slide, px + 0.08, py + 0.07, col_w - 0.16, 0.25, text, 10.5,
                   color, bold=True, align=PP_ALIGN.CENTER)


def draw_function_map(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.75, 3.55, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.8, 1.96, 4.8, 0.3, '用户端  ·  7 个核心页面', 14.5, T.DARK_BLUE, bold=True)
    _pills(slide, 0.8, 2.42, 5.25, [
        '首页', '应用中心', '真题库', '真题上传', '校园社区', '个人中心', '登录 / 注册 / 改密'
    ], cols=2)
    H.add_round_rect(slide, 6.7, 1.8, 5.8, 3.55, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 6.95, 1.96, 5.0, 0.3, '管理端  ·  9 个页面', 14.5, T.DARK_BLUE, bold=True)
    _pills(slide, 6.95, 2.42, 5.3, [
        '登录', '工作台', '注册审核', '用户管理', '应用管理', '真题审核', '帖子管理', '学校管理', '安全设置'
    ], cols=3)
    H.add_round_rect(slide, 0.55, 5.55, 11.95, 0.85, fill=T.WARN, line=None, radius=0.06)
    H.add_text(slide, 0.8, 5.65, 2.0, 0.28, 'P0 明确不做', 12.5, T.DANGER, bold=True)
    H.add_text(slide, 2.55, 5.67, 9.7, 0.6,
               '评论 / 点赞 / 收藏、详情页、AI 问答、邮件找回、多管理员角色。\n先把主链路做稳，P1 再加。',
               11.5, T.TEXT, spacing=1.25)


# ---------------------------------------------------------------- slide 6
def draw_constraints(slide, spec):
    cards = [
        ('学校隔离', '每条 SQL 都带 school_id；学校从服务端会话取，前端传值一律不可信；跨校按 id 访问返回 404。'),
        ('安全', 'argon2 密码、会话存 MySQL、CSRF 双提交、限流、文件魔数校验、管理员操作审计。'),
        ('可运维', '单机部署、环境变量、健康检查、每日备份、可回滚的发布包。'),
    ]
    for idx, (title, body) in enumerate(cards):
        x = 0.55 + idx * 4.05
        H.add_round_rect(slide, x, 1.9, 3.8, 3.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.22, 2.08, 0.95, 0.3, f'0{idx + 1}', fill=T.BLUE, size=10.5)
        H.add_text(slide, x + 0.22, 2.55, 3.35, 0.34, title, 17.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.22, 3.0, 3.35, 2.2, body, 12.0, T.BODY, spacing=1.3)
    H.add_round_rect(slide, 0.55, 6.0, 11.95, 0.55, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.1, 11.45, 0.3,
               '需求决定约束，约束决定架构：先有“谁能看什么”，才有后面的表结构与中间件。',
               11.5, T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 8
def _box(slide, x, y, w, h, title, body, fill=T.PANEL, accent=T.BLUE):
    H.add_round_rect(slide, x, y, w, h, fill=fill, line=T.BORDER, radius=0.06)
    H.add_rect(slide, x, y, 0.06, h, fill=accent)
    H.add_text(slide, x + 0.16, y + 0.12, w - 0.28, 0.28, title, 13.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, x + 0.16, y + 0.45, w - 0.28, h - 0.5, body, 10.5, T.BODY, spacing=1.15)


def draw_architecture(slide, spec):
    _box(slide, 0.5, 2.0, 1.95, 2.6, '浏览器', '页面\nCookie\nfetch')
    _box(slide, 3.05, 1.85, 2.3, 1.25, 'Nginx :443', '静态托管\n/api 反代\n/__files internal')
    _box(slide, 3.05, 4.15, 2.3, 1.0, 'web/', 'index.html\nassets/js')
    _box(slide, 6.05, 1.85, 2.45, 1.25, 'Express :3100', '中间件\n路由 / 业务\n会话')
    _box(slide, 6.05, 4.35, 2.1, 1.0, 'MySQL 8.0', '业务表\n会话表')
    _box(slide, 9.0, 4.35, 2.7, 1.0, 'uploads/', '文件落盘\nWeb 根之外', fill=T.WARN, accent=T.DANGER)
    H.add_arrow(slide, 2.45, 3.1, 3.05, 2.5, color=T.MID_BLUE, width=2.0)
    H.add_text(slide, 2.25, 2.65, 1.0, 0.24, 'HTTPS', 9.5, T.MUTED)
    H.add_arrow(slide, 4.2, 3.1, 4.2, 4.15, color=T.MID_BLUE)
    H.add_text(slide, 4.28, 3.35, 0.9, 0.24, '静态', 9.5, T.MUTED)
    H.add_arrow(slide, 5.35, 2.45, 6.05, 2.45, color=T.BLUE, width=2.2)
    H.add_text(slide, 5.42, 2.02, 0.8, 0.24, '/api', 9.5, T.BLUE, bold=True)
    H.add_arrow(slide, 7.1, 3.1, 7.1, 4.35, color=T.MID_BLUE)
    H.add_text(slide, 7.18, 3.45, 1.1, 0.24, 'mysql2', 9.5, T.MUTED)
    H.add_arrow(slide, 8.5, 2.5, 9.5, 4.35, color=T.DANGER, dash=MSO_LINE_DASH_STYLE.DASH)
    H.add_text(slide, 8.62, 3.25, 1.2, 0.24, '写文件', 9.5, T.DANGER)
    H.add_text(slide, 9.0, 5.45, 3.6, 0.24, 'Nginx 经 /__files 内部读取', 9.5, T.DANGER)
    H.add_text(slide, 9.0, 2.0, 3.5, 1.2,
               '上传文件不放在 web/ 下，\n只能由 Express 鉴权后，\n通过 Nginx 内部路径下发。',
               11.0, T.BODY, spacing=1.3)
    H.add_text(slide, 0.5, 5.35, 8.0, 0.7,
               '浏览器只访问 Nginx；Node 与 MySQL 都监听本机，不直接暴露公网。',
               12.5, T.DARK_BLUE, bold=True)


# ---------------------------------------------------------------- slide 10
def draw_selection(slide, spec):
    rows = [
        ['层', '选型', '一句话理由'],
        ['前端', '原生 HTML/CSS/JS', '无框架、无打包，浏览器直接跑'],
        ['入口', 'Nginx', '静态 + /api 反代 + 内部文件'],
        ['应用', 'Node 24 + Express 5', '同一门语言，生态成熟'],
        ['数据', 'MySQL 8.0', '关系清晰，隔离靠 SQL 约束'],
    ]
    H.add_table(slide, 0.55, 1.85, 7.3, 3.55, rows, [0.9, 2.5, 3.9], font_size=10.2)
    H.add_round_rect(slide, 8.15, 1.8, 4.4, 4.0, fill=T.CODE_BG, line=T.BORDER, radius=0.04)
    H.add_text(slide, 8.35, 1.95, 4.0, 0.28, '代码地图', 13.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 8.35, 2.35, 4.0, 3.3,
               'web/\n'
               '  index.html\n'
               '  assets/js/\n'
               '    api.js  auth.js\n'
               '    pages/\n'
               '  admin/\n'
               'server/\n'
               '  src/app.js\n'
               '  src/server.js\n'
               '  src/modules/\n'
               '  src/middleware/\n'
               '  migrations/\n'
               'deploy/\n'
               'docs/',
               10.5, T.TEXT, font=T.MONO, spacing=1.22)
    H.add_round_rect(slide, 0.55, 6.0, 11.95, 0.45, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.08, 11.45, 0.28,
               '没有构建步骤：改完文件刷新浏览器就能看到；后端只负责 JSON 与鉴权。',
               11.0, T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 11
def _table_box(slide, x, y, name, cols, accent=T.BLUE, w=2.35, h=1.35):
    H.add_round_rect(slide, x, y, w, h, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_rect(slide, x, y, w, 0.32, fill=accent)
    H.add_text(slide, x + 0.1, y + 0.05, w - 0.2, 0.24, name, 10.5, T.WHITE, bold=True)
    H.add_text(slide, x + 0.1, y + 0.4, w - 0.2, h - 0.45,
               '\n'.join(cols), 8.8, T.BODY, font=T.MONO, spacing=1.15)


def draw_er(slide, spec):
    _table_box(slide, 0.55, 2.1, 'schools', ['id', 'name', 'code', 'status'], w=1.9, h=2.0)
    _table_box(slide, 2.95, 2.1, 'users', ['id', 'school_id', 'student_id', 'status'],
               accent=T.DARK_BLUE, w=2.1, h=2.0)
    _table_box(slide, 5.55, 2.1, 'exams', ['id', 'school_id', 'uploader_id', 'file_id', 'status'],
               accent=T.DARK_BLUE, w=2.1, h=2.0)
    _table_box(slide, 8.15, 2.1, 'files', ['id', 'school_id', 'storage_key', 'mime_type'],
               w=2.0, h=2.0)
    H.add_arrow(slide, 2.45, 3.1, 2.95, 3.1, color=T.MUTED, width=1.2)
    H.add_text(slide, 2.5, 2.8, 0.5, 0.22, '1:N', 9.0, T.MUTED)
    H.add_arrow(slide, 5.05, 3.1, 5.55, 3.1, color=T.MUTED, width=1.2)
    H.add_text(slide, 5.1, 2.8, 0.5, 0.22, '1:N', 9.0, T.MUTED)
    H.add_arrow(slide, 7.65, 3.1, 8.15, 3.1, color=T.MUTED, width=1.2)
    H.add_text(slide, 7.7, 2.8, 0.5, 0.22, 'N:1', 9.0, T.MUTED)
    H.add_text(slide, 10.45, 2.05, 2.45, 0.3, '其他业务表', 12.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 10.45, 2.42, 2.45, 1.4,
               'apps\nposts\nuser_sessions\n\n也都带 school_id，\n同样按学校隔离。',
               10.5, T.BODY, spacing=1.25)
    _table_box(slide, 2.95, 4.85, 'apps', ['id', 'school_id', 'name'], w=2.1, h=1.1)
    _table_box(slide, 5.55, 4.85, 'posts', ['id', 'school_id', 'author_id'], w=2.1, h=1.1)
    _table_box(slide, 8.15, 4.85, 'user_sessions', ['id', 'user_id', 'expires_at'], w=2.0, h=1.1)
    H.add_text(slide, 0.55, 5.0, 2.1, 0.7, '学校是根节点：\n所有内容挂在它下面。',
               11.5, T.DARK_BLUE, bold=True, spacing=1.3)
    H.add_round_rect(slide, 0.55, 6.35, 11.95, 0.4, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.42, 11.45, 0.26,
               'school_id 是隔离的物理基础；管理端另有 admin_users / admin_sessions / audit_logs。',
               10.5, T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 12
def draw_api(slide, spec):
    rows = [
        ['约定', '形式'],
        ['成功响应', '{ data, meta }'],
        ['失败响应', '{ error: { code, message } }'],
        ['分页参数', '?page=1&pageSize=10'],
        ['越权 / 跨校', '统一 404，不暴露资源是否存在'],
    ]
    H.add_table(slide, 0.55, 1.9, 6.6, 3.8, rows, [1.7, 4.9], font_size=10.5)
    code = '''// 成功
{
  "data": {
    "user": { "id": 1, "nickname": "乐乐" }
  }
}

// 失败
{
  "error": {
    "code": "USER_PENDING",
    "message": "注册已提交，请等待管理员审核"
  }
}'''
    H.add_code_block(slide, 7.45, 1.9, 4.9, 3.8, code, (), (),
                     '接口响应约定（简化示意）')
    H.add_round_rect(slide, 0.55, 6.0, 11.95, 0.45, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.08, 11.45, 0.28,
               '前端只认 data 与 error：成功拿数据，失败看 code 转成人话。',
               11.0, T.DARK_BLUE, bold=True, align=PP_ALIGN.CENTER)


SLIDES = [
    {'kind': 'cover', 'notes': '开场 30 秒：今天跟着一次登录请求走完全程，最后再把它拆开看代码。'},
    {'kind': 'custom', 'act_label': '开场', 'title': '全课目录：九章路线图',
     'subtitle': '章节 01–09，共 200 分钟；蓝色为第一章，橙色条为全课高潮',
     'draw': draw_roadmap, 'notes': '全课目录放在最前；开场单独标出，章节从 01 开始；后面每章章节页都会高亮当前章。'},
    {'kind': 'section', 'number': '01', 'title': '需求：这个网站到底要解决什么',
     'english': 'What Are We Building?',
     'cards': [('角色', '学生与管理员'), ('边界', 'P0 做什么、不做什么'), ('约束', '隔离、安全、可运维')],
     'notes': '这一幕只建立业务地图，不进入代码。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '两个角色的一天',
     'subtitle': '所有功能都围绕这两个人的动作展开',
     'draw': draw_roles, 'notes': '讲学生与管理员各做什么，重点指出“审核”是两者的交汇点。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '功能地图与 P0 边界',
     'subtitle': '页面不是越多越好，先保证主链路闭环',
     'draw': draw_function_map, 'notes': '用户端 7 页、管理端 9 页；明确 P0 不做的清单，避免学生误解。'},
    {'kind': 'custom', 'act_label': '第一幕 · 需求', 'title': '三条硬约束',
     'subtitle': '它们不是“附加要求”，而是后面所有设计的起点',
     'draw': draw_constraints, 'notes': '学校隔离、安全、可运维三条约束，后面每一幕都会回扣。'},
    {'kind': 'section', 'number': '02', 'title': '技术设计：为什么长成这样',
     'english': 'Why Does It Look Like This?',
     'cards': [('分层', '浏览器 / 入口 / 应用 / 数据'), ('请求', '静态、API、内部文件'), ('数据', '8 张核心表与接口约定')],
     'notes': '这一幕给全景地图，学生先知道每层负责什么。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '全景架构',
     'subtitle': '浏览器只认识 Nginx，后面每一层各司其职',
     'draw': draw_architecture, 'notes': '用“校门—教学楼前台—档案室”比喻讲三层；强调 Node/MySQL 不暴露公网。'},
    {'kind': 'table', 'act_label': '第二幕 · 技术设计', 'title': '三类请求',
     'subtitle': '同一个浏览器，三种完全不同的处理路径',
     'rows': [
         ['类型', '真实例子', '谁处理', '返回什么'],
         ['页面请求', 'GET /index.html', 'Nginx 直接读 web/', 'HTML / CSS / JS'],
         ['接口请求', 'POST /api/auth/login', 'Nginx 反代到 127.0.0.1:3100', 'JSON'],
         ['文件下载', 'GET /api/exams/1/download', 'Express 鉴权 → X-Accel-Redirect', 'Nginx 内部发文件'],
     ],
     'col_widths': [1.9, 3.4, 3.7, 3.1], 'table_h': 3.2,
     'takeaway': '页面走静态、数据走 /api、文件走内部路径——三条路各自有边界。',
     'notes': '逐行讲三类请求；强调文件下载不是 Node 直接把大文件读进内存。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '选型与代码地图',
     'subtitle': '选型只回答一个问题：课程项目里，什么最省心且够用',
     'draw': draw_selection, 'notes': '解释“不用框架、不加打包器”的取舍；带学生认目录，后面代码页不会迷路。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '数据地图',
     'subtitle': '先看表与关系，再看 SQL 就不会慌',
     'draw': draw_er, 'notes': '讲 school_id 是隔离的物理基础；一对多方向要指清楚。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '接口约定',
     'subtitle': '前后端只通过两种形状说话：data 与 error',
     'draw': draw_api, 'notes': '成功/失败/分页/404 四条约定；告诉学生后面看到的所有接口都遵守它。'},
]
