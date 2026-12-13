import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide 40
def draw_admin_state(slide, spec):
    def state(x, y, title, body, fill=T.PANEL, color=T.DARK_BLUE, w=2.5):
        H.add_round_rect(slide, x, y, w, 1.0, fill=fill, line=T.BORDER, radius=0.08)
        H.add_text(slide, x + 0.12, y + 0.12, w - 0.24, 0.28, title, 12.5, color, bold=True,
                   align=PP_ALIGN.CENTER)
        H.add_text(slide, x + 0.12, y + 0.5, w - 0.24, 0.4, body, 9.2, T.BODY,
                   align=PP_ALIGN.CENTER)
    state(0.6, 2.9, '登录页', '账号 + 密码')
    state(3.7, 1.55, 'setup_required', '强制改密\n+ 绑定 TOTP', fill=T.WARN)
    state(3.7, 4.15, 'totp_required', '再输入\n动态码', fill=T.WARN)
    state(7.1, 2.9, 'active', '可进入工作台', fill=T.INFO)
    state(0.6, 5.35, 'recovery_reset', '恢复码验证\n后重新绑定', fill=T.WARN)
    H.add_arrow(slide, 3.1, 3.2, 3.7, 2.1, color=T.MID_BLUE, width=1.6)
    H.add_text(slide, 2.75, 2.45, 1.3, 0.25, '首次 / 默认密码', 8.8, T.MUTED)
    H.add_arrow(slide, 3.1, 3.6, 3.7, 4.55, color=T.MID_BLUE, width=1.6)
    H.add_text(slide, 2.8, 4.15, 0.9, 0.25, '日常', 8.8, T.MUTED)
    H.add_arrow(slide, 6.2, 2.05, 7.1, 3.05, color=T.BLUE, width=1.6)
    H.add_text(slide, 6.0, 2.3, 1.3, 0.25, '改密 + 动态码', 8.8, T.MUTED)
    H.add_arrow(slide, 6.2, 4.65, 7.1, 3.75, color=T.BLUE, width=1.6)
    H.add_text(slide, 6.0, 4.4, 1.3, 0.25, '动态码通过', 8.8, T.MUTED)
    H.add_arrow(slide, 3.1, 5.55, 3.7, 2.55, color=T.DANGER, width=1.4,
                dash=MSO_LINE_DASH_STYLE.DASH)
    H.add_text(slide, 3.15, 4.55, 0.9, 0.25, '恢复码', 8.8, T.DANGER)
    H.add_arrow(slide, 7.1, 3.4, 3.1, 3.4, color=T.MUTED, width=1.2,
                dash=MSO_LINE_DASH_STYLE.DASH)
    H.add_text(slide, 4.3, 3.1, 1.5, 0.25, '退出 / 过期', 8.8, T.MUTED)
    H.add_text(slide, 10.0, 1.9, 2.9, 3.2,
               '三个关键点\n\n① 默认密码只用于首次\n\n② 改密与 TOTP 绑定\n   在同一个事务里\n\n③ 恢复码 8 个，\n   每个只能用一次',
               10.5, T.BODY, spacing=1.3)
    _takeaway(slide, '高价值账号不是“多几个页面”，而是多几道门：密码、改密、TOTP、恢复码。')


# ---------------------------------------------------------------- slide 41
def draw_totp(slide, spec):
    totp_code = '''const secret = decryptSecret(
  admin.totp_secret_encrypted);
if (!verifyTotp(code, secret)) {
  throw errors.adminTotpInvalid();
}
const step = currentTotpStep();
if (admin.last_totp_step != null
    && Number(admin.last_totp_step) >= step) {
  throw errors.adminTotpInvalid();  // 防重放
}
await query(
  'UPDATE admin_users SET last_totp_step = ? WHERE id = ?',
  [step, admin.id]);'''
    H.add_text(slide, 0.6, 1.75, 6.2, 0.3, 'TOTP：密钥加密 + 防重放', 14.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.2, 2.9, totp_code, (1, 4, 7, 8), (),
                     'server/src/modules/admin-auth/service.js:78-93（简化示意）')
    H.add_round_rect(slide, 7.1, 1.8, 5.4, 3.2, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 7.35, 1.95, 4.9, 0.3, '恢复码：只存哈希，用一次作废', 13.0, T.DARK_BLUE, bold=True)
    recovery_code = '''const codes = generateRecoveryCodes(8);
for (const code of codes) {
  await connection.execute(
    'INSERT INTO admin_recovery_codes ...',
    [hashRecoveryCode(code)]);
}'''
    H.add_code_block(slide, 7.35, 2.45, 4.9, 1.7, recovery_code, (1, 3), (),
                     'server/src/modules/admin-auth/service.js:95-145（简化示意）')
    H.add_bullets(slide, 7.37, 4.35, 4.85, 1.2, [
        'TOTP 密钥用 AES 加密后入库，数据库泄露也不能直接生成动态码。',
        '恢复码只在绑定成功时展示一次；之后只存哈希。',
    ], size=10.2)
    H.add_bullets(slide, 0.62, 5.3, 11.8, 0.9, [
        'TOTP 是“密码之外的第二把钥匙”；恢复码是“钥匙丢了之后的备用门”。',
        '同一时间步长的动态码只能成功一次，防止被截获后重放。',
    ], size=10.6)
    _takeaway(slide, '登录安全的目标不是“更麻烦”，而是让一次泄露不足以接管账号。')


# ---------------------------------------------------------------- verification methods
def draw_verification(slide, spec):
    rows = [
        ['方式', '证明什么', '优点', '缺点', '实现要点'],
        ['图形 / 识图验证码', '你是人（弱）', '便宜、无隐私、挡简单脚本', '无障碍差、可被打码、体验摩擦',
         '服务端生成挑战，答案存会话，2 分钟一次性'],
        ['短信验证码', '控制手机号', '熟悉、较强、可实名', '有成本、SIM 交换、延迟、短信轰炸',
         '6 位码哈希入库，5 分钟过期，限次限频'],
        ['邮箱验证码', '控制邮箱', '免费、全球可用、无需手机', '邮箱被攻破即失守、易进垃圾箱',
         '一次性 token 哈希，绑定会话，限频'],
        ['TOTP', '持有绑定设备', '离线、免费、30 秒轮换', '绑定麻烦、时钟漂移、密钥泄露',
         '密钥加密、时间步长、防重放、恢复码'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 3.0, rows,
                [1.55, 1.85, 2.6, 2.75, 3.35], font_size=8.6)
    H.add_round_rect(slide, 0.55, 5.0, 6.1, 1.3, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.75, 5.1, 5.7, 0.28, '共同实现四件事', 12.0, T.DARK_BLUE, bold=True)
    for idx, label in enumerate(['① 生成', '② 存哈希', '③ 限时限次', '④ 用后作废']):
        H.add_pill(slide, 0.75 + idx * 1.48, 5.46, 1.38, 0.3, label, fill=T.BLUE, size=8.8)
    H.add_text(slide, 0.75, 5.86, 5.7, 0.35,
               '短信 / 邮箱另加：供应商、模板、发送限频与防轰炸。',
               9.0, T.BODY)
    H.add_round_rect(slide, 6.85, 5.0, 5.65, 1.3, fill=T.INFO, line=None, radius=0.04)
    H.add_text(slide, 7.05, 5.1, 5.25, 0.28, '怎么选', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.05, 5.44, 5.2, 0.8, [
        '注册 / 登录防刷 → 图形验证码',
        '找回密码 / 敏感操作 → 短信或邮箱',
        '管理员 / 高价值账号 → TOTP 或 Passkey',
    ], size=8.9, gap=0.02)
    _takeaway(slide, '验证码证明“你持有什么”，2FA 要求“至少两件”；没有全胜方案，只有与风险匹配的组合。')


# ---------------------------------------------------------------- other login methods
def draw_other_logins(slide, spec):
    rows = [
        ['方式', '原理', '优点', '缺点 / 风险', '适用'],
        ['Passkey / WebAuthn', '设备生成公私钥，私钥不出设备，生物识别解锁',
         '抗钓鱼、无密码、体验好', '兼容性、换机恢复、设备丢失', '管理员 / 高价值'],
        ['扫码登录', '已登录手机确认，PC 轮询或长连接换取会话',
         '免输密码、体验好', '钓鱼二维码、手机丢失、轮询复杂度', '校园 PC 端'],
        ['OAuth 2.0 / OIDC', '第三方身份提供商认证，回调换取身份',
         '免维护密码、社交登录', '依赖第三方、账号绑定、回调配置', '面向公众'],
        ['Magic Link', '邮箱一次性链接，点击即登录',
         '无密码、实现简单', '邮箱失守即账号失守、链接泄露', '低频 / 内部工具'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 2.75, rows,
                [2.0, 3.3, 2.9, 2.5, 1.4], font_size=8.7)
    H.add_round_rect(slide, 0.55, 4.85, 6.1, 1.45, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.75, 4.95, 5.7, 0.28, '落地顺序', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.75, 5.3, 5.7, 0.95, [
        '① 先把密码 + 限流 + 会话安全做扎实',
        '② 管理员加 TOTP；条件允许上 Passkey',
        '③ 普通用户按成本选短信 / 邮箱，不一次上全套',
    ], size=9.2, gap=0.02)
    H.add_round_rect(slide, 6.85, 4.85, 5.65, 1.45, fill=T.INFO, line=None, radius=0.04)
    H.add_text(slide, 7.05, 4.95, 5.25, 0.28, '三个坑', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.05, 5.3, 5.2, 0.95, [
        '自己发明加密或验证码算法',
        '把“生物识别通过”当成服务端认证',
        '第三方回调不校验 state / redirect_uri',
    ], size=9.2, gap=0.02)
    _takeaway(slide, '登录方式从“你知道什么”走向“你持有什么”；每加一种方式，就多一个信任边界。')


# ---------------------------------------------------------------- slide 42
def draw_sessions_security(slide, spec):
    rows = [
        ['', '用户会话', '管理员会话'],
        ['Cookie 名', 'campus_sid', 'campus_admin_sid'],
        ['存储表', 'user_sessions', 'admin_sessions'],
        ['过期', '7 天（记住我）/ 浏览器会话', '30 分钟无操作'],
        ['额外字段', 'userId', 'adminId、currentSchoolId、stage'],
    ]
    H.add_table(slide, 0.55, 1.85, 7.4, 2.9, rows, [1.8, 2.8, 2.8], font_size=10.0)
    H.add_round_rect(slide, 8.25, 1.8, 4.25, 2.95, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 8.5, 1.95, 3.8, 0.3, '安全清单', 14.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.5, 2.4, 3.75, 2.2, [
        'CSRF 双提交：写请求必须带请求头令牌',
        '登录 / 注册 / 上传分别限流',
        '管理员关键操作写 audit_logs',
        '文件下载必须鉴权，走 /__files',
        '跨校访问统一返回 404',
    ], size=10.2, gap=0.06)
    H.add_text(slide, 0.55, 5.0, 7.4, 0.7,
               '用户会话与管理会话使用不同 Cookie、不同 Store、不同密钥；\n'
               '拿到用户 Cookie 不能访问 /api/admin。',
               10.8, T.BODY, spacing=1.25)
    H.add_text(slide, 8.25, 5.0, 4.25, 0.9,
               '代码：server/src/middleware/session.js:36-50\n'
               'server/src/middleware/auth.js:53-64',
               8.8, T.MUTED, font=T.MONO, spacing=1.2)
    _takeaway(slide, '登录成功只是开始；两套会话从 Cookie 名就分开，安全清单里的每一条都在前面的链路里出现过。')


# ---------------------------------------------------------------- slide 43
def draw_isolation_case(slide, spec):
    code = '''const exam = await queryOne(
  `${EXAM_SELECT}
   WHERE e.id = ? AND e.school_id = ?`,
  [req.params.id, req.user.school_id]
);
if (!exam) throw errors.notFound();'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '服务端：id 必须和 school_id 一起查', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.35, 6.0, 2.0, code, (3, 5), (),
                     'server/src/modules/exams/routes.js:117-124（简化示意）')
    H.add_text(slide, 0.6, 4.55, 6.0, 1.5,
               'school_id 来自 req.user（会话里查出来的用户），\n'
               '不是 URL 参数，也不是前端传的 schoolId。',
               11.5, T.BODY, spacing=1.3)
    steps = [
        ('①', '管理员 A（学校 1）拿到学校 2 的真题 id'),
        ('②', '请求 /api/admin/exams/:id'),
        ('③', 'SQL：WHERE id = ? AND school_id = 1'),
        ('④', '0 行 → 404，不暴露资源是否存在'),
        ('⑤', '审计日志记录这次操作与管理员'),
    ]
    y = 1.95
    for num, text in steps:
        H.add_pill(slide, 7.0, y, 0.36, 0.26, num, fill=T.DARK_BLUE, size=9.0)
        H.add_text(slide, 7.5, y - 0.02, 4.9, 0.4, text, 10.8, T.TEXT)
        y += 0.7
    _takeaway(slide, '认证不等于授权：跨校访问返回 404，而不是 403。')


# ---------------------------------------------------------------- slide 45
def draw_test_pyramid(slide, spec):
    layers = [
        ('浏览器冒烟', '16 页 · 用户端 7 + 管理端 9', '页面能打开、控制台无报错', 3.0, T.BLUE),
        ('集成测试', '7 个用例 · supertest + 真实 MySQL', '注册→审核→登录、TOTP、隔离', 4.0, T.MID_BLUE),
        ('单元测试', '10 个用例 · node:test', '密码、TOTP、分页、加密', 5.0, T.DARK_BLUE),
    ]
    y = 1.85
    for title, count, what, width, color in layers:
        x = 0.6 + (5.0 - width) / 2
        H.add_round_rect(slide, x, y, width, 1.15, fill=color, line=None, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.15, width - 0.3, 0.28, title, 13.0, T.WHITE, bold=True,
                   align=PP_ALIGN.CENTER)
        H.add_text(slide, x + 0.15, y + 0.52, width - 0.3, 0.5, f'{count}\n{what}', 9.2,
                   T.HEADER_SUB, align=PP_ALIGN.CENTER, spacing=1.15)
        y += 1.25
    code = '''# 一条命令跑单元 + 集成
npm --prefix server test

# tests 17
# pass 17
# fail 0'''
    H.add_code_block(slide, 6.2, 1.9, 5.9, 2.4, code, (), (),
                     'server/package.json')
    H.add_bullets(slide, 6.25, 4.55, 5.8, 1.5, [
        '测试库独立：campus2_test，每次 before 重置。',
        '集成测试走真实 HTTP 与真实 MySQL，不 mock。',
        '浏览器冒烟用 puppeteer-core 检查 16 页。',
    ], size=10.6)
    _takeaway(slide, '测试不是为了数字好看，而是把“我觉得能用”变成“我验证过”。')


# ---------------------------------------------------------------- 单元测试
def draw_unit_test(slide, spec):
    code = '''import test from 'node:test';
import assert from 'node:assert/strict';
import { sha256Hex } from '../../src/utils/crypto.js';

test('sha256Hex is deterministic', () => {
  const a = sha256Hex('abc');
  const b = sha256Hex('abc');
  assert.equal(a, b);
  assert.equal(a.length, 64);
  assert.notEqual(a, sha256Hex('abd'));
});'''
    H.add_code_block(slide, 0.55, 1.8, 7.1, 3.0, code, (4, 7, 8, 9))

    H.add_bullets(slide, 7.85, 1.8, 4.9, 3.4, [
        '测什么：纯函数、校验规则、分页、密码哈希、TOTP、加解密',
        '不测什么：数据库、HTTP、DOM、第三方服务',
        '运行：npm --prefix server run test:unit',
        'VS Code：JavaScript Debug Terminal 跑同一命令，断点停在 assert 前',
        '失败先看 expected / actual 与行号',
    ], size=9.2, gap=0.08)

    H.add_round_rect(slide, 0.55, 5.05, 7.1, 1.15, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 5.18, 6.7, 0.25, '本仓库的单元测试', 11.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.75, 5.5, 6.7, 0.55,
               'crypto / pagination / password / totp，共 10 个用例；纯函数，无 DB / HTTP / DOM。',
               9.2, T.BODY, spacing=1.2)

    cmd = '''npm --prefix server run test:unit
# tests 10
# pass 10'''
    H.add_code_block(slide, 7.85, 5.05, 4.9, 1.2, cmd, ())
    _takeaway(slide, '单元测试只测一个函数：AAA——准备输入、调用、断言；快、稳、失败点明确。')


# ---------------------------------------------------------------- 集成测试环境
def draw_integration_test(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 4.5, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.6, 0.28, '测试环境怎么模拟', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.4, 5.55, 3.7, [
        'NODE_ENV=test、DB_NAME=campus2_test',
        'RATE_LIMIT_DISABLED=1、USE_X_ACCEL=false',
        'UPLOAD_DIR=./test/uploads',
        '--test-concurrency=1：避免并行测试互相清库',
        '不监听端口：supertest(app) 直接进 Express',
        'before：resetDatabase → DROP → 001 + 002 → 建上传目录',
        '数据：seedAdmin / createUser / createExamForSchool',
        'Cookie：request.agent(app)；写请求先 getCsrf',
    ], size=9.0, gap=0.06)

    H.add_text(slide, 6.85, 1.72, 5.95, 0.25, '集成测试怎么写', 11.5, T.DARK_BLUE, bold=True)
    code = '''import test, { before, after } from 'node:test';
import request from 'supertest';
import app from '../../src/app.js';

before(async () => {
  await resetDatabase();
  await seedAdmin();
});

test('登录成功', async () => {
  const agent = request.agent(app);
  const csrf = await getCsrf(agent);
  const res = await agent
    .post('/api/auth/login')
    .set('X-CSRF-Token', csrf)
    .send({ account, password });
  assert.equal(res.status, 200);
});'''
    H.add_code_block(slide, 6.85, 2.0, 5.95, 3.35, code, (6, 9, 11, 14))

    cmd = '''npm --prefix server run test:integration
npm --prefix server test   # 单元 + 集成'''
    H.add_code_block(slide, 6.85, 5.5, 5.95, 0.85, cmd, ())
    _takeaway(slide, '集成测试 = 真实 HTTP + 真实 MySQL：独立测试库、串行执行、每次从空库开始。')


# ---------------------------------------------------------------- 前端测试
def draw_frontend_test(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 4.5, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.6, 0.28, 'Chrome 手工验收', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.4, 5.55, 3.7, [
        '清 Cookie 复现未登录 → 401 → 跳登录',
        'Application 看 campus_sid（HttpOnly / SameSite）',
        'Network 看 Set-Cookie、X-CSRF-Token、/api/home',
        'Disable cache；手机模式；Console 无红错',
        '上传看进度条；下载看 X-Accel-Redirect',
        '清单：用户端 7 页 + 管理端 9 页',
    ], size=9.2, gap=0.08)

    H.add_text(slide, 6.85, 1.72, 5.95, 0.25, '自动冒烟：puppeteer-core + 系统 Chrome', 11.5,
               T.DARK_BLUE, bold=True)
    code = '''const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/...',
  headless: true,
  defaultViewport: { width: 1440, height: 1000 }
});
page.on('pageerror', e => failures.push(...));
page.on('requestfailed', r => failures.push(...));
page.on('console', m => {
  if (m.type() === 'error') consoleErrors.push(...);
});
await page.goto(`${base}/login.html`);'''
    H.add_code_block(slide, 6.85, 2.0, 5.95, 2.45, code, (5, 6, 7, 8))

    H.add_bullets(slide, 6.87, 4.65, 5.9, 1.6, [
        '前提：MySQL / Node / Nginx 已启动',
        '自动登录学生 + 管理员（TOTP 从库里取密钥）',
        '16 页逐页等待关键选择器，截图 /tmp/campus2-*.png',
        'pageerror / requestfailed / console error → exit 1',
    ], size=8.8, gap=0.03)
    _takeaway(slide, '前端测试的重点不是像素，而是真实浏览器里的请求、会话与渲染闭环。')


# ---------------------------------------------------------------- slide 46
def draw_test_case(slide, spec):
    code = '''const registered = await registerUser(userAgent, userCsrf);
assert.equal(registered.status, 201);
assert.equal(registered.body.data.status, 'pending');

const pendingLogin = await loginUser(userAgent, userCsrf, 'alice@...');
assert.equal(pendingLogin.status, 403);
assert.equal(pendingLogin.body.error.code, 'USER_PENDING');

const registrations = await adminAgent.get(
  '/api/admin/registrations?status=pending');
const registrationId = registrations.body.data[0].id;
const approved = await adminAgent.post(
  `/api/admin/registrations/${registrationId}/approve`)
  .set('X-CSRF-Token', adminCsrf);
assert.equal(approved.status, 204);

const login = await loginUser(userAgent, userCsrf, 'alice@...');
assert.equal(login.status, 200);
const home = await userAgent.get('/api/home');
assert.equal(home.status, 200);'''
    H.add_text(slide, 0.6, 1.72, 7.5, 0.3, '一个用例走完：注册 → 审核 → 登录', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.35, 7.6, 3.8, code, (2, 6, 12, 15), (),
                     'server/test/integration/auth.test.js:30-63（简化示意）')
    steps = [
        ('1', '注册', '201 + pending'),
        ('2', '未审核登录', '403 USER_PENDING'),
        ('3', '管理员审核', '204'),
        ('4', '再登录', '200'),
        ('5', '访问首页', '200'),
    ]
    y = 2.25
    for num, title, result in steps:
        H.add_pill(slide, 8.6, y, 0.34, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, 9.05, y - 0.02, 1.5, 0.26, title, 11.0, T.TEXT, bold=True)
        H.add_text(slide, 10.55, y - 0.02, 2.2, 0.26, result, 9.5, T.MUTED)
        y += 0.55
    H.add_text(slide, 8.6, 5.2, 4.2, 0.8,
               '断言的是“状态码 + 关键字段”，\n不是整段 JSON。',
               10.5, T.BODY, spacing=1.2)
    _takeaway(slide, '好的集成测试就是一份可执行的验收清单。')


# ---------------------------------------------------------------- slide 47
def draw_test_helpers(slide, spec):
    reset_code = '''await connection.query('SET FOREIGN_KEY_CHECKS = 0');
for (const table of TABLES) {
  await connection.query(
    `DROP TABLE IF EXISTS ${table}`);
}
await connection.query(schema);
await connection.query(seed);'''
    csrf_code = '''export async function getCsrf(agent) {
  const response = await agent.get('/api/csrf');
  return response.body.data.csrfToken;
}'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '每次测试前：重置数据库', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.0, 2.1, reset_code, (1, 4, 5), (),
                     'server/test/integration/helpers.js:26-58（简化示意）')
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, '每个写请求：先取 CSRF', 13.5, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 6.9, 2.2, 5.5, 1.2, csrf_code, (1, 3), (),
                     'server/test/integration/helpers.js:114-118（简化示意）')
    H.add_bullets(slide, 0.62, 4.6, 11.8, 1.5, [
        '失败先看 expected / actual，再看请求的状态码与 error.code。',
        '测试库与开发库分离：DB_NAME=campus2_test，绝不连生产。',
        '不测像素级样式与第三方服务；那些靠浏览器冒烟与人工验收。',
    ], size=10.8)
    _takeaway(slide, '测试环境要可重复：每次从空库开始，结果才不会“今天过、明天挂”。')


# ---------------------------------------------------------------- slide 49
def draw_release(slide, spec):
    steps = [
        ('1', 'release.sh', '打包 web/ server/ deploy/ docs/'),
        ('2', 'tar.gz + sha256', '排除 .env / node_modules / uploads'),
        ('3', '上传服务器', 'scp 到 releases/'),
        ('4', '解压 + 切换', 'current 软链指向新版本'),
        ('5', 'npm ci --omit=dev', '只装生产依赖'),
        ('6', 'migrate', '执行 SQL 迁移'),
        ('7', 'systemctl restart', '重启 campus-api'),
        ('8', 'healthcheck.sh', '静态页 + /api/health'),
    ]
    for idx, (num, title, desc) in enumerate(steps):
        col, row = idx % 4, idx // 4
        x = 0.55 + col * 3.0
        y = 1.9 + row * 1.9
        H.add_round_rect(slide, x, y, 2.75, 1.35, fill=T.PANEL, line=T.BORDER, radius=0.06)
        H.add_pill(slide, x + 0.12, y + 0.12, 0.38, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, x + 0.58, y + 0.12, 2.0, 0.3, title, 11.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.12, y + 0.62, 2.5, 0.55, desc, 9.2, T.BODY)
        if col < 3:
            H.add_arrow(slide, x + 2.76, y + 0.68, x + 2.98, y + 0.68, color=T.MUTED, width=1.2)
    H.add_arrow(slide, 11.5, 3.25, 0.9, 3.25, color=T.MUTED, width=0.8,
                dash=MSO_LINE_DASH_STYLE.DASH)
    H.add_text(slide, 0.55, 5.7, 7.4, 0.5,
               '发布包里没有：.env、node_modules、上传文件、测试上传目录。',
               11.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 8.0, 5.7, 4.4, 0.5,
               '代码：deploy/scripts/release.sh',
               9.5, T.MUTED, font=T.MONO)
    _takeaway(slide, '发布是一条可回滚的流水线：打包、上传、迁移、重启、健康检查。')


# ---------------------------------------------------------------- slide 51
def draw_ops(slide, spec):
    cards = [
        ('systemd', '开机自启 + 异常重启', 'systemctl enable --now campus-api\nRestart=always / RestartSec=3'),
        ('健康检查', '静态页 + API + 数据库', 'curl -fsS /api/health\n返回 status=ok, db=ok'),
        ('备份', 'MySQL + uploads 一起备', 'mysqldump --single-transaction\ntar uploads/'),
        ('验收', '10 项清单逐条过', '跨校 404 / CSRF 403\n上传→审核→下载'),
    ]
    for idx, (title, body, cmd) in enumerate(cards):
        x = 0.55 + (idx % 2) * 6.05
        y = 1.85 + (idx // 2) * 2.0
        H.add_round_rect(slide, x, y, 5.8, 1.75, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.2, y + 0.15, 5.4, 0.3, title, 14.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.2, y + 0.55, 5.4, 0.3, body, 10.5, T.BODY)
        H.add_text(slide, x + 0.2, y + 1.0, 5.4, 0.6, cmd, 9.2, T.TEXT, font=T.MONO, spacing=1.2)
    H.add_text(slide, 0.55, 5.9, 11.9, 0.4,
               '验收清单在 docs/校园2.0-部署与发布方案.md 第 13 节；发布前逐条勾选。',
               11.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '能跑在你电脑上不算发布；别人能安全访问、出问题能恢复，才算。')


# ---------------------------------------------------------------- 部署脚本
def draw_deploy_scripts(slide, spec):
    cards = [
        ('release.sh', './deploy/scripts/release.sh [version]', [
            '打包 web/ server/ deploy/ docs/ README.md',
            '排除 node_modules、.env、uploads、test/uploads',
            '输出 dist/campus2.0-<version>.tar.gz + sha256',
            '场景：发版前生成可回滚的发布物',
        ]),
        ('healthcheck.sh', './deploy/scripts/healthcheck.sh [base]', [
            '默认 http://127.0.0.1:8088',
            'GET /api/health（内部 SELECT 1，验证 DB）',
            'GET /login.html 并打印 HTTP 状态码',
            '场景：部署后、重启后、巡检；失败退出非 0',
        ]),
        ('backup.sh', './deploy/scripts/backup.sh', [
            '读 .env 的 DB_* 与 UPLOAD_DIR',
            'mysqldump --single-transaction → gzip',
            'uploads 打 tar.gz → backups/',
            '场景：每日 cron、发版前、迁移前；必须演练恢复',
        ]),
    ]
    for idx, (title, cmd, items) in enumerate(cards):
        x = 0.55 + idx * 4.05
        H.add_round_rect(slide, x, 1.8, 3.85, 4.6, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, 1.95, 3.5, 0.28, title, 14.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 2.35, 3.55, 0.24, cmd, 8.4, T.TEXT, font=T.MONO, bold=True)
        H.add_bullets(slide, x + 0.2, 2.8, 3.45, 3.3, items, size=9.0, gap=0.08)
    _takeaway(slide, '发版顺序：backup → release → 上传/切换 → migrate → restart → healthcheck。')


# ---------------------------------------------------------------- 数据备份
def draw_backup(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 4.3, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.93, 5.6, 0.28, '开发环境（macOS）', 12.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.77, 2.32, 5.55, 0.5,
               '根目录：应用仓库根；配置：server/.env；备份：../local/backups',
               9.0, T.BODY, spacing=1.2)
    dev_cmd = '''cd /Users/zhengxueming/work/campus2.0/app
CAMPUS_ROOT="$PWD" \\
ENV_FILE="$PWD/server/.env" \\
BACKUP_DIR="../local/backups" \\
./deploy/scripts/backup.sh'''
    H.add_code_block(slide, 0.75, 2.9, 5.6, 1.65, dev_cmd, (2, 3, 4))
    H.add_bullets(slide, 0.77, 4.7, 5.55, 1.25, [
        '产物：../local/backups/mysql-*.sql.gz + uploads-*.tar.gz',
        '不传变量会默认 /srv/campus2.0，本机 source 失败',
        'UPLOAD_DIR=../../local/shared/uploads 指向仓库外',
    ], size=8.8, gap=0.04)

    H.add_round_rect(slide, 6.85, 1.8, 5.9, 4.3, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.05, 1.93, 5.5, 0.28, '生产环境（Linux）', 12.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 7.07, 2.32, 5.45, 0.5,
               '根目录：/srv/campus2.0；配置：根目录 .env；MySQL：本机 :3306',
               9.0, T.BODY, spacing=1.2)
    prod_cmd = '''CAMPUS_ROOT=/srv/campus2.0 \\
/srv/campus2.0/current/deploy/scripts/backup.sh'''
    H.add_code_block(slide, 7.05, 2.9, 5.45, 0.85, prod_cmd, ())
    cron = '''30 2 * * * CAMPUS_ROOT=/srv/campus2.0 \\
  /srv/campus2.0/current/deploy/scripts/backup.sh \\
  >> /srv/campus2.0/logs/backup.log 2>&1'''
    H.add_code_block(slide, 7.05, 3.95, 5.45, 1.0, cron, ())
    H.add_bullets(slide, 7.07, 5.1, 5.45, 0.9, [
        '产物：/srv/campus2.0/backups/，权限仅 campus2 可读',
        '每日 02:30 cron；异地副本建议加密',
        '发布/迁移前手动再备一次；必须演练恢复',
    ], size=8.6, gap=0.03)

    H.add_text(slide, 0.55, 6.18, 11.95, 0.25,
               '恢复：gunzip -c mysql-*.sql.gz | mysql ...；tar -xzf uploads-*.tar.gz -C ...；先在临时库验证。',
               9.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '数据库 + uploads 一起备；开发用 server/.env，生产用根目录 .env；备份后必须演练恢复。')


# ---------------------------------------------------------------- systemd unit
def draw_systemd_unit(slide, spec):
    unit = '''[Unit]
Description=Campus 2.0 Express API
After=network.target mysql.service
Wants=mysql.service

[Service]
Type=simple
User=campus2
Group=campus2
WorkingDirectory=/srv/campus2.0/current/server
EnvironmentFile=/srv/campus2.0/.env
ExecStart=/usr/bin/node src/server.js
Restart=always
RestartSec=3
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=full
ProtectHome=true
ReadWritePaths=/srv/campus2.0/shared/uploads /srv/campus2.0/logs

[Install]
WantedBy=multi-user.target'''
    H.add_code_block(slide, 0.55, 1.8, 6.7, 4.9, unit,
                     (3, 4, 6, 9, 10, 11, 12, 18, 21))

    H.add_bullets(slide, 7.5, 1.8, 5.25, 2.5, [
        '[Unit] After/Wants：网络与 MySQL 先就绪',
        'Type=simple：Node 前台，systemd 跟踪主 PID',
        'User/Group：campus2 最小权限，不用 root',
        'WorkingDirectory：current/server，相对路径稳定',
        'EnvironmentFile：.env 在发布目录外，发版不覆盖',
        'ExecStart：绝对路径 node，不经 npm（信号/退出码）',
        'Restart=always + 3s：崩溃自动拉起',
        '沙箱：NoNewPrivileges / PrivateTmp / ProtectSystem / ReadWritePaths',
        '[Install] WantedBy：开机自启',
    ], size=8.6, gap=0.03)

    H.add_text(slide, 7.5, 4.45, 5.25, 0.25, '安装与查看', 11.0, T.DARK_BLUE, bold=True)
    cmds = '''sudo cp deploy/systemd/campus-api.service \\
  /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now campus-api
systemctl status campus-api
journalctl -u campus-api -f'''
    H.add_code_block(slide, 7.5, 4.73, 5.25, 1.6, cmds, (3, 4))
    _takeaway(slide, 'systemd 直接托管 node：环境在发布目录外，重启自动拉起，写路径被限制在 uploads 与 logs。')


# ---------------------------------------------------------------- 运行期日志
def draw_runtime_logs(slide, spec):
    rows = [
        ['层', '记录什么', '去哪看', '关键参数'],
        ['Nginx access', '方法、URL、状态、耗时、大小', '本地 /tmp/campus2-nginx-access.log；生产 /var/log/nginx/access.log', 'log_format 加 $request_time、$upstream_response_time'],
        ['Nginx error', '上游连接失败、超时、配置错误', '/tmp/campus2-nginx-error.log；生产 /var/log/nginx/error.log', 'error_log ... warn;'],
        ['Node 请求', 'METHOD URL status ms req=id actor', '终端 / journalctl -u campus-api', '跳过 /api/health'],
        ['Node 异常', '[req.id] unhandled error + 堆栈', '同上；响应里带 requestId', 'errorHandler 统一出口'],
        ['MySQL 慢查询', '慢 SQL、未走索引的 SQL', 'slow log / performance_schema', 'slow_query_log=1、long_query_time=1'],
        ['审计', '管理端关键操作', 'audit_logs 表', '不记录密码 / TOTP / 恢复码'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.3, rows, [1.5, 3.3, 3.8, 3.5], font_size=8.6)
    H.add_text(slide, 0.55, 6.18, 11.95, 0.25,
               '排查顺序：Nginx 时间 → Node req.id → MySQL 慢日志；先定位层，再看细节。',
               10.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '日志不是越多越好：每一层记下“谁、多久、结果如何”，再用 req.id 串起来。')


# ---------------------------------------------------------------- 链路跟踪
def draw_trace(slide, spec):
    steps = [
        ('1', 'Nginx：先看时间花在哪', '对比 $request_time 与 $upstream_response_time：都高说明上游慢；只有 request 高看网络/静态。'),
        ('2', 'Node：用 req.id 找同一次请求', '响应头 X-Request-Id；日志 METHOD URL status ms req=id actor。'),
        ('3', '路由/服务：缩小到哪一步', 'SQL 前后计时、断点、或临时日志；确认是查询、事务还是外部调用。'),
        ('4', 'MySQL：找具体 SQL', 'slow log / performance_schema 按耗时排序；EXPLAIN 看执行计划。'),
    ]
    y = 1.8
    for num, title, desc in steps:
        H.add_round_rect(slide, 0.55, y, 6.0, 0.92, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, 0.68, y + 0.12, 0.38, 0.24, num, fill=T.BLUE, size=8.2)
        H.add_text(slide, 1.18, y + 0.07, 5.1, 0.24, title, 10.3, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.18, y + 0.36, 5.1, 0.5, desc, 8.4, T.BODY, spacing=1.12)
        y += 1.02

    H.add_text(slide, 6.85, 1.72, 5.95, 0.25, 'Nginx：把 req.id 与耗时写进访问日志', 11.0,
               T.DARK_BLUE, bold=True)
    nginx_code = '''log_format trace '$request_id $request_method $uri '
  '$status $request_time $upstream_response_time '
  '$upstream_status';
access_log /var/log/nginx/access.log trace;

proxy_set_header X-Request-Id $request_id;'''
    H.add_code_block(slide, 6.85, 2.0, 5.95, 1.75, nginx_code, (2, 3, 6))

    H.add_text(slide, 6.85, 3.95, 5.95, 0.25, 'Node：沿用上游 id，响应头带回去', 11.0,
               T.DARK_BLUE, bold=True)
    node_code = '''req.id = req.get('x-request-id') || crypto.randomUUID();
res.setHeader('X-Request-Id', req.id);
console.log(`${method} ${url} ${status} ${ms}ms req=${req.id}`);'''
    H.add_code_block(slide, 6.85, 4.23, 5.95, 1.15, node_code, (1, 2, 3))

    H.add_text(slide, 6.85, 5.5, 5.95, 0.7,
               '没有 APM 也能排：同一 id 从 Nginx 查到 Node，再查到 MySQL；\n'
               '需要全链路时再引入 OpenTelemetry / Jaeger。',
               9.0, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, '慢请求定位靠“时间片 + req.id”：先看 Nginx 的 request/upstream 时间，再逐层下钻。')


# ---------------------------------------------------------------- 慢查询
def draw_slow_query(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 4.45, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 5.6, 0.28, '定位慢查询', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.38, 5.55, 2.0, [
        'SHOW FULL PROCESSLIST：正在跑什么、有没有锁等待',
        'slow_query_log=1、long_query_time=1：记录慢 SQL',
        'performance_schema 按 SUM_TIMER_WAIT 排序找 Top SQL',
        'EXPLAIN / EXPLAIN ANALYZE：看 type、key、rows、Extra',
        'SHOW ENGINE INNODB STATUS：看事务与锁',
    ], size=9.0, gap=0.05)
    sql = '''SET GLOBAL slow_query_log = 'ON';
SET GLOBAL long_query_time = 1;
EXPLAIN ANALYZE SELECT ...;'''
    H.add_code_block(slide, 0.75, 4.55, 5.6, 1.35, sql, (1, 2, 3))

    H.add_round_rect(slide, 6.85, 1.8, 5.9, 4.45, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.05, 1.95, 5.5, 0.28, '优化手段', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.07, 2.38, 5.45, 2.0, [
        '复合索引：等值列在前，排序列在后',
        '覆盖索引：把查询列放进索引，减少回表',
        '避免函数/隐式转换让索引失效；LIKE %x 不走索引',
        '深分页改游标：WHERE created_at,id < 上一页',
        '热点短 TTL 缓存；计数冗余/汇总表；短事务',
    ], size=9.0, gap=0.05)
    index_sql = '''ALTER TABLE exams ADD INDEX
  idx_exams_school_status_created
  (school_id, status, created_at, id);'''
    H.add_code_block(slide, 7.05, 4.55, 5.45, 1.35, index_sql, (1, 2, 3))
    _takeaway(slide, '慢查询三步：先找到 SQL，再看执行计划，最后用索引/改写/缓存解决；索引不是越多越好。')


# ---------------------------------------------------------------- 环境差异：Nginx
def draw_env_nginx(slide, spec):
    rows = [
        ['维度', '开发（localhost:8088）', '生产（HTTPS 443）', '为什么'],
        ['协议与端口', 'HTTP :8088，无证书', '80 → 301 → 443，TLS + HSTS', '本地免证书；生产必须加密'],
        ['静态资源', '/assets/ no-store', '/assets/ 缓存 1h', '改完即生效 vs 减少重复下载'],
        ['文件下载', 'Node sendFile', 'X-Accel-Redirect + internal', '生产大文件交给 Nginx'],
        ['上传上限', 'client_max_body_size 21m', '同 21m', '匹配 20MB 业务上限 + 余量'],
        ['站点根目录', '仓库 web/', 'current/web（软链接）', '版本化发布，回滚只换链接'],
        ['代理头/超时', '基础代理头', '同 + proxy_read_timeout 60s', '真实 IP/协议；慢请求保护'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.3, rows, [1.35, 3.2, 3.55, 4.0], font_size=8.8)
    _takeaway(slide, '本地配置求“改得快、看得见”；生产配置求“加密、缓存、隔离、可回滚”。')


# ---------------------------------------------------------------- 环境差异：Node
def draw_env_node(slide, spec):
    rows = [
        ['维度', '开发', '生产', '为什么'],
        ['启动方式', 'npm start（前台）', 'systemd + Restart=always', '开机自启、崩溃拉起'],
        ['NODE_ENV', 'development', 'production', '决定 trust proxy / Secure / 密钥必填'],
        ['密钥与配置', 'server/.env，有默认值', '/srv/campus2.0/.env，缺一即失败', '默认密钥不能上线；不进发布包'],
        ['静态页面', 'express.static 兜底', '只由 Nginx 提供', 'Nginx 更高效；Node 专注 API'],
        ['会话 Cookie', '非 Secure', 'Secure + trust proxy=1', 'HTTPS 才回传；识别协议/IP'],
        ['文件', 'server/uploads；Node 发', 'shared/uploads；X-Accel', '切版本不丢文件；大文件给 Nginx'],
        ['数据库', 'Docker :3308', 'MySQL :3306', '环境隔离'],
        ['日志', '终端 stdout', 'journald', '可查询、可追溯'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.35, rows, [1.35, 3.5, 3.6, 3.65], font_size=8.6)
    _takeaway(slide, '开发配置为“快速跑起来”服务；生产配置为“安全、可恢复、可运维”服务。')


# ---------------------------------------------------------------- slide 52
def draw_demo(slide, spec):
    steps = [
        ('1', '启动服务', 'MySQL / Node / Nginx', '健康检查返回 ok'),
        ('2', '登录', '提交表单', 'Network：Cookie、CSRF 头、Set-Cookie'),
        ('3', '看 Cookie', 'Application 面板', 'campus_sid 为 HttpOnly'),
        ('4', '查数据库', 'users / user_sessions', '状态、密码哈希、会话行'),
        ('5', '上传与下载', '真题 → 审核 → 下载', 'X-Accel-Redirect 响应头'),
        ('6', '跑测试', 'npm --prefix server test', 'pass 17 / fail 0'),
        ('7', '触发 403', '去掉 CSRF 头', 'CSRF_INVALID'),
    ]
    y = 1.75
    for num, title, action, observe in steps:
        H.add_pill(slide, 0.6, y, 0.4, 0.28, num, fill=T.BLUE, size=9.5)
        H.add_text(slide, 1.15, y - 0.02, 2.2, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, 3.45, y - 0.02, 3.1, 0.28, action, 10.5, T.BODY)
        H.add_text(slide, 6.75, y - 0.02, 5.7, 0.28, observe, 10.5, T.TEXT)
        y += 0.6
    H.add_text(slide, 0.6, 6.08, 11.9, 0.3,
               '观察清单：每个数字都对应前面某一页的代码；看不懂就回到那一页。',
               10.5, T.MUTED)
    _takeaway(slide, '演示不是表演：每一步都要能对应到一条代码路径与一个可观察结果。')


# ---------------------------------------------------------------- slide 53
def draw_closing(slide, spec):
    H.add_round_rect(slide, 0.6, 1.8, 6.1, 3.9, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.85, 1.95, 5.6, 0.3, '资料与代码索引', 14.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.85, 2.4, 5.6, 3.1, [
        'docs/校园2.0-技术架构-v1.0.md',
        'docs/校园2.0-详细设计-v1.0.md',
        'docs/校园2.0-部署与发布方案.md',
        'web/ 与 server/ 源码 + server/test/',
        '本讲讲解稿：study/04/第4周-讲解稿.md',
    ], size=10.8, gap=0.08)
    H.add_round_rect(slide, 6.95, 1.8, 5.75, 3.9, fill=T.INFO, line=None, radius=0.04)
    H.add_text(slide, 7.2, 1.95, 5.2, 0.3, '带走三个问题', 14.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.2, 2.4, 5.2, 3.0, [
        '一次登录在服务端留下了哪两行数据？',
        '为什么删除前端按钮挡不住跨校访问？',
        '如果 TOTP 密钥泄露，哪些防线仍然有效？',
    ], size=11.5, gap=0.15)
    H.add_text(slide, 0.6, 5.95, 11.9, 0.5,
               '不布置新作业。把今天的十站点图自己画一遍，就是最好的复习。',
               12.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.6, 6.55, 11.9, 0.3, '谢谢，提问时间。', 11.0, T.MUTED)


SLIDES = [
    {'kind': 'section', 'number': '07', 'title': '网站安全：守住登录这道门',
     'english': 'Web Security: Guard the Login',
     'cards': [('威胁', '撞库、爆破、钓鱼'), ('验证', '密码、验证码、2FA'), ('会话', 'Cookie、CSRF、越权')],
     'notes': '这一幕聚焦登录安全：先以管理员为例讲高风险登录的状态机与 TOTP，再比较图形/短信/邮箱/Passkey 等验证方式，最后讲登录后的会话与越权。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': '高风险登录：管理员状态机',
     'subtitle': '不是一次密码校验，而是四个阶段的状态迁移',
     'draw': draw_admin_state, 'notes': '按状态迁移讲：首次、日常、恢复；强调高价值账号的每道门。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': 'TOTP 与恢复码：第二把钥匙',
     'subtitle': '第二把钥匙，以及钥匙丢了之后的备用门',
     'draw': draw_totp, 'notes': '讲密钥加密、时间步长防重放、恢复码只存哈希；下一屏比较其它验证方式。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': '验证码与二次验证：图形、短信、邮箱',
     'subtitle': '证明“你是人 / 掌握手机 / 掌握邮箱”；P0 实际用密码 + TOTP，其余作方案对比',
     'draw': draw_verification, 'notes': '按四类验证码讲：证明什么、优缺点、实现四步；强调选择与风险匹配；说明 P0 实际只接入密码 + TOTP。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': '其它安全登录方式：Passkey、扫码、OAuth',
     'subtitle': '从“记住密码”到“持有凭证”；P0 未接入，作为方案对比与演进方向',
     'draw': draw_other_logins, 'notes': '讲 Passkey、扫码、OAuth、Magic Link 的原理与风险；给出落地顺序；说明 P0 未接入。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': '登录之后（一）：两套会话',
     'subtitle': '用户与管理员的 Cookie、Store、密钥全部分开',
     'draw': draw_sessions_security, 'notes': '对比两套会话；把安全清单与前文逐条对应。'},
    {'kind': 'custom', 'act_label': '第七幕 · 网站安全', 'title': '登录之后（二）：越权与学校隔离',
     'subtitle': '跨校访问为什么返回 404，而不是 403',
     'draw': draw_isolation_case, 'notes': '用一条真实代码路径讲隔离；强调认证不等于授权，404 不暴露资源存在。'},
    {'kind': 'section', 'number': '08', 'title': '测试：怎么证明它真的能用',
     'english': 'Prove It Works',
     'cards': [('分层', '单元 / 集成 / 冒烟'), ('用例', '注册→审核→登录'), ('环境', '独立测试库')],
     'notes': '这一幕讲测试策略与三个代表用例，不追求覆盖率数字。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '测试分层',
     'subtitle': '越靠下越快、越靠上越接近真实用户',
     'draw': draw_test_pyramid, 'notes': '讲三层各测什么；底部命令给出 17 项通过。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '单元测试：只测一个函数',
     'subtitle': 'node:test + assert/strict；AAA：准备输入、调用、断言',
     'draw': draw_unit_test,
     'notes': '讲测什么/不测什么、如何写断言、如何在 VS Code 里跑与下断点。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '集成测试：模拟环境，跑真实请求',
     'subtitle': 'supertest + 真实 MySQL；独立测试库、串行执行、每次从空库开始',
     'draw': draw_integration_test,
     'notes': '讲测试环境变量、resetDatabase、agent/getCsrf、为什么不用 mock 数据库。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '一个用例走完闭环',
     'subtitle': '注册 → 待审核 → 管理员审核 → 登录 → 访问首页',
     'draw': draw_test_case, 'notes': '逐段读断言：状态码 + 关键字段，而不是整段 JSON。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '测试库与读失败',
     'subtitle': '可重复的环境，比多写十个用例更重要',
     'draw': draw_test_helpers, 'notes': '讲 resetDatabase 与 getCsrf；告诉学生失败先看什么。'},
    {'kind': 'custom', 'act_label': '第八幕 · 测试', 'title': '前端测试：Chrome 手工验收 + 自动冒烟',
     'subtitle': '没有前端单测框架：DevTools 验收 + puppeteer 驱动真实 Chrome 跑 16 页',
     'draw': draw_frontend_test,
     'notes': '讲 Chrome 手工清单与 smoke-frontend.mjs：截图、三类错误、失败退出。'},
    {'kind': 'section', 'number': '09', 'title': '发布部署：从代码到可访问',
     'english': 'Ship It Safely',
     'cards': [('打包', 'release.sh + sha256'), ('入口', 'Nginx 三类路由'), ('运维', 'systemd / 健康 / 备份')],
     'notes': '最后一幕：代码如何变成别人能访问的网站。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '发布包与发布流程',
     'subtitle': '一条可回滚的流水线，而不是手工拷贝',
     'draw': draw_release, 'notes': '按八步讲；强调排除 .env/node_modules/uploads 与校验和。'},
    {'kind': 'code', 'act_label': '第九幕 · 发布部署', 'number': '8a', 'title': 'Nginx 三类路由',
     'subtitle': '静态、API、内部文件，各走各的 location',
     'code': '''root /srv/campus2.0/current/web;
client_max_body_size 21m;

location /api/ {
  proxy_pass http://127.0.0.1:3100;
  proxy_set_header Host $host;
  proxy_set_header X-Real-IP $remote_addr;
  proxy_set_header X-Forwarded-Proto $scheme;
}

location /__files/ {
  internal;
  alias /srv/campus2.0/shared/uploads/;
}

location /assets/ {
  expires 1h;
  add_header Cache-Control "public, max-age=3600";
}

location / {
  try_files $uri $uri/ =404;
}''',
     'highlights': (4, 5, 10, 11, 15),
     'annotations': ((4, '/api 反代'), (10, 'internal 内部路径'), (15, '长缓存')),
     'path_label': 'deploy/nginx/campus2.conf:16-49（简化示意）',
     'bullets': ['HTTPS 与 HSTS 在 server 层配置；HTTP 301 跳转。', '/__files 只能由 X-Accel-Redirect 触发，外部直接访问是 404。'],
     'takeaway': 'Nginx 既是静态服务器，也是唯一入口；上传目录永远不暴露。',
     'notes': '逐个 location 讲；强调 /__files 的 internal 关键字。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': 'systemd、健康检查、备份与验收',
     'subtitle': '发布之后，系统要能自己站起来、出事能恢复',
     'draw': draw_ops, 'notes': '四个卡片：进程管理、健康检查、备份、验收清单。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '部署脚本三件套：release / healthcheck / backup',
     'subtitle': '打包、验证、备份：每个脚本只做一件事',
     'draw': draw_deploy_scripts,
     'notes': '逐个讲脚本的用法、排除项、输出与使用场景；最后给发版顺序。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '数据备份：开发环境 vs 生产环境',
     'subtitle': '同一个 backup.sh，两套路径：本地用 server/.env，生产用根目录 .env',
     'draw': draw_backup,
     'notes': '分别给出开发/生产的完整命令与产物；解释上次本地失败原因；强调恢复演练。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': 'campus-api.service：systemd 怎么托管 Node',
     'subtitle': 'Unit 管启动顺序，Service 管进程/环境/沙箱，Install 管开机自启',
     'draw': draw_systemd_unit,
     'notes': '逐段读 unit 文件；重点 ExecStart 不用 npm、EnvironmentFile 在发布目录外、ReadWritePaths 限制写路径。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '运行期日志：谁在记、去哪看、怎么配',
     'subtitle': 'Nginx / Node / MySQL / 审计四层日志；先定位层，再看细节',
     'draw': draw_runtime_logs,
     'notes': '按表讲四类日志的位置与参数；强调 req.id 与跳过 /api/health。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '慢请求链路跟踪：req.id + 时间片',
     'subtitle': 'Nginx 看 request/upstream 时间，Node 用 req.id 下钻，MySQL 看慢查询',
     'draw': draw_trace,
     'notes': '先看 Nginx 时间判断上游是否慢；再用同一个 req.id 串 Nginx、Node、MySQL；最后提 OpenTelemetry。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '慢查询：怎么找、怎么改、怎么建索引',
     'subtitle': 'slow log / performance_schema / EXPLAIN；复合索引、覆盖索引、游标分页与缓存',
     'draw': draw_slow_query,
     'notes': '左边定位工具，右边优化手段；强调索引用 EXPLAIN 验证，不是越多越好。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '开发 vs 生产（一）：Nginx 配置差异',
     'subtitle': '同一份代码，两套入口配置：本地求快，生产求稳',
     'draw': draw_env_nginx,
     'notes': '按表讲：本地 8088 无 TLS、no-store、Node 发文件；生产 443、缓存、internal。'},
    {'kind': 'custom', 'act_label': '第九幕 · 发布部署', 'title': '开发 vs 生产（二）：Node 服务与运行方式差异',
     'subtitle': 'NODE_ENV、.env、systemd 三处决定生产行为',
     'draw': draw_env_node,
     'notes': '按表讲 Node：npm vs systemd、NODE_ENV 的安全默认值、.env 位置、shared/uploads、journald。'},
    {'kind': 'custom', 'act_label': '演示 · 收尾', 'title': '现场演示：七步 + 观察清单',
     'subtitle': '教师操作，学生盯 DevTools 与终端',
     'draw': draw_demo, 'notes': '按七步演示；每步先告诉学生看哪里，再操作。'},
    {'kind': 'custom', 'act_label': '收尾', 'title': '资料与提问',
     'subtitle': '把十站点图自己画一遍，就是最好的复习',
     'draw': draw_closing, 'notes': '给资料与三个问题；明确不布置新作业。'},
]
