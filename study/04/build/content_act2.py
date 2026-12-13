import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from content_act0_2 import draw_architecture, draw_selection, draw_er, draw_api


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P24
def draw_two_levels(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.85, 4.3, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, '架构设计：系统怎么分、怎么连', 14.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 5.35, 3.3, [
        '关注：边界、分层、部署、数据归属、安全、质量属性',
        '产出：架构图、部署图、关键决策记录（ADR）',
        '回答：为什么是 Nginx + Express + MySQL？',
        '读者：技术负责人、全体开发、运维',
    ], size=10.8, gap=0.12)
    H.add_round_rect(slide, 6.75, 1.8, 5.75, 4.3, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.2, 0.3, '详细设计：每个模块怎么实现', 14.0, T.MID_BLUE, bold=True)
    H.add_bullets(slide, 7.0, 2.45, 5.25, 3.3, [
        '关注：模块职责、API 契约、表结构/索引/事务、时序、状态、错误码、测试',
        '产出：接口文档、DDL、时序图、状态机、测试用例',
        '回答：登录接口收什么、返回什么、失败怎么办？',
        '读者：开发、测试',
    ], size=10.8, gap=0.12)
    H.add_text(slide, 0.55, 6.05, 11.95, 0.3,
               '架构设计决定“方向”，详细设计决定“施工图”；两层都要有，不能互相替代。',
               10.8, T.DARK_BLUE, bold=True)
    _takeaway(slide, '先架构后详细：架构回答为什么，详细设计回答怎么做。')


# ---------------------------------------------------------------- P25
def draw_architecture_points(slide, spec):
    cards = [
        ('上下文与边界', '谁用、外部系统、不做什么\n学生/管理员/邮件/对象存储；P0 不做评论'),
        ('逻辑架构', '分层、模块、依赖方向\n浏览器 → Nginx → Express → MySQL'),
        ('部署架构', '进程、端口、网络、文件\n单机 443/3100/3306；uploads 不在 web/'),
        ('数据架构', '核心表、归属、隔离、备份\nschools/users/exams；school_id；每日备份'),
        ('安全架构', '认证、授权、CSRF、文件、审计\nSession/TOTP/CSRF/X-Accel'),
        ('决策与取舍', 'ADR、质量属性、风险\n原生 vs 框架；MySQL 会话 vs JWT'),
    ]
    for idx, (title, body) in enumerate(cards):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.0
        y = 1.8 + row * 2.1
        H.add_round_rect(slide, x, y, 3.8, 1.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 3.4, 0.3, title, 12.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 3.4, 1.2, body, 9.5, T.BODY, spacing=1.2)
    _takeaway(slide, '架构设计就是把这六件事说清楚，并留下“为什么”的记录。')


# ---------------------------------------------------------------- P27
def draw_adr(slide, spec):
    rows = [
        ('ADR-01 原生前端', '无框架、无打包，浏览器直接跑', '教学透明、零构建', '生态少、状态管理手写'),
        ('ADR-02 会话存 MySQL', '不用 JWT，服务端会话', '可撤销、支持 2FA/当前学校', '每次查库、需要存储'),
        ('ADR-03 X-Accel 下载', 'Express 鉴权后由 Nginx 发文件', '大文件不占 Node', '依赖 Nginx 配置'),
        ('ADR-04 单机部署', 'Nginx + Node + MySQL 同机', '课程成本低、够用', '无高可用、扩容需改造'),
    ]
    for idx, (title, decision, reason, cost) in enumerate(rows):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 6.0
        y = 1.8 + row * 2.1
        H.add_round_rect(slide, x, y, 5.8, 1.9, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 5.4, 0.28, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.5, 5.4, 0.3, f'决策：{decision}', 9.2, T.TEXT)
        H.add_text(slide, x + 0.18, y + 0.92, 2.6, 0.8, f'理由：{reason}', 9.0, T.BODY, spacing=1.15)
        H.add_text(slide, x + 2.95, y + 0.92, 2.6, 0.8, f'代价：{cost}', 9.0, T.DANGER, spacing=1.15)
    _takeaway(slide, 'ADR 记录“为什么选它、代价是什么”，避免后人重复争论。')


# ---------------------------------------------------------------- P32
def draw_detailed_points(slide, spec):
    cards = [
        ('01 模块与职责', 'routes/service/db 各做什么；依赖方向'),
        ('02 API 契约', '方法、路径、参数、请求体、响应、错误码'),
        ('03 数据库', '表、字段、类型、索引、事务边界'),
        ('04 流程与时序', '正常路径、异常路径、调用顺序'),
        ('05 状态与规则', 'pending/approved/rejected；校验规则'),
        ('06 错误处理', '401/403/404/422；用户提示与日志'),
        ('07 安全', '鉴权、CSRF、文件、限流、审计'),
        ('08 测试设计', '单元/集成用例；验收标准映射'),
    ]
    for idx, (title, body) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 6.0
        y = 1.8 + row * 1.08
        H.add_round_rect(slide, x, y, 5.75, 0.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.1, 2.3, 0.26, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 2.5, y + 0.12, 3.1, 0.5, body, 9.0, T.BODY, spacing=1.15)
    _takeaway(slide, '详细设计是开发的施工图：模块、接口、数据、流程、错误、测试都要能落地。')


# ---------------------------------------------------------------- P33
def draw_login_design(slide, spec):
    boxes = [
        (0.55, 1.8, '模块与职责', 'auth/routes.js：参数、会话、响应\n'
                                  'auth/service.js：查库、验密、锁定\n'
                                  'session store：写 user_sessions'),
        (6.75, 1.8, 'API 契约', 'POST /api/auth/login\n'
                                'body: { account, password, rememberMe }\n'
                                '200: { data: { user } }；401/403/409/423'),
        (0.55, 3.95, '数据与事务', 'SELECT users JOIN schools\n'
                                   'UPDATE failed_login_attempts\n'
                                   'INSERT/UPDATE user_sessions（哈希 sid）'),
        (6.75, 3.95, '错误与测试', 'USER_PENDING / USER_REJECTED / USER_DISABLED\n'
                                   'USER_LOCKED / AMBIGUOUS_ACCOUNT\n'
                                   '测试：注册→审核→登录→会话'),
    ]
    for x, y, title, body in boxes:
        H.add_round_rect(slide, x, y, 5.9, 1.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 5.5, 0.28, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 5.5, 1.25, body, 9.2, T.BODY, spacing=1.25)
    _takeaway(slide, '登录的详细设计：一条路由、一个 service、两次数据库往返、四类错误。')


# ---------------------------------------------------------------- P34
def draw_upload_design(slide, spec):
    boxes = [
        (0.55, 1.8, '模块与职责', 'exams/routes.js：上传、审核、下载\n'
                                  'files/service.js：魔数校验、落盘、下发\n'
                                  'audit/service.js：审核审计'),
        (6.75, 1.8, 'API 契约', 'POST /api/exams（multipart）\n'
                                'GET /api/exams/:id/download\n'
                                '201 / 204 / 403 / 404 / 422'),
        (0.55, 3.95, '数据与事务', 'files + exams 同一事务\n'
                                   'storage_key、mime_type、sha256\n'
                                   '状态：pending/approved/rejected'),
        (6.75, 3.95, '错误与测试', '413/422 文件过大或类型错；404 跨校\n'
                                   '非本人须 approved；X-Accel 下发\n'
                                   '测试：上传→审核→下载→跨校 404'),
    ]
    for x, y, title, body in boxes:
        H.add_round_rect(slide, x, y, 5.9, 1.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 5.5, 0.28, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 5.5, 1.25, body, 9.2, T.BODY, spacing=1.25)
    _takeaway(slide, '上传/下载的详细设计：文件先落盘、再写库；鉴权后由 Nginx 发文件。')


SLIDES = [
    {'kind': 'section', 'number': '02', 'title': '技术设计：架构与详细设计',
     'english': 'Architecture and Detailed Design',
     'cards': [('架构', '边界、视图、决策'), ('详细', '模块、接口、数据、错误'), ('示例', '登录与上传真题')],
     'notes': '技术设计分两层：架构设计决定方向，详细设计决定施工图。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '技术设计的两个层次',
     'subtitle': '架构设计回答“系统怎么分、怎么连、为什么”；详细设计回答“每个模块怎么实现”',
     'draw': draw_two_levels, 'notes': '先讲两层分工，避免把架构和详细设计混在一起。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '架构设计六件事',
     'subtitle': '边界、逻辑、部署、数据、安全、决策与取舍',
     'draw': draw_architecture_points, 'notes': '六件事每件都用校园网一句话举例。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '全景架构：校园网 2.0 的容器视图',
     'subtitle': '浏览器只认识 Nginx，后面每一层各司其职',
     'draw': draw_architecture, 'notes': '这是架构设计的部署/容器视图；强调 Node/MySQL 不暴露公网。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '架构决策记录：四个真实取舍',
     'subtitle': '技术选型不是“哪个先进”，而是“为什么选、代价是什么”',
     'draw': draw_adr, 'notes': 'ADR 记录理由与代价：原生前端、MySQL 会话、X-Accel、单机部署。'},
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
     'notes': '三类请求是架构视图里的交互视图；逐行讲清楚。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '选型与代码地图',
     'subtitle': '选型只回答一个问题：课程项目里，什么最省心且够用',
     'draw': draw_selection, 'notes': '解释“不用框架、不加打包器”的取舍；带学生认目录。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '数据地图',
     'subtitle': '先看表与关系，再看 SQL 就不会慌',
     'draw': draw_er, 'notes': '数据架构视图：school_id 是隔离的物理基础。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '接口约定',
     'subtitle': '前后端只通过两种形状说话：data 与 error',
     'draw': draw_api, 'notes': '统一响应与错误码，是详细设计里所有 API 的共同契约。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '详细设计八件事',
     'subtitle': '模块、接口、数据库、流程、状态、错误、安全、测试',
     'draw': draw_detailed_points, 'notes': '详细设计是施工图；八块缺一块，开发和测试就要猜。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '详细设计示例：登录',
     'subtitle': '一条路由、一个 service、两次数据库往返、四类错误',
     'draw': draw_login_design, 'notes': '用登录把模块、API、数据、错误与测试四块串起来。'},
    {'kind': 'custom', 'act_label': '第二幕 · 技术设计', 'title': '详细设计示例：上传真题',
     'subtitle': '文件先落盘、再写库；鉴权后由 Nginx 发文件',
     'draw': draw_upload_design, 'notes': '用上传/下载把事务、状态、错误与测试串起来。'},
]
