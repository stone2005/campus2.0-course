import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 14
def draw_pages(slide, spec):
    rows = [
        ('页面', '模块', '主要动作'),
        ('index.html', 'pages/home.js', '取首页三块数据并渲染'),
        ('app-center.html', 'pages/app-center.js', '分类、列表、跳转'),
        ('exam-lib.html', 'pages/exam-lib.js', '分页、筛选、下载'),
        ('exam-upload.html', 'pages/exam-upload.js', '选文件、上传、进度'),
        ('community.html', 'pages/community.js', '版块、发帖、列表'),
        ('profile.html', 'pages/profile.js', '我的内容、改密'),
        ('login/register', 'pages/login.js / register.js', '表单校验、提交'),
    ]
    H.add_table(slide, 0.55, 1.85, 8.0, 4.0, [list(r) for r in rows], [2.2, 3.1, 2.7], font_size=10.0)
    H.add_round_rect(slide, 8.85, 1.8, 3.65, 4.1, fill=T.CODE_BG, line=T.BORDER, radius=0.04)
    H.add_text(slide, 9.05, 1.95, 3.3, 0.28, '共享层', 13.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 9.05, 2.35, 3.3, 3.3,
               'api.js\n  统一请求\n\n'
               'auth.js\n  当前用户\n\n'
               'ui.js\n  提示 / 空状态\n  表单错误\n\n'
               'pages/*.js\n  每页一个模块',
               10.5, T.TEXT, font=T.MONO, spacing=1.25)
    _takeaway(slide, '页面只负责“取数、渲染、反馈”，网络与通用交互都沉到共享层。')


# ---------------------------------------------------------------- slide 19
def draw_safe_render(slide, spec):
    code = '''// 危险：把用户内容拼进 HTML
feed.innerHTML = `<h3>${post.title}</h3>`;

// 安全：先建节点，再把内容当文本
const title = el('h3', '', post.title);
feed.append(title);'''
    H.add_text(slide, 0.6, 1.8, 6.2, 0.3, '用户内容一律当文本', 15.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.3, 6.2, 2.4, code, (6,), (),
                     'web/assets/js/ui.js:4-9（简化示意）')
    H.add_bullets(slide, 0.62, 4.95, 6.15, 1.2, [
        'el() 内部用 textContent，不解析 HTML。',
        '列表渲染用 createElement + append，不用字符串拼接。',
    ], size=11.0)
    H.add_round_rect(slide, 7.1, 1.8, 5.4, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 7.35, 1.95, 4.9, 0.3, '管理端前端：一套 API，五个面板', 13.5, T.DARK_BLUE, bold=True)
    admin_code = '''const state = await api.get('/api/admin/auth/me');
if (state.stage === 'active') { ... }
if (state.stage === 'setup_required') { ... }
if (state.stage === 'totp_required') { ... }'''
    H.add_code_block(slide, 7.35, 2.45, 4.9, 1.75, admin_code, (1, 2, 3), (),
                     'web/assets/js/pages/admin/login.js:13-31（简化示意）')
    H.add_bullets(slide, 7.37, 4.45, 4.85, 1.5, [
        '登录、绑定、TOTP、恢复码是同一页的五个面板。',
        '共用 api.js；管理员 Cookie 与用户 Cookie 不同。',
    ], size=10.8)
    _takeaway(slide, 'XSS 的根因是“把数据当代码”；管理端的安全边界则从 Cookie 名字开始分开。')


# ---------------------------------------------------------------- slide 21
def draw_create_server(slide, spec):
    steps = [
        ('01', '装 Node 24 LTS', 'node -v / npm -v'),
        ('02', '建 package.json', '"type": "module" + scripts'),
        ('03', '写 server.js', '启动 HTTP，先检查数据库'),
        ('04', '写 app.js', '装配中间件与路由'),
        ('05', '写 modules/xxx', 'routes + service + SQL'),
        ('06', '启动并验证', 'curl /api/health'),
    ]
    y = 1.8
    for idx, (num, title, desc) in enumerate(steps):
        H.add_pill(slide, 0.6, y, 0.55, 0.32, num, fill=T.BLUE if idx < 5 else T.ACCENT,
                   color=T.WHITE if idx < 5 else T.TEXT, size=10.5)
        H.add_text(slide, 1.3, y - 0.02, 3.3, 0.3, title, 13.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.3, y + 0.28, 3.4, 0.24, desc, 10.0, T.BODY)
        if idx < len(steps) - 1:
            H.add_arrow(slide, 0.87, y + 0.36, 0.87, y + 0.63, color=T.MUTED, width=1.0)
        y += 0.7
    right_code = '''# 安装与启动
npm --prefix server install
npm --prefix server run migrate
npm --prefix server start

# 最小验证
curl http://127.0.0.1:3100/api/health
# {"data":{"status":"ok","db":"ok"}}'''
    H.add_code_block(slide, 5.35, 1.9, 7.0, 3.6, right_code, (), (),
                     'server/package.json · 启动与验证')
    H.add_text(slide, 5.35, 5.65, 7.0, 0.45,
               '先把“能启动、能连库、能返回 JSON”跑通，再往里加业务。',
               11.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '创建后端不是“写一个大文件”，而是六步搭出一条最小可验证的装配线。')


# ---------------------------------------------------------------- slide 25
def draw_middleware(slide, spec):
    csrf_code = '''export function csrfProtection(req, res, next) {
  if (SAFE_METHODS.has(req.method)) return next();
  const cookieToken = req.cookies?.[config.session.csrfCookieName];
  const headerToken = req.get('x-csrf-token');
  if (!cookieToken || !headerToken
      || !safeEqual(cookieToken, headerToken)) {
    return next(errors.csrf());
  }
  next();
}'''
    auth_code = '''export async function requireUser(req, res, next) {
  if (!req.session?.userId) {
    return next(errors.unauthenticated());
  }
  const row = await queryOne(
    `SELECT u.*, s.name AS school_name
     FROM users u JOIN schools s ON s.id = u.school_id
     WHERE u.id = ?`, [req.session.userId]);
  if (!row) return next(errors.unauthenticated());
  req.user = row;
  next();
}'''
    H.add_text(slide, 0.6, 1.75, 5.9, 0.3, 'CSRF：双提交校验', 14.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 5.9, 2.55, csrf_code, (4, 5, 6), (),
                     'server/src/middleware/csrf.js:26-34')
    H.add_text(slide, 6.75, 1.75, 5.7, 0.3, '鉴权：每次从会话取用户', 14.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 6.75, 2.2, 5.7, 2.55, auth_code, (2, 3, 7, 8), (),
                     'server/src/middleware/auth.js:4-24（简化示意）')
    H.add_bullets(slide, 0.62, 5.0, 11.8, 1.0, [
        '认证 = 你是谁；授权 = 你能不能做这件事。requireUser 做前者，requireSchool/requireAdminStage 做后者。',
        'GET/HEAD/OPTIONS 放行 CSRF；所有写请求必须同时带 Cookie 与请求头令牌。',
    ], size=11.0)
    _takeaway(slide, '中间件只做一件事，并且能在业务代码之前把不合格的请求拦下来。')


# ---------------------------------------------------------------- slide 26
def draw_layering(slide, spec):
    route_code = '''router.post('/login', loginLimiter,
  validateBody(loginSchema),
  asyncHandler(async (req, res) => {
    const user = await loginUser(
      req.body.account, req.body.password);
    req.session.regenerate((error) => {
      if (error) return res.status(500).json(...);
      req.session.userId = user.id;
      req.session.save(() =>
        res.json({ data: { user } }));
    });
  }));'''
    service_code = '''export async function loginUser(account, password) {
  const value = String(account || '').trim();
  const rows = value.includes('@')
    ? await query(`SELECT ... WHERE u.email = ?`, [...])
    : await query(`SELECT ... WHERE u.student_id = ?`, [...]);
  if (!rows.length) throw errors.invalidCredentials();
  const user = rows[0];
  const passwordOk = await verifyPassword(
    user.password_hash, String(password || ''));
  if (!passwordOk) { /* 失败计数 / 锁定 */ }
  if (user.status === 'pending') throw errors.userPending();
  return formatUser(user);
}'''
    H.add_text(slide, 0.6, 1.75, 5.9, 0.3, 'routes：只读参数、调 service、返回', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 5.9, 3.0, route_code, (5, 6, 9), (),
                     'server/src/modules/auth/routes.js:51-62（简化示意）')
    H.add_text(slide, 6.75, 1.75, 5.7, 0.3, 'service：业务规则与 SQL', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 6.75, 2.2, 5.7, 3.0, service_code, (6, 7, 11, 12), (),
                     'server/src/modules/auth/service.js:86-137（简化示意）')
    H.add_bullets(slide, 0.62, 5.45, 11.8, 0.8, [
        'routes 不写 SQL、不拼业务；service 不碰 req/res。分层让每一段都能单独测试。',
        '错误统一抛 AppError，最后由 errorHandler 变成 JSON。',
    ], size=10.8)
    _takeaway(slide, '路由是前台接待，service 是办事窗口，SQL 只在数据层出现。')


SLIDES = [
    {'kind': 'section', 'number': '03', 'title': '前端：页面怎么变成应用',
     'english': 'From Pages to an Application',
     'cards': [('模块', '每页一个 ES Module'), ('请求', '统一入口 api.js'), ('渲染', '安全的 DOM 操作')],
     'notes': '这一幕讲前端如何把静态页面接上真实接口。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '页面清单与模块化',
     'subtitle': '每个 HTML 只负责结构，行为放在同名的 ES Module 里',
     'draw': draw_pages, 'notes': '带学生认页面与模块的对应关系；强调共享层只有 api/auth/ui。'},
    {'kind': 'code', 'act_label': '第三幕 · 前端', 'number': '3a', 'title': '统一请求与 CSRF',
     'subtitle': '页面不直接 fetch；所有请求从这里进出',
     'code': '''async function request(method, path, body, options = {}) {
  const { headers = {}, retry = true, raw = false } = options;
  const init = { method, credentials: 'same-origin',
                 headers: { ...headers } };
  if (body !== undefined && body !== null) {
    init.headers['Content-Type'] = 'application/json';
    init.body = JSON.stringify(body);
  }
  if (!['GET', 'HEAD', 'OPTIONS'].includes(method)) {
    init.headers['X-CSRF-Token'] = await fetchCsrf();
  }
  const response = await fetch(path, init);
  const payload = await response.json();
  if (!response.ok) {
    const error = payload?.error || {};
    if (response.status === 403 && error.code === 'CSRF_INVALID' && retry) {
      csrfToken = null;
      await fetchCsrf(true);
      return request(method, path, body, { ...options, retry: false });
    }
    throw new ApiError(...);
  }
  return raw ? payload : (payload?.data ?? payload);
}''',
     'highlights': (10, 16, 19, 23),
     'annotations': ((10, '写请求先取令牌'), (16, '403 重试一次'), (23, '统一取 data')),
     'path_label': 'web/assets/js/api.js:28-72（简化示意）',
     'bullets': ['写请求自动带 X-CSRF-Token；失败只重试一次。', '页面拿到的永远是 data，不是整包 JSON。'],
     'takeaway': '把网络细节关进一个入口，页面代码才会干净。',
     'notes': '重点讲三件事：统一 JSON、自动带 CSRF、403 重试；不要逐行读。'},
    {'kind': 'code', 'act_label': '第三幕 · 前端', 'number': '3b', 'title': '登录态与导航',
     'subtitle': '页面怎么知道“我是谁”，以及没登录时去哪里',
     'code': '''let cachedUser = null;

export async function getMe() {
  if (cachedUser) return cachedUser;
  const data = await api.get('/api/auth/me');
  cachedUser = data.user;
  return cachedUser;
}

export async function mountUserNav(active = '') {
  let user;
  try {
    user = await getMe();
  } catch (error) {
    if (error.status === 401) {
      window.location.replace('/login.html');
      return null;
    }
    throw error;
  }
  // 继续渲染导航与退出按钮
}''',
     'highlights': (5, 14, 15),
     'annotations': ((5, '会话里的当前用户'), (14, '401 统一跳登录'), (20, '页面继续渲染')),
     'path_label': 'web/assets/js/auth.js:4-31（简化示意）',
     'bullets': ['前端不存 token，只认服务端会话。', '每个受保护页面先 mountUserNav()，再取自己的数据。'],
     'takeaway': '登录态只有一个来源：服务端会话；前端只做缓存与跳转。',
     'notes': '解释为什么刷新页面还能知道用户是谁：Cookie + /me。'},
    {'kind': 'code', 'act_label': '第三幕 · 前端', 'number': '3c', 'title': '页面模块三步：取数、渲染、空状态',
     'subtitle': '以首页为例，所有列表页都是这个套路',
     'code': '''const user = await mountUserNav('home');
if (user) {
  try {
    const data = await api.get('/api/home');
    document.getElementById('hero-sub').textContent =
      `小工具、真题、同学圈——都在 ${data.school.name}`;
    renderApps(data.apps);
    renderExams(data.exams);
    renderPosts(data.posts);
  } catch (error) {
    document.getElementById('hero-sub').textContent = error.message;
  }
}''',
     'highlights': (1, 4, 7, 8, 9),
     'annotations': ((1, '先确认登录态'), (4, '一次请求拿三块'), (7, '分别渲染')),
     'path_label': 'web/assets/js/pages/home.js:5-18',
     'bullets': ['渲染函数自己处理空数组：走 renderEmpty，不抛错。', '列表内容一律用 textContent / createElement。'],
     'takeaway': '页面模块只做三件事：拿数据、填 DOM、给反馈。',
     'notes': '这是学生最该抄走的页面骨架；强调空状态也是正常状态。'},
    {'kind': 'code', 'act_label': '第三幕 · 前端', 'number': '3d', 'title': '表单页：校验、三态、错误映射',
     'subtitle': '登录按钮从“可点”到“登录中…”再到恢复',
     'code': '''form.addEventListener('submit', async (event) => {
  event.preventDefault();
  hideNotice(notice);
  const account = form.account.value.trim();
  const password = form.password.value;

  setLoading(submit, true, '登录中…');
  try {
    const data = await api.post('/api/auth/login',
      { account, password, rememberMe });
    if (data.user.mustChangePassword) {
      window.location.replace('/change-password.html');
    } else {
      window.location.replace('/index.html');
    }
  } catch (error) {
    if (error.code === 'USER_PENDING') {
      showNotice(notice, '注册已提交，请等待管理员审核', 'warn');
    } else {
      showNotice(notice, error.message, 'danger');
    }
  } finally {
    setLoading(submit, false);
  }
});''',
     'highlights': (2, 8, 10, 17, 22),
     'annotations': ((2, '拦住整页刷新'), (8, '按钮进入加载态'), (10, '统一发请求'), (22, '无论成败恢复')),
     'path_label': 'web/assets/js/pages/login.js:24-58（简化示意）',
     'bullets': ['前端先做必填校验，后端仍然会再校验一次。', '错误码转成人话：USER_PENDING / USER_REJECTED / USER_DISABLED。'],
     'takeaway': '表单交互的完整闭环：拦截默认行为 → 加载态 → 请求 → 错误映射 → 恢复按钮。',
     'notes': '现场可以点一次登录，让学生看按钮文字变化与 Network。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '安全渲染与管理端前端',
     'subtitle': '用户内容是数据，不是 HTML；管理端从 Cookie 就与用户端分开',
     'draw': draw_safe_render,
     'notes': '用 innerHTML 与 textContent 的对比讲 XSS；管理端五个面板对应登录阶段。'},
    {'kind': 'section', 'number': '04', 'title': '后端：服务器是怎么创建起来的',
     'english': 'How the Server Is Built',
     'cards': [('启动', 'Node + Express + MySQL'), ('装配', '中间件与路由'), ('分层', 'routes / service / db')],
     'notes': '这一幕从零搭一个最小服务器，再逐步加装配件。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '从零创建 Express 服务：6 步',
     'subtitle': '先跑通最小闭环，再往里加业务',
     'draw': draw_create_server,
     'notes': '按六步讲，每步都对应仓库里的一个真实文件。'},
    {'kind': 'code', 'act_label': '第四幕 · 后端', 'number': '4c', 'title': '启动与配置',
     'subtitle': '启动前先确认数据库能连，失败就不要假装启动成功',
     'code': '''async function main() {
  await fs.mkdir(config.uploadDir, { recursive: true });
  await pool.query('SELECT 1');

  const server = app.listen(config.port, '127.0.0.1', () => {
    console.log(`listening on ${config.port}`);
  });
  const shutdown = () => {
    server.close(() => pool.end().finally(() => process.exit(0)));
  };
  process.on('SIGINT', shutdown);
  process.on('SIGTERM', shutdown);
}''',
     'highlights': (3, 5, 9),
     'annotations': ((3, '先检查数据库'), (5, '只监听本机'), (9, '优雅退出')),
     'path_label': 'server/src/server.js:6-27（简化示意）',
     'bullets': ['生产环境缺 SESSION_SECRET / TOTP_ENCRYPTION_KEY 会在启动时直接失败。', 'PORT、DB、上传目录全部来自环境变量，不进仓库。'],
     'takeaway': '启动脚本的职责：检查依赖、监听本机、收到信号时体面退出。',
     'notes': '强调“启动前 SELECT 1”：数据库没起来时，错误要早暴露。'},
    {'kind': 'code', 'act_label': '第四幕 · 后端', 'number': '4d', 'title': 'app.js：一条中间件装配线',
     'subtitle': '请求从上到下经过每一站，任何一站都能提前返回',
     'code': '''const app = express();

app.use(requestId);
app.use(requestLogger);
app.use(helmet({ contentSecurityPolicy: { ... } }));
app.use(express.json({ limit: '1mb' }));
app.use(cookieParser());

app.get('/api/health', healthHandler);
app.get('/api/csrf', issueCsrf);
app.use('/api', csrfProtection);

app.use('/api/auth', userSession, authRoutes);
app.use('/api/admin/auth', adminSession, adminAuthRoutes);

app.use('/api/home', userSession, requireUser,
  requirePasswordChanged, homeRouter);
app.use('/api', apiNotFound);
app.use(errorHandler);''',
     'highlights': (3, 5, 10, 12, 13, 18),
     'annotations': ((3, '先有请求 id 与日志'), (5, '安全头'), (10, 'CSRF 在业务前'), (12, '两套会话')),
     'path_label': 'server/src/app.js:26-87（简化示意）',
     'bullets': ['顺序就是语义：先解析、再校验、再鉴权、最后业务。', '错误统一交给 errorHandler，路由里不写 res.status(500)。'],
     'takeaway': 'Express 应用不是“路由集合”，而是一条有顺序的装配线。',
     'notes': '把中间件链画成装配线，逐个站讲“谁可能提前拦截”。'},
    {'kind': 'code', 'act_label': '第四幕 · 后端', 'number': '4e', 'title': '会话为什么存 MySQL',
     'subtitle': '两套 Cookie、两个 Store；用户与管理员互不串门',
     'code': '''const userStore = new MysqlSessionStore({
  table: 'user_sessions',
  subjectField: 'userId',
  subjectColumn: 'user_id',
  defaultMaxAgeMs: config.session.userMaxAgeMs
});
const adminStore = new MysqlSessionStore({
  table: 'admin_sessions',
  subjectField: 'adminId',
  subjectColumn: 'admin_id',
  extraFields: [{ field: 'currentSchoolId',
                  column: 'current_school_id' }],
  defaultMaxAgeMs: config.session.adminMaxAgeMs
});
export const userSession = session({
  name: config.session.userCookieName,
  secret: config.sessionSecret,
  store: userStore,
  cookie: { httpOnly: true, sameSite: 'lax' }
});
export const adminSession = session({
  name: config.session.adminCookieName,
  secret: config.adminSessionSecret,
  store: adminStore
});''',
     'highlights': (1, 7, 11, 22),
     'annotations': ((1, '用户会话表'), (7, '管理员会话表'), (11, '当前学校'), (22, '不同 Cookie 名')),
     'path_label': 'server/src/middleware/session.js:5-50（简化示意）',
     'bullets': ['不用 JWT：会话要能随时撤销，且管理员 2FA/当前学校需要服务端状态。', 'sid 先做 SHA-256 再入库，数据库泄露也拿不到可用会话。'],
     'takeaway': '会话存服务端，Cookie 只带一个随机 id；用户与管理员各走各的门。',
     'notes': '回答“为什么不用 JWT”是这一页的核心；再讲两套 Cookie 的意义。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': 'CSRF 与鉴权中间件',
     'subtitle': '一个防伪造请求，一个确认“你是谁、你能不能做”',
     'draw': draw_middleware,
     'notes': '左边双提交校验，右边从会话取用户；区分认证与授权。'},
    {'kind': 'custom', 'act_label': '第四幕 · 后端', 'title': '路由 → 服务分层',
     'subtitle': 'routes 只做参数与响应，service 才写业务规则与 SQL',
     'draw': draw_layering,
     'notes': '以登录为例，左边是路由，右边是 service；强调 SQL 只出现在 service/db。'},
]
