import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 28
def draw_stations(slide, spec):
    stations = [
        ('1', '表单 submit', '拦住默认刷新', 'browser'),
        ('2', 'api.js fetch', 'JSON + CSRF 头', 'browser'),
        ('3', 'Nginx 反代', '转发到 3100', 'nginx'),
        ('4', 'Express 中间件', 'CSRF / 会话 / 鉴权', 'express'),
        ('5', 'zod 校验', '不合格直接 422', 'express'),
        ('6', 'service 查库', '参数化 SQL', 'express'),
        ('7', 'argon2 验密', '失败计数与锁定', 'express'),
        ('8', 'session 写库', 'regenerate + Cookie', 'express'),
        ('9', 'JSON 响应', 'data: { user }', 'response'),
        ('10', '页面跳转', '首页或强制改密', 'browser'),
    ]
    colors = {
        'browser': (T.BLUE, T.WHITE),
        'nginx': (T.DARK_BLUE, T.WHITE),
        'express': (T.MID_BLUE, T.WHITE),
        'mysql': (T.ACCENT, T.TEXT),
        'response': (T.BLUE, T.WHITE),
    }
    top = stations[:5]
    bottom = list(reversed(stations[5:]))
    for row, items in enumerate([top, bottom]):
        y = 2.0 if row == 0 else 3.75
        for idx, (num, title, desc, layer) in enumerate(items):
            x = 0.55 + idx * 2.45
            fill, color = colors[layer]
            H.add_round_rect(slide, x, y, 2.2, 1.05, fill=fill, line=None, radius=0.08)
            H.add_text(slide, x + 0.12, y + 0.09, 0.4, 0.24, num, 12.0, T.ACCENT if layer != 'mysql' else T.WHITE, bold=True)
            H.add_text(slide, x + 0.5, y + 0.1, 1.6, 0.26, title, 11.5, color, bold=True)
            H.add_text(slide, x + 0.12, y + 0.55, 1.95, 0.35, desc, 9.2, color)
            if idx < 4:
                x2 = x + 2.2
                if row == 0:
                    H.add_arrow(slide, x2 + 0.02, y + 0.52, x2 + 0.23, y + 0.52, color=T.MUTED, width=1.2)
                else:
                    H.add_arrow(slide, x - 0.02, y + 0.52, x - 0.23, y + 0.52, color=T.MUTED, width=1.2)
    H.add_arrow(slide, 11.45, 3.05, 11.45, 3.75, color=T.MUTED, width=1.2)
    legend = [
        ('浏览器', T.BLUE), ('Nginx', T.DARK_BLUE), ('Express', T.MID_BLUE),
        ('响应', T.BLUE),
    ]
    x = 0.55
    for label, color in legend:
        H.add_pill(slide, x, 5.0, 1.3, 0.3, label, fill=color, size=9.5)
        x += 1.42
    H.add_text(slide, 0.55, 5.5, 11.9, 0.55,
               '1–5 在浏览器与入口层；6–8 在 Express/MySQL；9–10 回到页面。'
               '任何一站失败，后面的站都不会执行。',
               11.0, T.BODY, spacing=1.25)
    _takeaway(slide, '一次登录不是一次函数调用，而是一条有顺序、可拦截的请求流水线。')


# ---------------------------------------------------------------- slide 29
def draw_sites_1_3(slide, spec):
    login_code = '''form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const account = form.account.value.trim();
  const password = form.password.value;

  setLoading(submit, true, '登录中…');
  const data = await api.post('/api/auth/login',
    { account, password, rememberMe });

  // 成功跳转；失败 showNotice
});'''
    nginx_code = '''location /api/ {
  proxy_pass http://127.0.0.1:3100;
  proxy_http_version 1.1;
  proxy_set_header Host $host;
  proxy_set_header X-Real-IP $remote_addr;
  proxy_set_header X-Forwarded-For
    $proxy_add_x_forwarded_for;
  proxy_set_header X-Forwarded-Proto $scheme;
}'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '1–2：表单与统一请求', 14.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.0, 2.35, login_code, (2, 7), (),
                     'web/assets/js/pages/login.js:24-35（简化示意）')
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, '3：Nginx 只做转发', 14.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 6.9, 2.2, 5.5, 2.35, nginx_code, (2, 6, 7), (),
                     'deploy/nginx/campus2.local.conf:24-31')
    H.add_bullets(slide, 0.62, 4.9, 11.8, 1.2, [
        'submit 先 preventDefault，否则整页刷新，fetch 根本不会执行。',
        'Nginx 只负责转发；Host / X-Real-IP / X-Forwarded-* 让 Express 知道真实来源。',
        '同源部署时不需要 CORS：页面与 /api 都是同一个域名与端口。',
    ], size=10.8)
    _takeaway(slide, '前两站解决“怎么发”，第三站解决“发给谁”；业务逻辑还没开始。')


# ---------------------------------------------------------------- slide 30
def draw_sites_4_5(slide, spec):
    mount_code = '''app.use('/api', csrfProtection);

app.use('/api/auth', userSession, authRoutes);
app.use('/api/admin/auth', adminSession, adminAuthRoutes);

app.use('/api/home', userSession, requireUser,
  requirePasswordChanged, homeRouter);
app.use('/api', apiNotFound);
app.use(errorHandler);'''
    schema_code = '''const loginSchema = z.object({
  account: z.string().trim()
    .min(1, '请输入学号或邮箱'),
  password: z.string().min(1, '请输入密码'),
  rememberMe: z.boolean().optional().default(false)
});'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '4：中间件链先过一遍', 14.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.0, 2.55, mount_code, (1, 3, 4, 6), (),
                     'server/src/app.js:56-79（简化示意）')
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, '5：zod 校验请求体', 14.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 6.9, 2.2, 5.5, 2.55, schema_code, (1, 2, 4), (),
                     'server/src/modules/auth/routes.js:31-35（简化示意）')
    H.add_text(slide, 6.92, 4.92, 5.45, 0.5,
               '失败返回 422 + details.fields，前端按字段标红。',
               10.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.62, 5.45, 11.8, 0.8, [
        '顺序：CSRF → 会话 → 鉴权 → 路由 → zod；任何一步失败都不会进入业务。',
        'zod 只校验形状与范围；业务规则（邮箱域、学号唯一）仍在 service 里。',
    ], size=10.6)
    _takeaway(slide, '中间件负责“能不能进”，zod 负责“格式对不对”，业务负责“规则允不允许”。')


# ---------------------------------------------------------------- slide 34
def draw_sequence(slide, spec):
    lanes = [('浏览器', 1.7, T.BLUE), ('Nginx', 4.6, T.DARK_BLUE),
             ('Express', 7.5, T.MID_BLUE), ('MySQL', 10.4, T.rgb('B8860B'))]
    for name, cx, color in lanes:
        H.add_round_rect(slide, cx - 1.05, 1.7, 2.1, 0.42, fill=color, line=None, radius=0.2)
        H.add_text(slide, cx - 1.0, 1.77, 2.0, 0.28, name, 10.5, T.WHITE, bold=True,
                   align=PP_ALIGN.CENTER)
        H.add_arrow(slide, cx, 2.12, cx, 5.55, color=T.BORDER, width=1.0,
                    dash=MSO_LINE_DASH_STYLE.DASH, arrowhead=False)
    def msg(y, x1, x2, text, dashed=False, color=T.MID_BLUE):
        H.add_arrow(slide, x1, y, x2, y, color=color, width=1.4,
                    dash=MSO_LINE_DASH_STYLE.DASH if dashed else None)
        mid = (x1 + x2) / 2
        H.add_text(slide, mid - 1.4, y - 0.25, 2.8, 0.22, text, 8.8, T.TEXT,
                   align=PP_ALIGN.CENTER)
    msg(2.55, 1.7, 4.6, 'POST /api/auth/login（JSON + Cookie）')
    msg(2.95, 4.6, 7.5, 'proxy_pass + 转发头')
    msg(3.35, 7.5, 10.4, 'SELECT users WHERE email/学号')
    msg(3.72, 10.4, 7.5, 'user row', dashed=True, color=T.MUTED)
    msg(4.08, 7.5, 10.4, 'INSERT/UPDATE user_sessions')
    msg(4.44, 7.5, 1.7, '200 { data: { user } } + Set-Cookie', dashed=True, color=T.BLUE)
    H.add_pill(slide, 0.75, 4.85, 2.0, 0.32, '10 页面跳转', fill=T.BLUE, size=9.5)
    H.add_text(slide, 3.0, 4.86, 9.4, 0.3,
               '浏览器收到 200 后跳转首页；之后的每个请求自动带 Cookie。',
               10.5, T.BODY)
    _takeaway(slide, '一次登录 = 1 次浏览器往返 + 2 次数据库往返；会话从此刻开始。')


# ---------------------------------------------------------------- slide 35
def draw_upload(slide, spec):
    boxes_top = [
        ('1', '浏览器 FormData', 'file + 表单字段'),
        ('2', 'Nginx', 'client_max_body_size 21m'),
        ('3', 'multer', '内存暂存，限 21MB'),
        ('4', 'file-type', '读文件头，验 PDF/JPG/PNG'),
    ]
    boxes_bottom = [
        ('8', '事务提交', 'COMMIT'),
        ('7', 'exams 表', 'title/subject/file_id'),
        ('6', 'files 表', 'storage_key/mime/sha256'),
        ('5', '写 uploads/', 'UUID.ext 落盘'),
    ]
    for row, boxes in enumerate([boxes_top, boxes_bottom]):
        y = 1.9 if row == 0 else 3.9
        for idx, (num, title, desc) in enumerate(boxes):
            x = 0.55 + idx * 2.95
            fill = T.PANEL if num not in ('8',) else T.WARN
            H.add_round_rect(slide, x, y, 2.55, 1.05, fill=fill, line=T.BORDER, radius=0.06)
            H.add_pill(slide, x + 0.12, y + 0.1, 0.38, 0.25, num, fill=T.BLUE, size=9.0)
            H.add_text(slide, x + 0.58, y + 0.11, 1.85, 0.25, title, 11.0, T.DARK_BLUE, bold=True)
            H.add_text(slide, x + 0.12, y + 0.58, 2.3, 0.35, desc, 8.8, T.BODY)
            if idx < 3 and row == 0:
                H.add_arrow(slide, x + 2.56, y + 0.52, x + 2.93, y + 0.52, color=T.MUTED, width=1.2)
            if idx < 3 and row == 1:
                H.add_arrow(slide, x - 0.02, y + 0.52, x - 0.39, y + 0.52, color=T.MUTED, width=1.2)
    H.add_arrow(slide, 11.75, 2.95, 11.75, 3.9, color=T.MUTED, width=1.2)
    H.add_text(slide, 0.55, 5.2, 11.9, 0.8,
               '关键点：文件先落盘、再写库；files 与 exams 在同一个事务里；任何一步失败，回滚并删除已写文件。',
               11.2, T.DARK_BLUE, bold=True, spacing=1.25)
    H.add_text(slide, 0.55, 5.9, 11.9, 0.3,
               '代码：server/src/modules/exams/routes.js:83-115 · server/src/modules/files/service.js:30-78',
               9.5, T.MUTED)
    _takeaway(slide, '上传链路的每一步都在防一件事：假文件、超大文件、写了一半的脏数据。')


# ---------------------------------------------------------------- slide 36
def draw_review_download(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.8, 4.4, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, '审核：状态只能单向走', 14.5, T.DARK_BLUE, bold=True)
    H.add_pill(slide, 0.8, 2.4, 1.0, 0.3, 'pending', fill=T.ACCENT, color=T.TEXT, size=9.5)
    H.add_arrow(slide, 1.85, 2.55, 2.55, 2.55, color=T.MUTED)
    H.add_pill(slide, 2.6, 2.4, 1.1, 0.3, 'approved', fill=T.rgb('70AD47'), size=9.5)
    H.add_arrow(slide, 1.35, 2.75, 2.55, 3.35, color=T.DANGER)
    H.add_pill(slide, 2.6, 3.2, 1.1, 0.3, 'rejected', fill=T.DANGER, size=9.5)
    approve_code = '''SELECT * FROM exams
WHERE id = ? AND school_id = ?
FOR UPDATE;
UPDATE exams SET status = 'approved', ...;
INSERT INTO audit_logs ...;'''
    H.add_code_block(slide, 0.8, 3.75, 5.3, 1.95, approve_code, (1, 2, 3, 4), (),
                     'server/src/modules/exams/routes.js:178-205（简化示意）')
    H.add_round_rect(slide, 6.7, 1.8, 5.8, 4.4, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 6.95, 1.95, 5.3, 0.3, '下载：先鉴权，再让 Nginx 发文件', 14.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.95, 2.4, 5.25, 2.2, [
        '① 校验登录态与学校：exam.school_id = req.user.school_id',
        '② 非本人上传的真题必须是 approved',
        '③ 查 files 表，确认 storage_key 在 uploads/ 下',
        '④ 设置 X-Accel-Redirect，返回 200',
        '⑤ Nginx 内部读取文件，Node 不搬运大文件',
    ], size=10.2)
    download_code = '''res.setHeader('X-Accel-Redirect',
  `/__files/${file.storage_key}`);'''
    H.add_code_block(slide, 6.95, 4.75, 5.3, 0.95, download_code, (1,), (),
                     'server/src/modules/files/service.js:86-110（简化示意）')
    _takeaway(slide, '审核用事务保证“状态 + 审计”一起成功；下载用鉴权 + X-Accel 兼顾安全与性能。')


# ---------------------------------------------------------------- 上传配置协同
def draw_upload_config(slide, spec):
    layers = [
        ('1', '浏览器', 'accept=".pdf,.jpg,.png"；≤20MB 预检；FormData + XHR 进度'),
        ('2', 'Nginx', 'client_max_body_size 21m；/api/ 反代到 127.0.0.1:3100'),
        ('3', 'multer', 'memoryStorage；limits.fileSize 21MB；upload.single("file")'),
        ('4', '应用', 'purpose=exam 上限 20MB；file-type 读魔数；UUID 落盘 + sha256'),
        ('5', '数据库', 'files + exams 同一个事务；exam.status = pending'),
    ]
    y = 1.75
    for num, title, desc in layers:
        H.add_round_rect(slide, 0.55, y, 6.0, 0.72, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.68, y + 0.1, 0.38, 0.24, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, 1.18, y + 0.06, 5.2, 0.24, title, 10.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.18, y + 0.34, 5.2, 0.32, desc, 8.4, T.BODY, spacing=1.1)
        y += 0.82
    H.add_text(slide, 0.55, 5.95, 6.0, 0.4,
               '21m 是传输上限（含 multipart 开销）；20MB 才是业务上限。',
               9.0, T.DARK_BLUE, bold=True)

    code = '''# Nginx
client_max_body_size 21m;

// multer
storage: multer.memoryStorage(),
limits: { fileSize: 21 * 1024 * 1024 }

// saveUploadedFile
const LIMITS = { exam: 20 * 1024 * 1024 };
const detected = await fileTypeFromBuffer(buffer);'''
    H.add_code_block(slide, 6.75, 1.8, 6.05, 2.9, code, (2, 5, 6, 9, 10))

    H.add_round_rect(slide, 6.75, 4.9, 6.05, 1.45, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 6.95, 5.02, 5.65, 0.25, '失败与边界', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.97, 5.32, 5.6, 0.95, [
        '无文件 / 超 20MB / 魔数不符 → 413 或 422',
        '文件先落盘，再写 files/exams；失败回滚并删除文件',
        '文件名用 UUID.ext，原始名只存数据库',
    ], size=8.6, gap=0.03)
    _takeaway(slide, '四道闸门必须对齐；前端限制只是体验，真正的安全边界在服务端。')


# ---------------------------------------------------------------- 下载配置协同
def draw_download_config(slide, spec):
    steps = [
        ('1', '入口：GET /api/exams/:id/download', 'Cookie 会话 → requireUser 校验登录态、用户状态、学校状态'),
        ('2', '查库：exams JOIN files', 'WHERE e.id=? AND e.school_id=?；跨校直接 404'),
        ('3', '权限：本人或已通过', '非本人上传必须 status=approved；否则 404，不暴露存在'),
        ('4', '交付：sendStoredFile', '设置 Content-Type / 文件名；download_count + 1'),
    ]
    y = 1.75
    for num, title, desc in steps:
        H.add_round_rect(slide, 0.55, y, 6.0, 0.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.68, y + 0.1, 0.38, 0.24, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, 1.18, y + 0.05, 5.2, 0.24, title, 9.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.18, y + 0.33, 5.2, 0.38, desc, 8.4, T.BODY, spacing=1.1)
        y += 0.9

    H.add_text(slide, 0.55, 5.5, 6.0, 0.25, '本地 vs 生产', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 5.8, 5.95, 0.6, [
        'USE_X_ACCEL=false：Node res.sendFile（本地调试）',
        'USE_X_ACCEL=true：X-Accel-Redirect（生产）',
        '文件在 shared/uploads，不在 web 根目录',
    ], size=8.6, gap=0.02)

    code = '''# 生产：USE_X_ACCEL=true
res.setHeader('X-Accel-Redirect',
  `/__files/${file.storage_key}`);

# Nginx：只允许内部重定向
location /__files/ {
  internal;
  alias /srv/campus2.0/shared/uploads/;
}'''
    H.add_code_block(slide, 6.75, 1.8, 6.05, 2.05, code, (1, 2, 6, 7))

    H.add_round_rect(slide, 6.75, 4.15, 6.05, 2.15, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 6.95, 4.28, 5.65, 0.25, '为什么这样分工', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.97, 4.6, 5.6, 1.6, [
        'Express 只做鉴权与“指路”，不读大文件',
        'Nginx 负责传输，支持大文件与 Range',
        'internal 让外部无法直接访问 uploads/',
        '即使猜到 storage_key，也必须先通过鉴权',
    ], size=8.8, gap=0.04)
    _takeaway(slide, 'Express 做门卫，Nginx 做发货员；文件永远不在 web 根目录。')


SLIDES = [
    {'kind': 'section', 'number': '05', 'title': '一次请求的完整旅程',
     'english': 'From Click to Database and Back',
     'cards': [('登录', '十个站点的完整链路'), ('上传/下载', '文件与事务'), ('对照', '每一站对应哪段代码')],
     'notes': '这一幕是全课高潮：把前面的零件按一条真实请求串起来。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '登录请求的十个站点',
     'subtitle': '从点击“登录”到跳转首页，中间经过十站',
     'draw': draw_stations, 'notes': '先给全景十站，不展开代码；后面逐段拆 1–10。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '站点 1–3：表单、fetch、Nginx',
     'subtitle': '页面先把请求发出去，入口再把它转给 Express',
     'draw': draw_sites_1_3, 'notes': '讲 preventDefault、JSON body、CSRF 头与 Nginx 转发头。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '站点 4–5：中间件与 zod',
     'subtitle': '先判断“能不能进”，再判断“格式对不对”',
     'draw': draw_sites_4_5, 'notes': '中间件顺序与 zod 422；强调业务规则不在这里。'},
    {'kind': 'code', 'act_label': '第五幕 · 请求链路', 'number': '5a', 'title': '站点 6：loginUser 查库',
     'subtitle': '邮箱与学号两条查询，全部参数化',
     'code': '''export async function loginUser(account, password) {
  const value = String(account || '').trim();
  const rows = value.includes('@')
    ? await query(
      `SELECT u.*, s.name AS school_name,
              s.status AS school_status
       FROM users u JOIN schools s ON s.id = u.school_id
       WHERE u.email = ?`,
      [value.toLowerCase()]
    )
    : await query(
      `SELECT u.*, s.name AS school_name,
              s.status AS school_status
       FROM users u JOIN schools s ON s.id = u.school_id
       WHERE u.student_id = ?`,
      [value]
    );

  if (!rows.length) throw errors.invalidCredentials();
  if (rows.length > 1) throw new AppError(409, 'AMBIGUOUS_ACCOUNT', ...);
  const user = rows[0];
  // 继续：验密 → 状态检查 → 更新登录时间
}''',
     'highlights': (3, 9, 17, 18),
     'annotations': ((3, '邮箱登录'), (9, '学号登录'), (17, '参数化，不拼 SQL'), (18, '歧义账号')),
     'path_label': 'server/src/modules/auth/service.js:86-106（简化示意）',
     'takeaway': '查库只做一件事：把“账号 → 用户行”找出来；找不到与密码错返回同一个错误。',
     'notes': '重点讲参数化查询与“邮箱/学号”两条路径；不要展开 SQL 优化。'},
    {'kind': 'code', 'act_label': '第五幕 · 请求链路', 'number': '5b', 'title': '站点 7：密码校验与失败锁定',
     'subtitle': '密码错不是直接返回，而是先记账，再决定要不要锁',
     'code': '''const passwordOk = await verifyPassword(
  user.password_hash, String(password || ''));
if (!passwordOk) {
  const nextAttempts =
    Number(user.failed_login_attempts || 0) + 1;
  if (nextAttempts >= 5) {
    await query(
      `UPDATE users SET failed_login_attempts = ?,
         locked_until = DATE_ADD(UTC_TIMESTAMP(3),
                                 INTERVAL 15 MINUTE)
       WHERE id = ?`, [nextAttempts, user.id]);
  } else {
    await query(
      'UPDATE users SET failed_login_attempts = ? WHERE id = ?',
      [nextAttempts, user.id]);
  }
  throw errors.invalidCredentials();
}
if (user.status === 'pending') throw errors.userPending();
if (user.status === 'rejected') throw errors.userRejected(user.reject_reason);
if (user.status === 'disabled') throw errors.userDisabled();''',
     'highlights': (1, 6, 10, 17, 18, 19),
     'annotations': ((1, 'argon2 校验'), (6, '5 次失败'), (17, '状态检查'), (19, '统一错误')),
     'path_label': 'server/src/modules/auth/service.js:107-134（简化示意）',
     'takeaway': '失败计数与账号状态都在服务端判断；前端拿到的只是错误码。',
     'notes': '解释为什么不告诉用户“账号不存在”：避免枚举；锁定 15 分钟是折中。'},
    {'kind': 'code', 'act_label': '第五幕 · 请求链路', 'number': '5c', 'title': '站点 8：建立会话',
     'subtitle': '验证通过只是前提，真正“登录”是写会话与 Set-Cookie',
     'code': '''router.post('/login', loginLimiter,
  validateBody(loginSchema),
  asyncHandler(async (req, res) => {
    const user = await loginUser(
      req.body.account, req.body.password);
    req.session.regenerate((error) => {
      if (error) return res.status(500).json(...);
      req.session.userId = user.id;
      req.session.cookie.maxAge = req.body.rememberMe
        ? config.session.userMaxAgeMs : null;
      req.session.save((saveError) => {
        if (saveError) return res.status(500).json(...);
        res.json({ data: { user } });
      });
    });
  }));''',
     'highlights': (4, 6, 8, 10, 13),
     'annotations': ((4, '先查用户'), (6, 'regenerate 防固定'), (8, '写会话'), (13, '响应')),
     'path_label': 'server/src/modules/auth/routes.js:51-62（简化示意）',
     'takeaway': '登录成功 = 建立新会话 + 写入 MySQL + Set-Cookie；三者缺一不可。',
     'notes': 'session.regenerate 是防会话固定攻击的关键；记住我只影响 Cookie 过期时间。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '站点 9–10：响应与跳转',
     'subtitle': '数据库的答案如何变成页面上的下一步',
     'draw': draw_sequence, 'notes': '用时序图把十站收束成一次往返；强调后续请求自动带 Cookie。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '链路二（上）：真题上传',
     'subtitle': '一条文件从浏览器到数据库的流水线',
     'draw': draw_upload, 'notes': '讲 multer 内存、file-type 魔数、写盘、files/exams 同事务。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '链路二（下）：审核与下载',
     'subtitle': '状态流转用事务；文件下发用 X-Accel',
     'draw': draw_review_download, 'notes': '左边审核：FOR UPDATE + 审计；右边下载：鉴权后让 Nginx 发文件。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '真题上传：四层配置怎么配合',
     'subtitle': '浏览器预检 → Nginx 21m → multer 21MB → 业务 20MB + 魔数；先落盘再写库',
     'draw': draw_upload_config,
     'notes': '讲四道闸门的分工：前端体验、Nginx 请求体、multer 接收、业务类型与落盘；强调 21m 与 20MB 的区别。'},
    {'kind': 'custom', 'act_label': '第五幕 · 请求链路', 'title': '真题下载：鉴权与传输怎么分工',
     'subtitle': 'Express 校验身份与状态，Nginx 用 internal 发文件；Node 不读大文件',
     'draw': draw_download_config,
     'notes': '讲鉴权顺序与 404 选择；再讲 USE_X_ACCEL、X-Accel-Redirect 与 internal/alias 的配合。'},
]
