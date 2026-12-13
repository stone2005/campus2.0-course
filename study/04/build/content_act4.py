import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from content_act3_4 import SLIDES as A34


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P48
def draw_nginx(slide, spec):
    roles = [
        ('静态服务器', '直接返回 web/ 下的 HTML/CSS/JS'),
        ('反向代理', '/api → 127.0.0.1:3100'),
        ('内部文件', '/__files internal → uploads/'),
        ('TLS 终止', 'HTTPS 在 Nginx 解密，回源 HTTP'),
    ]
    for idx, (title, body) in enumerate(roles):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 3.0
        y = 1.8 + row * 1.3
        H.add_round_rect(slide, x, y, 2.85, 1.1, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.12, 2.55, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.15, y + 0.5, 2.55, 0.5, body, 9.0, T.BODY, spacing=1.1)
    H.add_text(slide, 6.85, 1.75, 5.6, 0.3, '请求只从 Nginx 进', 13.0, T.DARK_BLUE, bold=True)
    H.add_round_rect(slide, 6.95, 2.25, 1.3, 0.6, fill=T.BLUE, line=None, radius=0.05)
    H.add_text(slide, 7.0, 2.4, 1.2, 0.25, '浏览器', 9.5, T.WHITE, bold=True, align=PP_ALIGN.CENTER)
    H.add_round_rect(slide, 8.7, 2.25, 1.3, 0.6, fill=T.DARK_BLUE, line=None, radius=0.05)
    H.add_text(slide, 8.75, 2.4, 1.2, 0.25, 'Nginx', 9.5, T.WHITE, bold=True, align=PP_ALIGN.CENTER)
    H.add_arrow(slide, 8.25, 2.55, 8.7, 2.55, color=T.MUTED, width=1.3)
    H.add_round_rect(slide, 10.45, 1.95, 1.7, 0.5, fill=T.MID_BLUE, line=None, radius=0.05)
    H.add_text(slide, 10.5, 2.07, 1.6, 0.24, '静态 web/', 8.8, T.WHITE)
    H.add_round_rect(slide, 10.45, 2.55, 1.7, 0.5, fill=T.MID_BLUE, line=None, radius=0.05)
    H.add_text(slide, 10.5, 2.67, 1.6, 0.24, 'Express :3100', 8.8, T.WHITE)
    H.add_round_rect(slide, 10.45, 3.15, 1.7, 0.5, fill=T.MID_BLUE, line=None, radius=0.05)
    H.add_text(slide, 10.5, 3.27, 1.6, 0.24, 'uploads/ 内部', 8.8, T.WHITE)
    for y in (2.2, 2.8, 3.4):
        H.add_arrow(slide, 10.0, 2.55, 10.45, y, color=T.MUTED, width=1.0)
    code = '''location /api/ {
  proxy_pass http://127.0.0.1:3100;
}
location /__files/ {
  internal;
  alias /srv/campus2.0/shared/uploads/;
}'''
    H.add_code_block(slide, 6.95, 4.0, 5.3, 1.6, code, (1, 4), (),
                     'deploy/nginx/campus2.conf（简化示意）')
    H.add_text(slide, 0.55, 4.9, 6.0, 1.2,
               '为什么不让 Node 直接暴露？\n'
               'Nginx 扛并发、做静态、做 TLS、做限流与负载均衡；\n'
               'Node 专注业务，MySQL 只监听本机。',
               10.2, T.BODY, spacing=1.25)
    _takeaway(slide, 'Nginx 是唯一入口：静态、反代、内部文件、TLS 终止都在这里。')


# ---------------------------------------------------------------- 首次请求
def draw_first_request(slide, spec):
    steps = [
        ('01', '浏览器：发出 GET /',
         '域名 localhost、端口 8088、路径 /；浏览器只把这三个信息交给 Nginx'),
        ('02', 'Nginx：location / → index',
         'root 指向 web/；try_files $uri $uri/ 命中目录，index 指令返回 web/index.html'),
        ('03', '浏览器：解析 HTML，继续取资源',
         '请求 /assets/ 下的 CSS 与 JS 模块；仍是 Nginx 直接返回静态文件'),
        ('04', 'home.js → mountUserNav() → /api/auth/me',
         'location /api/ 反代到 127.0.0.1:3100；Express 查 campus_sid，无会话返回 401'),
        ('05', 'auth.js：401 → replace(login.html)',
         '浏览器重新请求 /login.html；location / 找到文件，Nginx 返回 web/login.html'),
    ]
    y = 1.78
    for num, title, desc in steps:
        H.add_round_rect(slide, 0.55, y, 7.3, 0.82, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.7, y + 0.1, 0.46, 0.24, num, fill=T.BLUE, size=8.8)
        H.add_text(slide, 1.3, y + 0.06, 6.35, 0.26, title, 10.3, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.3, y + 0.35, 6.35, 0.42, desc, 8.8, T.BODY, spacing=1.12)
        if num != '05':
            H.add_arrow(slide, 0.93, y + 0.82, 0.93, y + 0.94, color=T.MUTED, width=1.0)
        y += 0.94

    cfg = '''server {
  listen 8088;
  root .../campus2.0/app/web;
  index index.html;

  location / {
    try_files $uri $uri/ =404;
  }
  location /api/ {
    proxy_pass http://127.0.0.1:3100;
  }
}'''
    H.add_code_block(slide, 8.05, 1.85, 4.75, 2.75, cfg, (6, 9), (),
                     'deploy/nginx/campus2.local.conf（节选）')

    js = '''// web/assets/js/auth.js（简化）
try {
  user = await getMe();
} catch (error) {
  if (error.status === 401) {
    window.location.replace('/login.html');
  }
}'''
    H.add_code_block(slide, 8.05, 4.8, 4.75, 1.45, js, (5, 6), (),
                     'web/assets/js/auth.js:17-27（简化示意）')
    _takeaway(slide, 'Nginx 用 index 指令把 / 映射成 index.html；401 由 Express 返回，跳到 login.html 是 auth.js 完成的。')


# ---------------------------------------------------------------- Nginx 配置（静态与反代）
def draw_nginx_static_proxy(slide, spec):
    cfg = '''server {
  listen 443 ssl http2;
  root /srv/campus2.0/current/web;
  index index.html;

  location /assets/ {
    expires 1h;
  }

  location /api/ {
    proxy_pass http://127.0.0.1:3100;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_read_timeout 60s;
  }

  location / {
    try_files $uri $uri/ =404;
  }
}'''
    H.add_code_block(slide, 0.55, 1.8, 7.15, 4.55, cfg,
                     (2, 3, 4, 6, 10, 12, 13, 14, 15, 19))
    H.add_round_rect(slide, 7.9, 1.8, 4.9, 4.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 8.1, 1.95, 4.5, 0.28, '每条配置在做什么', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.12, 2.4, 4.5, 3.75, [
        'listen 443 ssl：TLS 在 Nginx 终止；80 端口 301 到 HTTPS',
        'root + index：静态根目录是 web/；请求 / 落到 index.html',
        'location /assets/：CSS/JS 由 Nginx 直接返回；生产缓存 1h',
        'location /api/：唯一反代入口 → 127.0.0.1:3100',
        'proxy_set_header：把原始 Host、客户端 IP、协议传给 Express',
        'proxy_read_timeout：等待上游响应的上限 60s',
        'location /：try_files 找不到就 404，不列目录',
    ], size=9.2, gap=0.09)
    _takeaway(slide, '静态请求不出 Nginx；/api 请求才进 Node；代理头让 Express 看到真实的主机、IP 与协议。')


# ---------------------------------------------------------------- Nginx 配置（上传与下载）
def draw_nginx_upload_download(slide, spec):
    H.add_round_rect(slide, 0.55, 1.75, 6.15, 4.6, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.9, 5.75, 0.28, '上传：Nginx 放行，Express 校验并落盘',
               11.8, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.35, 5.75, 2.0, [
        '浏览器 POST /api/exams（multipart）→ Nginx',
        'client_max_body_size 21m 放行请求体，转发给 Express',
        'multer 内存接收（上限 21MB）；saveUploadedFile 再限 20MB + 魔数校验',
        '写 uploads/（不在 web 根目录）→ files/exams 同事务入表',
    ], size=9.2, gap=0.06)
    upload_cfg = '''client_max_body_size 21m;

location /api/ {
  proxy_pass http://127.0.0.1:3100;
}'''
    H.add_code_block(slide, 0.75, 4.35, 5.75, 1.25, upload_cfg, (1,))
    H.add_text(slide, 0.75, 5.78, 5.75, 0.4,
               'Nginx 不保存文件；大小、类型、落盘都由 Express 决定。',
               9.0, T.DARK_BLUE, bold=True)

    H.add_round_rect(slide, 6.9, 1.75, 5.9, 4.6, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.1, 1.9, 5.5, 0.28, '下载：Express 鉴权，Nginx 内部发文件',
               11.8, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.12, 2.35, 5.5, 2.0, [
        'GET /api/exams/:id/download → requireUser + 本校校验',
        '查 files；sendStoredFile 设置类型与文件名',
        '生产 USE_X_ACCEL=true → 返回 X-Accel-Redirect: /__files/<key>',
        'Nginx internal 命中 alias 发文件；外部无法直接访问',
    ], size=9.2, gap=0.06)
    download_cfg = '''location /__files/ {
  internal;
  alias /srv/campus2.0/shared/uploads/;
}'''
    H.add_code_block(slide, 7.1, 4.35, 5.5, 1.25, download_cfg, (2, 3))
    H.add_text(slide, 7.1, 5.78, 5.5, 0.4,
               '为什么：大文件不占 Node 内存与事件循环；Express 鉴权，Nginx 传输。',
               9.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '上传是“放行+校验+落盘”，下载是“鉴权+内部交付”；文件始终在 web 根目录之外。')


# ---------------------------------------------------------------- P49
def draw_tomcat(slide, spec):
    rows = [
        ['维度', 'Express（Node.js）', 'Tomcat（Java）'],
        ['本质', 'Node 运行时 + Web 框架', 'Servlet 容器 + JVM'],
        ['并发模型', '事件循环，单线程处理回调', '线程池，一请求一线程（可异步）'],
        ['部署', 'Node 进程 + systemd', 'WAR 包部署到 Tomcat / Spring Boot 内嵌'],
        ['生态', 'npm，JS/TS 全栈同语言', 'Java 生态，Spring、成熟中间件'],
        ['内存/启动', '轻量、启动快', 'JVM 内存开销大、启动较慢'],
        ['适用', 'I/O 密集、前后端同语言', '大型企业系统、强类型与成熟治理'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.2, rows, [1.4, 5.3, 5.4], font_size=9.0)
    H.add_text(slide, 0.55, 6.05, 11.95, 0.3,
               '两者都是应用服务器；区别在运行时、并发模型、部署方式与生态，不是语言优劣。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'Tomcat 不是“更重的 Express”：它是 Java Servlet 容器，线程模型与部署方式都不同。')


# ---------------------------------------------------------------- P50
def draw_nextjs(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.85, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, 'Next.js 提供什么', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 5.3, 3.2, [
        '文件路由：pages/ 或 app/ 即路由',
        '渲染模式：SSR / SSG / ISR',
        'API Routes / Route Handlers：同仓后端接口',
        'Server Components：服务端渲染与数据获取',
        '构建与优化：打包、图片、字体、缓存',
    ], size=10.0, gap=0.1)
    H.add_round_rect(slide, 6.75, 1.8, 5.75, 4.2, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.2, 0.3, '与 Express 的区别', 13.0, T.MID_BLUE, bold=True)
    H.add_bullets(slide, 7.0, 2.45, 5.2, 3.2, [
        'Express：只提供 HTTP 路由/中间件',
        'Next.js：前端 + 渲染 + 路由 + 构建 + API 约定',
        'Next.js 可部署到 Node，也可部署到平台',
        '不是纯 API 框架；不适合替代所有后端',
        '适合内容站、SSR、全栈 React 应用',
    ], size=10.0, gap=0.1)
    H.add_text(slide, 0.55, 6.05, 11.95, 0.3,
               'Next.js 是工程化框架：把前端、渲染、路由、构建与接口约定成一套。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'Next.js 不只是“后端框架”；它解决的是全栈 React 的工程化与渲染模式。')


# ---------------------------------------------------------------- npm 启动
def draw_npm(slide, spec):
    steps = [
        ('01', 'npm install',
         '读 package.json 与 package-lock.json，把依赖装进 node_modules；锁文件保证每台机器版本一致'),
        ('02', 'npm start',
         '在 package.json 里找到 scripts.start，实际执行 node src/server.js'),
        ('03', 'node src/server.js',
         '真正的服务进程：先检查数据库，再 app.listen 监听 127.0.0.1:3100'),
    ]
    y = 1.8
    for num, cmd, desc in steps:
        H.add_round_rect(slide, 0.55, y, 5.55, 0.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.7, y + 0.12, 0.5, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, 1.32, y + 0.08, 4.6, 0.26, cmd, 11.5, T.DARK_BLUE,
                   bold=True, font=T.MONO)
        H.add_text(slide, 1.32, y + 0.38, 4.6, 0.5, desc, 9.0, T.BODY, spacing=1.12)
        y += 1.07
    H.add_text(slide, 0.55, 5.02, 5.6, 0.28, '为什么用 npm start，而不是直接敲 node',
               12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 5.38, 5.5, 0.95, [
        '单一入口：团队、CI 与部署文档只记一个命令',
        '脚本集中：dev/watch、迁移、种子、测试都在 package.json',
        '跨平台：npm 抹平 shell 差异，启动方式随仓库走',
    ], size=9.2, gap=0.04)

    pkg = '''{
  "type": "module",
  "scripts": {
    "dev": "node --watch src/server.js",
    "start": "node src/server.js",
    "migrate": "node scripts/migrate.js",
    "seed:admin": "node scripts/seed-admin.js"
  }
}'''
    H.add_code_block(slide, 6.45, 2.0, 6.3, 2.05, pkg, (1, 5), (),
                     'server/package.json（节选）')

    terminal = '''$ npm --prefix server start
# 等价于：cd server && npm start
> campus2-server@1.0.0 start
> node src/server.js
campus2 server listening on http://127.0.0.1:3100'''
    H.add_code_block(slide, 6.45, 4.35, 6.3, 1.35, terminal, (4,), (),
                     '终端输出（节选）')

    H.add_text(slide, 6.45, 5.85, 6.3, 0.5,
               '生产环境 systemd 的 ExecStart 直接写 /usr/bin/node src/server.js：'
               'systemd 要直接持有真实进程，避免 npm 中间层影响信号与退出码。',
               9.0, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, 'npm start 把“Node 从哪个文件启动”固定成项目约定；生产由 systemd 直接托管 node 进程。')


# ---------------------------------------------------------------- 会话创建
def draw_session_create(slide, spec):
    steps = [
        ('01', 'POST /api/auth/login',
         '查用户、验密码、检查 pending/rejected/disabled/locked；失败直接返回错误'),
        ('02', 'req.session.regenerate()',
         '登录成功先换一个新 sid，防止会话固定攻击'),
        ('03', 'req.session.userId = user.id',
         '会话里只放用户 id；rememberMe 决定 Cookie 是否持久'),
        ('04', 'req.session.save()',
         'express-session 调用 Store.set，把会话写入 MySQL'),
        ('05', 'Set-Cookie: campus_sid=…',
         'HttpOnly + SameSite=Lax；浏览器保存，JS 读不到'),
    ]
    y = 1.75
    for num, title, desc in steps:
        H.add_round_rect(slide, 0.55, y, 6.1, 0.68, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.68, y + 0.09, 0.42, 0.22, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, 1.22, y + 0.05, 5.2, 0.24, title, 9.8, T.DARK_BLUE,
                   bold=True, font=T.MONO)
        H.add_text(slide, 1.22, y + 0.3, 5.2, 0.34, desc, 8.3, T.BODY, spacing=1.1)
        y += 0.76
    H.add_text(slide, 0.55, 5.68, 6.1, 0.6,
               '会话内容只有 userId 与 Cookie 元数据；密码、状态、学校名不写进会话。',
               9.2, T.DARK_BLUE, bold=True, spacing=1.2)

    login_code = '''req.session.regenerate((error) => {
  if (error) return res.status(500).json(...);
  req.session.userId = user.id;
  req.session.cookie.maxAge =
    req.body.rememberMe ? config.session.userMaxAgeMs : null;
  req.session.save((saveError) => {
    if (saveError) return res.status(500).json(...);
    res.json({ data: { user } });
  });
});'''
    H.add_code_block(slide, 6.95, 1.75, 5.85, 2.6, login_code, (3, 4, 6))

    H.add_text(slide, 6.95, 4.52, 5.85, 0.25, 'user_sessions：会话数据在 MySQL',
               11.0, T.DARK_BLUE, bold=True)
    schema = '''CREATE TABLE user_sessions (
  id CHAR(64) PRIMARY KEY,   -- sha256(sid)
  user_id BIGINT UNSIGNED NOT NULL,
  data JSON NOT NULL,        -- 会话内容
  expires_at DATETIME(3) NOT NULL,
  last_seen_at DATETIME(3) NOT NULL,
  KEY idx_us_user (user_id),
  KEY idx_us_expires (expires_at)
);'''
    H.add_code_block(slide, 6.95, 4.8, 5.85, 1.55, schema, (2, 4))
    _takeaway(slide, '登录只做三件事：换新 sid、把 userId 写进会话、由 Store 写入 MySQL；Cookie 只带随机 sid。')


# ---------------------------------------------------------------- 会话校验
def draw_session_validate(slide, spec):
    steps = [
        ('01', '浏览器自动带 Cookie', 'campus_sid=<随机串>；HttpOnly 让 JS 读不到'),
        ('02', 'express-session → Store.get()', '对 sid 做 SHA-256，按哈希值查 user_sessions'),
        ('03', '命中且未过期才恢复会话', 'SQL 带 expires_at > UTC_TIMESTAMP(3)；否则视为未登录'),
        ('04', 'requireUser 再查一次用户', '查 users JOIN schools，复查状态与学校；通过挂 req.user'),
    ]
    y = 1.72
    for num, title, desc in steps:
        H.add_round_rect(slide, 0.55, y, 6.05, 0.78, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.68, y + 0.1, 0.42, 0.22, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, 1.22, y + 0.06, 5.2, 0.25, title, 9.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.22, y + 0.34, 5.2, 0.36, desc, 8.4, T.BODY, spacing=1.1)
        y += 0.86

    H.add_text(slide, 0.55, 5.28, 6.05, 0.25, '前端如何配合', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 5.58, 6.0, 0.8, [
        '不存 token；HttpOnly Cookie 自动带，JS 不参与',
        '每页 mountUserNav() → GET /api/auth/me 恢复登录态',
        '401 跳登录；PASSWORD_CHANGE_REQUIRED 跳改密',
        '用户信息只做内存缓存，刷新后重新 /me',
    ], size=8.6, gap=0.03)

    code = '''-- MysqlSessionStore.get()
SELECT data, expires_at FROM user_sessions
WHERE id = ? AND expires_at > UTC_TIMESTAMP(3);

// requireUser()
if (!req.session?.userId) return next(errors.unauthenticated());
const row = await queryOne(
  `SELECT u.*, s.name AS school_name, s.status AS school_status
   FROM users u JOIN schools s ON s.id = u.school_id
   WHERE u.id = ?`, [req.session.userId]);
if (!row) return next(errors.unauthenticated());
req.user = row;'''
    H.add_code_block(slide, 6.95, 1.75, 5.85, 2.6, code, (2, 3, 6, 7))

    H.add_round_rect(slide, 6.95, 4.5, 5.85, 1.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.15, 4.62, 5.45, 0.25, '过期与失效', 11.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.17, 4.95, 5.45, 1.35, [
        '会话级 Cookie：关浏览器即失效；记住我：7 天',
        'rolling:true：每次请求 touch 续期 last_seen_at',
        '退出：删会话 + 清 Cookie；改密：删除其他会话',
        '禁用用户 / 停用学校：删除相关会话，立即失效',
    ], size=8.8, gap=0.03)
    _takeaway(slide, 'Cookie 只证明“有会话”；requireUser 再证明“用户现在仍可用”——所以每次请求查两次库。')


# ---------------------------------------------------------------- P55
def draw_token(slide, spec):
    rows = [
        ['维度', 'Cookie + MySQL 会话', 'Token + Redis'],
        ['状态', '服务端有状态，sid 查库', 'Access Token 无状态 + Redis 撤销/TTL'],
        ['校验', '每次请求查 session 表', 'JWT 本地验签 / opaque token 查 Redis'],
        ['撤销', '删会话行即可', 'Redis 黑名单/版本号/短 TTL + 刷新轮换'],
        ['扩展', '多实例共享 MySQL', '多实例共享 Redis，天然适合横向扩展'],
        ['2FA/当前学校', '直接存会话', '放进 token claims 或 Redis 会话'],
        ['前端', 'HttpOnly Cookie 自动带', 'HttpOnly Cookie 或 Authorization 头'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 3.85, rows, [1.5, 4.9, 5.7], font_size=8.8)
    H.add_text(slide, 0.55, 5.8, 11.95, 0.55,
               '常见组合：短效 JWT access token（5-15 分钟）+ Redis 中的 refresh token/撤销列表；'
               '刷新时轮换，登出时删 Redis。',
               10.2, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, 'Token+Redis = 无状态校验 + 有状态撤销；不是简单把会话搬到 Redis。')


# ---------------------------------------------------------------- 首页数据查询
def draw_home_query(slide, spec):
    H.add_text(slide, 0.55, 1.72, 7.2, 0.25, '① apps：应用（单表查询）',
               11.5, T.DARK_BLUE, bold=True)
    apps_sql = '''SELECT * FROM apps
WHERE school_id = ? AND status = 'active'
ORDER BY created_at DESC, id DESC LIMIT 3'''
    H.add_code_block(slide, 0.55, 2.0, 7.2, 0.9, apps_sql, (2,))

    H.add_text(slide, 0.55, 3.0, 7.2, 0.25, '② exams：真题（JOIN files + users）',
               11.5, T.DARK_BLUE, bold=True)
    exams_sql = '''SELECT e.*, f.mime_type AS file_mime_type,
       u.nickname AS uploader_nickname
FROM exams e
JOIN files f ON f.id = e.file_id
JOIN users u ON u.id = e.uploader_id
WHERE e.school_id = ? AND e.status = 'approved'
ORDER BY e.created_at DESC, e.id DESC LIMIT 3'''
    H.add_code_block(slide, 0.55, 3.28, 7.2, 1.55, exams_sql, (2, 4, 5))

    H.add_text(slide, 0.55, 4.95, 7.2, 0.25, '③ posts：帖子（JOIN users）',
               11.5, T.DARK_BLUE, bold=True)
    posts_sql = '''SELECT p.*, u.nickname AS author_nickname
FROM posts p JOIN users u ON u.id = p.author_id
WHERE p.school_id = ? AND p.status = 'published'
ORDER BY p.created_at DESC, p.id DESC LIMIT 3'''
    H.add_code_block(slide, 0.55, 5.23, 7.2, 1.1, posts_sql, (1, 3))

    H.add_round_rect(slide, 8.0, 1.75, 4.8, 4.6, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 8.2, 1.9, 4.4, 0.28, '三条查询的共同规则', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.22, 2.32, 4.4, 3.9, [
        'school_id 来自 req.user.school_id（会话），不是 URL 参数',
        '状态过滤：active / approved / published',
        'ORDER BY created_at DESC, id DESC：最新在前，id 打破并列',
        'LIMIT 3：首页只展示最新三条',
        'Promise.all：三条查询并发执行，连接池自动复用',
        'JOIN 把昵称、文件类型拼进同一行结果',
    ], size=9.6, gap=0.08)
    _takeaway(slide, '首页查询三原则：本校隔离、状态过滤、JOIN 补齐展示字段；三条查询并发执行。')


# ---------------------------------------------------------------- 首页数据渲染
def draw_home_render(slide, spec):
    H.add_text(slide, 0.55, 1.72, 6.3, 0.25, '后端：序列化并返回 JSON',
               11.5, T.DARK_BLUE, bold=True)
    assemble = '''const [apps, exams, posts] = await Promise.all([...]);

res.json({
  data: {
    school: { id: String(req.user.school_id),
              name: req.user.school_name },
    apps: apps.map(formatApp),
    exams: exams.map(formatExam),
    posts: posts.map(formatPost)
  }
});'''
    H.add_code_block(slide, 0.55, 2.0, 6.3, 2.15, assemble, (7, 8, 9))

    H.add_text(slide, 0.55, 4.28, 6.3, 0.25, '返回的 JSON（节选）',
               11.5, T.DARK_BLUE, bold=True)
    json_sample = '''{ "data": {
  "school": { "id": "1", "name": "中山大学" },
  "apps": [ { "id": "3", "name": "课表助手",
              "downloadUrl": "/api/apps/3/download" } ],
  "exams": [ { "id": "12", "title": "高数 2025 春期末",
               "fileType": "PDF", "uploader": "alice" } ],
  "posts": [ { "id": "8", "title": "求组队刷题",
               "author": "bob", "createdAt": "2026-11-14T..." } ]
} }'''
    H.add_code_block(slide, 0.55, 4.56, 6.3, 1.75, json_sample, (2, 3, 5, 7))

    H.add_text(slide, 7.15, 1.72, 5.6, 0.25, '前端：接收 data 并渲染',
               11.5, T.DARK_BLUE, bold=True)
    front = '''const data = await api.get('/api/home');
// api.js 已解包 payload.data
$('#hero-sub').textContent =
  `小工具、真题、同学圈——都在 ${data.school.name}`;

renderApps(data.apps);
renderExams(data.exams);
renderPosts(data.posts);'''
    H.add_code_block(slide, 7.15, 2.0, 5.6, 1.65, front, (1,))

    H.add_text(slide, 7.15, 3.78, 5.6, 0.25, '渲染：空状态 + 建 DOM',
               11.5, T.DARK_BLUE, bold=True)
    render = '''function renderExams(exams) {
  const host = document.getElementById('home-exams');
  if (!exams.length) return renderEmpty(host, '暂无已审核真题');
  host.replaceChildren();
  for (const exam of exams) {
    const item = el('div', 'list-item');
    item.append(el('span', 'app-icon',
      exam.fileType === 'PDF' ? '📄' : '🖼️'));
    item.append(el('h3', '', exam.title));
    item.append(el('div', 'meta',
      `${exam.subject} · ${exam.semester} · ${exam.uploader}`));
    host.append(item);
  }
}'''
    H.add_code_block(slide, 7.15, 4.06, 5.6, 2.25, render, (3, 5, 8))
    _takeaway(slide, '后端两次拼装：SQL JOIN 拼出行，serializer 拼成稳定 JSON；前端按字段建 DOM，空数组走空状态。')


# ---------------------------------------------------------------- .env 基础项
def draw_env_basic(slide, spec):
    rows = [
        ['变量', '示例值', '作用与为什么'],
        ['NODE_ENV', 'development / production', '决定 isProd：trust proxy、Secure Cookie、密钥必填、是否用 express.static'],
        ['PORT', '3100', 'Node 监听端口；只绑 127.0.0.1，公网请求由 Nginx 进入'],
        ['PUBLIC_ORIGIN', 'http://localhost:8088', '对外访问地址；用于生成绝对链接/回调（当前代码保留配置）'],
        ['DB_HOST', '127.0.0.1', 'MySQL 主机；生产可指向本机或独立数据库'],
        ['DB_PORT', '3308 / 3306', '本地 Docker 映射 3308，避免与系统 MySQL 冲突；生产 3306'],
        ['DB_NAME', 'campus2', '业务库名；测试库用 campus2_test，互不污染'],
        ['DB_USER', 'campus2', '最小权限账号；不使用 root 连接业务'],
        ['DB_PASSWORD', '******', '数据库密码；只放 .env，不进仓库、不进发布包'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.4, rows, [2.0, 3.3, 6.8], font_size=8.8)
    _takeaway(slide, '环境变量只回答三件事：怎么跑、连哪、对外是谁；值随环境变，代码不变。')


# ---------------------------------------------------------------- .env 安全项
def draw_env_secrets(slide, spec):
    rows = [
        ['变量', '示例值', '作用与为什么'],
        ['SESSION_SECRET', '长随机串', '用户会话 Cookie 签名；生产缺失即启动失败'],
        ['ADMIN_SESSION_SECRET', '另一条长随机串', '管理员会话独立签名；必须与用户密钥不同'],
        ['TOTP_ENCRYPTION_KEY', '64 位十六进制', 'AES-256-GCM 加密管理员 TOTP 密钥；格式启动时校验'],
        ['ADMIN_USERNAME', 'admin', 'seed:admin 创建的管理员账号'],
        ['ADMIN_DISPLAY_NAME', '平台管理员', '管理端显示名'],
        ['ADMIN_DEFAULT_PASSWORD', '临时强密码', '首次 seed 的初始密码；登录后强制改密 + 绑定 TOTP'],
        ['UPLOAD_DIR', './uploads / shared/uploads', '上传目录；相对 server/ 解析；必须在 web 根之外'],
        ['USE_X_ACCEL', 'false / true', '下载由 Node sendFile 还是 Nginx X-Accel；生产 true'],
        ['RATE_LIMIT_DISABLED', '1 / 0', '1 关闭限流，仅本地/测试；生产必须 0'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.4, rows, [2.25, 3.1, 6.75], font_size=8.4)
    _takeaway(slide, '密钥与管理员配置决定安全底线；文件与开关只允许在开发环境放宽。')


# ---------------------------------------------------------------- 后端调试
def draw_backend_debug(slide, spec):
    cards = [
        ('1', '热重载启动', 'npm --prefix server run dev',
         'node --watch；改文件自动重启；启动日志打印 env 与 db'),
        ('2', '请求日志', 'METHOD URL status ms req=id actor=...',
         '500 日志带 [req.id] 与堆栈；Nginx 看 /tmp/campus2-nginx-*.log'),
        ('3', '接口最小验证', 'curl -i 127.0.0.1:3100/api/health',
         '先直连 Node，再查 8088 经 Nginx；401/403/422/500 分层'),
        ('4', '数据库直查', 'docker exec -it campus2-mysql mysql',
         '用 campus2 账号查 users / user_sessions / exams / files'),
        ('5', '断点调试', 'node --inspect-brk src/server.js',
         'chrome://inspect 或 VS Code attach；看 body/session/SQL 参数'),
        ('6', '测试与脚本', 'npm --prefix server test',
         'campus2_test 隔离；dev:totp 生成码；smoke-frontend 16 页'),
    ]
    for idx, (num, title, cmd, body) in enumerate(cards):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.0
        y = 1.8 + row * 2.1
        H.add_round_rect(slide, x, y, 3.85, 1.85, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.16, y + 0.12, 0.34, 0.24, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, x + 0.6, y + 0.11, 3.1, 0.26, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.16, y + 0.52, 3.55, 0.26, cmd, 8.2, T.TEXT,
                   bold=True, font=T.MONO)
        H.add_text(slide, x + 0.16, y + 0.88, 3.55, 0.85, body, 8.6, T.BODY, spacing=1.15)
    H.add_text(slide, 0.55, 6.0, 11.95, 0.3,
               '调试顺序：进程/端口 → req id 日志 → 接口复现 → 数据库 → 测试锁定。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '先让错误暴露，再沿请求链路逐层缩小范围；不要一上来就改代码。')


# ---------------------------------------------------------------- npm 脚本（运行）
def draw_scripts_run(slide, spec):
    rows = [
        ['脚本', '实际命令', '作用', '使用场景'],
        ['dev', 'node --watch src/server.js', '开发启动，文件变更自动重启', '日常开发；改完保存即生效'],
        ['start', 'node src/server.js', '普通启动，无 watch', '演示/排障；systemd 生产直接用 node'],
        ['migrate', 'node scripts/migrate.js', '按 schema_migrations 顺序执行 migrations/*.sql', '首次部署、拉新代码、测试库重建'],
        ['seed:admin', 'node scripts/seed-admin.js', '按 ADMIN_* 创建管理员；pending_bind + 强制改密', '生产首次初始化；管理员重建'],
        ['seed:dev', 'node scripts/seed-dev.js', '写入本地演示数据：学校域名、3 用户、2 应用、2 帖子', '本地演示/联调；禁止生产运行'],
        ['dev:totp', 'node scripts/dev-totp.js <key> [--qr]', '用密钥生成当前 6 位码/二维码', '本地无验证器时登录管理端；仅本地'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.25, rows, [1.7, 3.2, 3.6, 3.6], font_size=8.8)
    H.add_text(slide, 0.55, 6.12, 11.95, 0.25,
               '推荐顺序：migrate → seed:admin → seed:dev → dev；生产只跑 migrate + seed:admin。',
               10.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '脚本是项目的操作手册：每个命令只做一件事，场景错了就会污染数据。')


# ---------------------------------------------------------------- npm 脚本（测试）
def draw_scripts_test(slide, spec):
    rows = [
        ['脚本', '实际命令', '作用', '使用场景'],
        ['test', 'node --test --test-concurrency=1 "test/**/*.test.js" + env', '单元 + 集成全跑', '提交前 / CI 总校验'],
        ['test:unit', 'node --test "test/unit/*.test.js"', '只跑纯函数单元测试', '改工具函数/校验规则，快速反馈'],
        ['test:integration', '同上 + test/integration/*.test.js + env', '只跑真实 HTTP + MySQL', '改路由/中间件/数据库时'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 2.55, rows, [1.8, 4.3, 3.0, 3.0], font_size=8.8)

    H.add_round_rect(slide, 0.55, 4.55, 12.1, 1.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 4.68, 11.7, 0.25, '集成测试前的环境变量：为什么固定', 11.5,
               T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 5.02, 5.6, 0.95, [
        'NODE_ENV=test：isTest 生效',
        'DB_NAME=campus2_test：独立测试库',
        'RATE_LIMIT_DISABLED=1：避免 429 干扰',
    ], size=9.0, gap=0.03)
    H.add_bullets(slide, 6.6, 5.02, 5.8, 0.95, [
        'USE_X_ACCEL=false：下载走 Node，能断言响应体',
        'UPLOAD_DIR=./test/uploads：测试文件隔离',
        '--test-concurrency=1：串行，避免 resetDatabase 互相清库',
    ], size=9.0, gap=0.03)
    H.add_text(slide, 0.55, 6.18, 11.95, 0.25,
               '提交前：npm --prefix server test；本地按改动范围选 unit 或 integration。',
               10.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '三条测试脚本共用 Node test runner；环境变量保证测试不碰演示库、不受限流、文件隔离。')


# ---------------------------------------------------------------- P58
def draw_dao(slide, spec):
    before = '''// service 直接写 SQL
const rows = await query(
  'SELECT * FROM users WHERE email = ?',
  [email]
);
const user = rows[0];'''
    after = '''// DAO 封装数据访问
const user = await userDao.findByEmail(email);
// service 只关心业务
if (!user) throw errors.invalidCredentials();'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '现在：SQL 在 service 里', 12.5, T.DANGER, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.0, 1.55, before, (2, 3), (),
                     'service 直接 query（示意）')
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, 'DAO：把 SQL 收进数据层', 12.5, T.BLUE, bold=True)
    H.add_code_block(slide, 6.9, 2.2, 5.5, 1.55, after, (2, 4), (),
                     'userDao.findByEmail（示意）')
    H.add_bullets(slide, 0.62, 4.0, 11.8, 2.0, [
        'DAO / Repository：一张表或一个聚合一个数据访问对象，方法如 findByEmail、insert、updateStatus。',
        '好处：SQL 集中、可 mock、schema 变化影响面小；代价：多一层抽象与映射。',
        '事务：DAO 方法接收 connection/transaction，不自己开事务；事务边界仍在 service。',
        '复杂查询可用 Query Builder/ORM，但不要把所有 SQL 都藏到魔法里。',
    ], size=10.2, gap=0.08)
    _takeaway(slide, 'DAO 把 SQL 从业务里抽出来；简单项目可以不用，复杂系统值得。')


# ---------------------------------------------------------------- P59
def draw_disttx(slide, spec):
    cards = [
        ('2PC 两阶段提交', '准备 → 提交/回滚', '强一致；阻塞、协调者单点、性能差', T.DANGER),
        ('TCC', 'Try → Confirm → Cancel', '业务补偿；实现复杂，需幂等', T.MID_BLUE),
        ('Saga', '本地事务链 + 补偿', '最终一致；补偿逻辑与幂等是关键', T.BLUE),
        ('Outbox', '同库写 outbox → 异步投递', '最终一致；避免双写丢失，需去重', T.rgb('70AD47')),
    ]
    for idx, (title, flow, note, color) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 6.0
        y = 1.8 + row * 2.1
        H.add_round_rect(slide, x, y, 5.75, 1.9, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_rect(slide, x, y, 0.06, 1.9, fill=color)
        H.add_text(slide, x + 0.18, y + 0.12, 5.3, 0.28, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 5.3, 0.3, flow, 10.0, T.TEXT, bold=True)
        H.add_text(slide, x + 0.18, y + 1.0, 5.3, 0.6, note, 9.2, T.BODY, spacing=1.15)
    H.add_text(slide, 0.55, 6.05, 11.95, 0.3,
               '优先避免分布式事务：先做边界与单库事务；必须跨服务时选 Saga/Outbox，并保证幂等。',
               10.3, T.DARK_BLUE, bold=True)
    _takeaway(slide, '分布式事务没有免费的一致性：要么强一致付性能，要么最终一致付补偿与幂等。')


# ---------------------------------------------------------------- P60
def draw_password(slide, spec):
    H.add_text(slide, 0.6, 1.75, 5.8, 0.3, '密码存储六条规则', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.6, 2.2, 5.9, 3.8, [
        '绝不存明文，也不用可逆加密存密码',
        '每用户随机 salt；用 argon2id / bcrypt / scrypt',
        '全局 pepper 放环境变量，增加数据库泄露成本',
        '校验用恒定时间比较，避免时序侧信道',
        '登录限流 + 失败锁定 + 密码策略',
        '重置令牌只存哈希、带 TTL、一次性',
    ], size=10.2, gap=0.1)
    code = '''import argon2 from 'argon2';

const hash = await argon2.hash(password);
const ok = await argon2.verify(hash, input);

// TOTP 密钥才需要可逆加密
const encrypted = encryptSecret(secret);'''
    H.add_code_block(slide, 6.9, 2.2, 5.5, 2.4, code, (3, 4), (),
                     'server/src/utils/password.js（简化示意）')
    H.add_text(slide, 6.9, 4.9, 5.5, 0.8,
               '密码：单向哈希，永不可逆。\nTOTP 密钥：需要验证时解密，所以用 AES 加密。',
               9.8, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, '密码只存哈希；TOTP 密钥才需要可逆加密；两者不能混用。')


# ---------------------------------------------------------------- P61
def draw_https(slide, spec):
    rows = [
        ['维度', 'HTTP', 'HTTPS'],
        ['传输', '明文', 'TLS 加密'],
        ['完整性', '可被篡改', 'TLS 校验完整性'],
        ['身份', '不验证服务器', '证书验证服务器身份'],
        ['端口', '80', '443'],
        ['Cookie', '不能 Secure', 'Secure + HttpOnly'],
    ]
    H.add_table(slide, 0.55, 1.8, 5.7, 3.9, rows, [1.3, 2.1, 2.3], font_size=9.2)
    H.add_text(slide, 6.55, 1.75, 5.9, 0.3, '后台要做什么', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.55, 2.2, 5.9, 3.5, [
        'Nginx 终止 TLS：证书 + 私钥，HTTP 301 跳 HTTPS',
        'HSTS：告诉浏览器以后只走 HTTPS',
        'Cookie 加 Secure；SameSite=Lax/Strict',
        'Express 开 trust proxy，读 X-Forwarded-Proto',
        '避免混合内容：页面里的 http:// 资源全部换 https',
        '证书自动续期（certbot），监控到期',
    ], size=9.8, gap=0.07)
    H.add_text(slide, 0.55, 5.95, 11.95, 0.4,
               'HTTPS 在入口终止；应用要知道自己在外网是 HTTPS，否则 Secure Cookie/跳转会出错。',
               10.3, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'HTTPS = TLS 加密 + 完整性 + 身份；后台改的是入口、Cookie 与代理头。')


# ---------------------------------------------------------------- P62
def draw_micro_split(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.6, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.1, 0.3, '什么时候考虑拆', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 5.1, 3.2, [
        '团队规模变大，单仓协作成本高',
        '不同模块需要独立发布/扩容',
        '领域边界清晰，可独立演进',
        '单体已成为部署与故障的瓶颈',
        '不是“用户多”就一定要拆',
    ], size=10.0, gap=0.1)
    H.add_text(slide, 6.6, 1.75, 5.8, 0.3, '按业务能力拆，不按技术层拆', 12.5, T.DARK_BLUE, bold=True)
    boxes = [
        ('API Gateway', 6.7, 2.2, T.DARK_BLUE),
        ('Auth 服务', 8.7, 2.2, T.BLUE),
        ('Exam 服务', 6.7, 3.1, T.MID_BLUE),
        ('Community 服务', 8.7, 3.1, T.MID_BLUE),
        ('File 服务', 6.7, 4.0, T.rgb('70AD47')),
        ('通知 服务', 8.7, 4.0, T.rgb('70AD47')),
    ]
    for name, x, y, color in boxes:
        H.add_round_rect(slide, x, y, 1.8, 0.6, fill=color, line=None, radius=0.08)
        H.add_text(slide, x + 0.08, y + 0.16, 1.65, 0.25, name, 8.8, T.WHITE, bold=True,
                   align=PP_ALIGN.CENTER)
    H.add_text(slide, 6.7, 4.85, 5.8, 0.7,
               '每个服务独立数据库/缓存；通过 API 或事件协作；\n网关统一鉴权、限流、路由。',
               9.5, T.BODY, spacing=1.2)
    _takeaway(slide, '先模块化，再服务化；按业务能力拆，不要为了微服务而微服务。')


# ---------------------------------------------------------------- P63
def draw_micro_gov(slide, spec):
    cards = [
        ('可观测性', '日志、指标、链路追踪；请求 ID 贯穿'),
        ('弹性', '限流、熔断、重试、超时、降级'),
        ('配置与发现', '配置中心、服务注册/发现'),
        ('交付', 'CI/CD、版本与契约、灰度/回滚'),
        ('安全', 'mTLS、最小权限、密钥管理'),
        ('组织', '服务 owner、SLO、on-call、变更管理'),
    ]
    for idx, (title, body) in enumerate(cards):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.0
        y = 1.8 + row * 2.1
        H.add_round_rect(slide, x, y, 3.8, 1.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, y + 0.12, 3.4, 0.3, title, 12.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, y + 0.55, 3.4, 1.2, body, 9.5, T.BODY, spacing=1.2)
    _takeaway(slide, '微服务的成本在治理；没有可观测、弹性、交付与 owner，微服务只是分布式单体。')


SLIDES = [
    {'kind': 'section', 'number': '04', 'title': '后端：从入口到服务治理',
     'english': 'From Entry to Services',
     'cards': [('入口', 'Nginx / 应用服务器'), ('状态', '会话、Token、密码'), ('演进', 'DAO、分布式事务、微服务')],
     'notes': '这一幕从 Nginx 入口讲到应用服务器、会话、数据访问、分布式事务、安全与微服务治理。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'Nginx：应用前面的入口',
     'subtitle': '静态、反代、内部文件、TLS 终止；浏览器只访问它',
     'draw': draw_nginx, 'notes': '讲 Nginx 四个角色与为什么不直接暴露 Node/MySQL。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'number': '4a',
     'title': '输入 http://localhost:8088/ 之后发生了什么',
     'subtitle': 'Nginx 先把 / 映射成 index.html；页面脚本拿到 401 后，才跳到 login.html',
     'draw': draw_first_request,
     'notes': '把 Nginx 配置与前端跳转串起来：server/location 匹配、try_files 与 index、/api 反代、401 与 location.replace。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'Nginx 配置详解（一）：静态服务器与反向代理',
     'subtitle': '静态请求由 Nginx 直接返回；/api 请求才反代到 127.0.0.1:3100',
     'draw': draw_nginx_static_proxy,
     'notes': '按配置从上到下讲：listen/root/index/location；重点讲 proxy_set_header 与 trust proxy 的配合。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'Nginx 配置详解（二）：文件上传与下载',
     'subtitle': '上传由 Nginx 放行、Express 校验落盘；下载由 Express 鉴权、Nginx 内部发文件',
     'draw': draw_nginx_upload_download,
     'notes': '分清两条链路：上传 Nginx 只转发，文件由 Node 落盘；下载 Node 只鉴权，文件由 Nginx 发。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '应用服务器：Express 与 Tomcat 的区别',
     'subtitle': '运行时、并发模型、部署方式与生态；不是语言优劣',
     'draw': draw_tomcat, 'notes': '逐行讲表：事件循环 vs 线程池，Node 进程 vs WAR/内嵌。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'Next.js：全栈工程化框架',
     'subtitle': '文件路由、SSR/SSG、API Routes、Server Components、构建',
     'draw': draw_nextjs, 'notes': 'Next.js 不只是后端；它把前端、渲染、路由、构建与 API 约定在一起。'},
    A34[8],
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'number': '4b',
     'title': '用 npm 启动服务：一行命令背后发生了什么',
     'subtitle': 'npm 不是服务器，是包管理器 + 脚本执行器；它把“怎么装、怎么跑”固定进项目',
     'draw': draw_npm,
     'notes': '先问 npm start 到底执行了什么；打开 package.json 指 scripts.start，再讲 install 与 lock 文件；最后说明生产 systemd 直接用 node 启动的原因。'},
    A34[9],
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '.env 逐项说明（一）：运行环境、服务与数据库',
     'subtitle': '这些值决定 Node 怎么启动、连哪个数据库、对外是什么地址',
     'draw': draw_env_basic,
     'notes': '按三组讲：运行环境、服务端口、数据库；强调 3308/3306 差异与最小权限账号。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '.env 逐项说明（二）：密钥、管理员、文件与开关',
     'subtitle': '两套会话密钥、TOTP 密钥、管理员种子、上传目录与行为开关',
     'draw': draw_env_secrets,
     'notes': '按四组讲：会话密钥、TOTP 密钥、管理员种子、文件与开关；强调生产缺密钥启动失败。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '开发时怎么调试后端',
     'subtitle': '先让错误暴露，再按请求链路逐层定位：日志 → 接口 → 数据库 → 测试',
     'draw': draw_backend_debug,
     'notes': '六张卡片：热重载、请求日志、接口验证、数据库、断点、测试；最后给固定排查顺序。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'npm 脚本（一）：运行、迁移与种子',
     'subtitle': 'dev / start / migrate / seed:admin / seed:dev / dev:totp 各自做什么',
     'draw': draw_scripts_run,
     'notes': '逐行讲六个脚本的作用与风险；强调 migrate 可重复、seed:dev 禁止生产、dev:totp 仅本地。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'npm 脚本（二）：测试脚本与环境变量',
     'subtitle': 'test / test:unit / test:integration 的分工，以及那串环境变量为什么固定',
     'draw': draw_scripts_test,
     'notes': '讲三条测试脚本的差异与六个环境变量的作用；强调 campus2_test 隔离与串行执行。'},
    A34[10],
    A34[11],
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '用户会话（一）：登录时怎么生成、存在哪',
     'subtitle': '登录成功换新 sid；会话数据写 MySQL；Cookie 只带随机 sid',
     'draw': draw_session_create,
     'notes': '从登录成功讲起：regenerate 换 sid、写 userId、save 落库、Set-Cookie；强调会话只存 userId。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '用户会话（二）：每次请求怎么校验、怎么过期',
     'subtitle': 'Cookie → 会话表 → 用户表；过期、退出、改密、禁用/停用都能立即失效',
     'draw': draw_session_validate,
     'notes': '按请求链讲：Cookie → 会话表 → 用户表；再讲六种失效情形，最后落到前端 /me 与 401。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '用户验证：Token + Redis 与 Session 的区别',
     'subtitle': '无状态校验 + 有状态撤销；JWT/opaque token、刷新轮换、黑名单',
     'draw': draw_token, 'notes': '对比 Cookie+MySQL 与 Token+Redis；强调撤销、TTL、刷新。'},
    A34[12],
    A34[13],
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '首页数据（一）：三条 SQL 怎么查',
     'subtitle': '本校隔离 + 状态过滤 + 各取最新 3 条；JOIN 把昵称与文件类型拼进结果行',
     'draw': draw_home_query,
     'notes': '讲三条 SQL 的 WHERE 三件套与两组 JOIN；强调 schoolId 来自会话。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '首页数据（二）：拼装、返回与渲染',
     'subtitle': 'SQL 行 → serializer → JSON 契约 → 前端 DOM；空数组走空状态',
     'draw': draw_home_render,
     'notes': '讲两次拼装：SQL JOIN 与 serializer；再对照 home.js 的 render 函数与 Network 响应。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '数据访问：从直接 SQL 到 DAO',
     'subtitle': '把 SQL 收进数据层；事务边界仍在 service',
     'draw': draw_dao, 'notes': '对比 service 直接 query 与 DAO；讲好处与过度设计风险。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '分布式事务：2PC、TCC、Saga、Outbox',
     'subtitle': '跨服务一致性没有免费午餐；优先避免，必须时最终一致',
     'draw': draw_disttx, 'notes': '四种方案各自代价；强调幂等与补偿。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '用户密码如何安全存储',
     'subtitle': 'argon2id + salt + pepper；密码哈希与 TOTP 加密不是一回事',
     'draw': draw_password, 'notes': '讲六条规则与代码；区分单向哈希与可逆加密。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'HTTPS 与 HTTP：后台要改什么',
     'subtitle': 'TLS 加密、完整性、身份；入口终止、Secure Cookie、trust proxy',
     'draw': draw_https, 'notes': '对比 HTTP/HTTPS；讲 Nginx TLS、HSTS、Secure Cookie、proxy 头。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '用户量变大：何时与如何拆微服务',
     'subtitle': '按业务能力拆，不按技术层拆；网关、独立数据、事件协作',
     'draw': draw_micro_split, 'notes': '先讲何时拆，再讲拆分示例；不要为了微服务而微服务。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '微服务治理：没有治理就只是分布式单体',
     'subtitle': '可观测、弹性、配置发现、交付、安全、组织',
     'draw': draw_micro_gov, 'notes': '六类治理能力；强调成本与 owner/SLO。'},
]
