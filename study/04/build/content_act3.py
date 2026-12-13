import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from content_act3_4 import SLIDES as A34, draw_safe_render


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P36
def draw_overview(slide, spec):
    steps = [
        ('1', '谁发起', '页面模块监听事件/加载'),
        ('2', '带什么', 'URL、body、Cookie、CSRF 头'),
        ('3', '发到哪', '同源 /api → Nginx → Express'),
        ('4', '怎么处理', 'status + data/error code'),
        ('5', '怎么渲染', '加载/空/错误/成功四态'),
    ]
    for idx, (num, title, desc) in enumerate(steps):
        x = 0.55 + idx * 2.45
        H.add_round_rect(slide, x, 1.8, 2.2, 1.45, fill=T.PANEL if idx % 2 == 0 else T.WHITE,
                         line=T.BORDER, radius=0.06)
        H.add_pill(slide, x + 0.12, 1.95, 0.36, 0.26, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, x + 0.58, 1.96, 1.5, 0.26, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.12, 2.45, 1.95, 0.65, desc, 9.0, T.BODY, spacing=1.15)
        if idx < 4:
            H.add_arrow(slide, x + 2.21, 2.5, x + 2.43, 2.5, color=T.MUTED, width=1.2)
    H.add_text(slide, 0.55, 3.65, 11.95, 0.3, '例：一次登录的五问', 12.0, T.DARK_BLUE, bold=True)
    example = [
        ('谁发起', 'login.js 的 submit 事件'),
        ('带什么', 'account/password JSON + Cookie + X-CSRF-Token'),
        ('发到哪', 'POST /api/auth/login，同源 /api'),
        ('怎么处理', '200 取 data.user；403 看 error.code'),
        ('怎么渲染', '跳首页或 change-password；失败提示'),
    ]
    for idx, (label, text) in enumerate(example):
        y = 4.1 + idx * 0.46
        H.add_text(slide, 0.6, y, 1.2, 0.25, label, 9.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, 1.9, y - 0.02, 10.4, 0.3, text, 9.5, T.BODY)
    _takeaway(slide, '前端不是“画页面”，而是管理一次交互的五个问题：发起、携带、路由、处理、渲染。')


# ---------------------------------------------------------------- P39
def draw_csrf(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.35, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.9, 0.3, '什么是跨站请求伪造（CSRF）', 13.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.8, 2.45, 5.8, 1.0,
               '恶意站点诱导浏览器向校园网发写请求；\n浏览器会自动带上校园网的 Cookie。\n'
               '服务端只看 Cookie，就分不清是不是你本人。',
               10.5, T.BODY, spacing=1.3)
    H.add_round_rect(slide, 0.8, 3.65, 1.7, 0.7, fill=T.DANGER, line=None, radius=0.05)
    H.add_text(slide, 0.85, 3.82, 1.6, 0.3, '恶意站点', 9.5, T.WHITE, bold=True, align=PP_ALIGN.CENTER)
    H.add_round_rect(slide, 3.0, 3.65, 1.7, 0.7, fill=T.BLUE, line=None, radius=0.05)
    H.add_text(slide, 3.05, 3.82, 1.6, 0.3, '你的浏览器', 9.5, T.WHITE, bold=True, align=PP_ALIGN.CENTER)
    H.add_round_rect(slide, 5.2, 3.65, 1.7, 0.7, fill=T.DARK_BLUE, line=None, radius=0.05)
    H.add_text(slide, 5.25, 3.82, 1.6, 0.3, '校园 API', 9.5, T.WHITE, bold=True, align=PP_ALIGN.CENTER)
    H.add_arrow(slide, 2.5, 4.0, 3.0, 4.0, color=T.MUTED, width=1.3)
    H.add_arrow(slide, 4.7, 4.0, 5.2, 4.0, color=T.MUTED, width=1.3)
    H.add_text(slide, 2.35, 4.35, 2.6, 0.3, '自动带 Cookie，没有令牌', 8.6, T.DANGER, align=PP_ALIGN.CENTER)
    H.add_text(slide, 0.8, 5.0, 5.9, 0.7,
               '服务端要求请求头里再带一个 X-CSRF-Token；\n恶意站点拿不到，请求被 403 拒绝。',
               10.5, T.TEXT, spacing=1.25)
    H.add_text(slide, 7.2, 1.75, 5.25, 0.3, '防御四件套', 13.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.2, 2.2, 5.2, 1.5, [
        'SameSite=Lax：跨站写请求默认不带 Cookie',
        '双提交：Cookie 一份 + 请求头一份，相等才放行',
        '安全方法放行：GET/HEAD/OPTIONS 不要求',
        '403 时清缓存、重取令牌、只重试一次',
    ], size=9.6, gap=0.06)
    code = '''if (!SAFE_METHODS.has(method)) {
  init.headers['X-CSRF-Token'] =
    await fetchCsrf();
}'''
    H.add_code_block(slide, 7.2, 4.0, 5.2, 1.25, code, (1, 2, 3), (),
                     'web/assets/js/api.js:45-47（简化示意）')
    _takeaway(slide, 'CSRF 不是加密，也不是防 XSS；它证明“这个请求来自我们自己的页面”。')


# ---------------------------------------------------------------- Cookie basics
def draw_cookie(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 1.75, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.93, 5.5, 0.3, '它是什么', 13.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.8, 2.35, 5.5, 1.0,
               '服务器通过 Set-Cookie 让浏览器保存的一小段键值数据。\n'
               '之后访问同源页面或接口时，浏览器自动在请求头里带上它。\n'
               '本质：name=value + Domain/Path/过期时间/安全属性。',
               10.2, T.BODY, spacing=1.25)

    H.add_round_rect(slide, 6.75, 1.8, 5.8, 1.75, fill=T.INFO, line=None, radius=0.05)
    H.add_text(slide, 7.0, 1.93, 5.3, 0.3, '三个作用', 13.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.0, 2.35, 5.3, 1.0, [
        '会话标识：campus_sid → 服务端 Session',
        '记住我 / 偏好：靠 Max-Age 控制存活',
        'CSRF 双提交：Cookie 一份 + 请求头一份',
    ], size=9.8, gap=0.03)

    code = '''HTTP/1.1 200 OK
Set-Cookie: campus_sid=abc123;
  HttpOnly; Path=/; SameSite=Lax

GET /api/home
Cookie: campus_sid=abc123'''
    H.add_code_block(slide, 0.55, 3.85, 6.0, 2.35, code, (2, 3, 6), (),
                     '一次设置，之后自动携带（简化示意）')

    H.add_round_rect(slide, 6.75, 3.85, 5.8, 2.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 3.98, 5.3, 0.3, '常用属性：怎么安全地用', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.0, 4.4, 5.3, 1.7, [
        'HttpOnly：JS 读不到，防 XSS 偷会话',
        'Secure：只在 HTTPS 下发送',
        'SameSite=Lax/Strict：限制跨站携带',
        'Max-Age：过期时间；设为 0 即删除',
        'Path / Domain：限定作用范围',
        'JS 读写：document.cookie（非 HttpOnly）',
    ], size=9.5, gap=0.02)
    _takeaway(slide, 'Cookie 是浏览器自动携带的键值凭证；会话 Cookie 要 HttpOnly + Secure + SameSite，敏感数据放服务端。')


# ---------------------------------------------------------------- P41
def draw_session(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 4.0, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 3.5, 0.3, 'Cookie 与 Session 的分工', 13.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.8, 2.45, 3.5, 3.1,
               'Cookie：只带随机 sid。\n'
               'Session：服务端 MySQL 里的用户状态。\n\n'
               '浏览器每次自动带 Cookie；\n服务端按 sid 查出会话。\n\n'
               '前端不存 token，只持有会话引用。',
               10.0, T.BODY, spacing=1.3)
    H.add_round_rect(slide, 4.75, 1.8, 4.0, 4.2, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 5.0, 1.95, 3.5, 0.3, '登录与恢复', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 5.0, 2.45, 3.5, 3.2, [
        'POST /api/auth/login → Set-Cookie',
        'GET /api/auth/me → 当前用户',
        '刷新页面：Cookie 还在，会话还在',
        '退出：destroy 会话，清 Cookie',
        '改密：旧会话全部失效',
    ], size=9.8, gap=0.08)
    H.add_round_rect(slide, 8.95, 1.8, 3.55, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 9.2, 1.95, 3.1, 0.3, '前端规则', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 9.2, 2.45, 3.1, 3.2, [
        '不在 localStorage 存 token',
        '401 统一跳登录页',
        '用户/管理员 Cookie 不同',
        '管理员 30 分钟过期',
        '记住我只影响 Cookie 过期',
    ], size=9.5, gap=0.08)
    H.add_text(slide, 0.55, 6.1, 11.95, 0.3,
               '登录态的唯一来源是服务端会话；前端缓存只用于显示，不用于授权判断。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '前端不保存登录态，只保存服务端会话的引用；刷新靠 Cookie + /me 恢复。')


# ---------------------------------------------------------------- P43
def draw_xss(slide, spec):
    bad = '''// 危险：把用户内容拼进 HTML
feed.innerHTML =
  `<h3>${post.title}</h3>`;

// 攻击者标题：
// <img src=x onerror=alert(1)>'''
    good = '''// 安全：先建节点，再把内容当文本
const title = el('h3', '', post.title);
feed.append(title);

// el() 内部用 textContent'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '危险写法：innerHTML', 13.5, T.DANGER, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.0, 2.1, bad, (2, 6), (),
                     '用户内容进入 HTML 字符串')
    H.add_text(slide, 6.9, 1.75, 5.5, 0.3, '安全写法：textContent', 13.5, T.BLUE, bold=True)
    H.add_code_block(slide, 6.9, 2.2, 5.5, 2.1, good, (2, 5), (),
                     'web/assets/js/ui.js:4-9（简化示意）')
    H.add_text(slide, 0.6, 4.55, 5.9, 1.3,
               '根因：把“数据”当成了“代码”。\n'
               '`<img onerror>` 会在你的页面里执行脚本，\n偷 Cookie、改页面、发请求。',
               10.2, T.BODY, spacing=1.25)
    H.add_bullets(slide, 6.9, 4.55, 5.5, 1.5, [
        '默认用 textContent；列表用 createElement + append',
        '属性、URL、JS 上下文也要转义，不能只防标签',
        '富文本必须白名单清洗；P0 不渲染 HTML',
        '不用 innerHTML 拼接任何用户输入',
    ], size=9.8, gap=0.06)
    _takeaway(slide, 'XSS 的根因是“把数据当代码”；安全渲染 = 默认文本，富文本必须白名单。')


# ---------------------------------------------------------------- P44
def draw_admin_frontend(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.8, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, '管理端前端：五个面板', 13.0, T.DARK_BLUE, bold=True)
    panels = ['登录', 'TOTP 验证', '首次绑定', '恢复码验证', '恢复码展示']
    y = 2.45
    for idx, name in enumerate(panels, 1):
        H.add_pill(slide, 0.8, y, 0.36, 0.26, str(idx), fill=T.DARK_BLUE, size=9.0)
        H.add_text(slide, 1.28, y - 0.02, 4.8, 0.26, name, 10.2, T.TEXT)
        y += 0.55
    H.add_text(slide, 0.8, 5.25, 5.3, 0.5,
               'loadInitialState 根据 stage 切换面板；\n不把五个流程写成一锅。',
               9.5, T.BODY, spacing=1.2)
    H.add_round_rect(slide, 6.6, 1.8, 5.9, 4.2, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 6.85, 1.95, 5.4, 0.3, '与用户端的区别', 13.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.85, 2.45, 5.4, 3.2, [
        'Cookie：campus_admin_sid（不是 campus_sid）',
        '会话 30 分钟无操作过期',
        '会话保存 currentSchoolId 与 stage',
        '共享 api.js，但登录流程独立',
        '管理端 9 页，独立 admin.js 与样式',
    ], size=10.0, gap=0.1)
    _takeaway(slide, '管理端不是“用户端加一个 role”；它从 Cookie、阶段到页面都是另一套前端。')


# ---------------------------------------------------------------- SPA vs MPA
def draw_spa(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 6.0, 2.2, fill=T.PANEL, line=T.BORDER, radius=0.04)
    H.add_text(slide, 0.8, 1.95, 5.5, 0.3, '多页应用 MPA', 13.5, T.DARK_BLUE, bold=True)
    pages = ['首页.html', '列表.html', '详情.html', '登录.html']
    for idx, page in enumerate(pages):
        x = 0.85 + idx * 1.42
        H.add_round_rect(slide, x, 2.4, 1.22, 0.7, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.05, 2.55, 1.12, 0.32, page, 8.6, T.TEXT,
                   align=PP_ALIGN.CENTER)
        if idx < 3:
            H.add_arrow(slide, x + 1.23, 2.75, x + 1.4, 2.75, color=T.MUTED, width=1.1)
    H.add_text(slide, 0.85, 3.3, 5.4, 0.55,
               '每次跳转 → 请求新 HTML → 整页重载 → 重新执行脚本',
               9.8, T.BODY, spacing=1.2)

    H.add_round_rect(slide, 6.8, 1.8, 5.95, 2.2, fill=T.INFO, line=None, radius=0.04)
    H.add_text(slide, 7.05, 1.95, 5.4, 0.3, '单页应用 SPA', 13.5, T.DARK_BLUE, bold=True)
    H.add_round_rect(slide, 7.05, 2.4, 5.4, 0.95, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.2, 2.5, 2.2, 0.28, '一个 HTML 壳', 10.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 7.2, 2.82, 2.1, 0.3, '前端路由 + 视图容器', 8.8, T.BODY)
    for idx, view in enumerate(['视图 A', '视图 B', '视图 C']):
        x = 9.45 + idx * 0.95
        H.add_round_rect(slide, x, 2.58, 0.82, 0.52, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.04, 2.72, 0.74, 0.24, view, 8.0, T.BODY,
                   align=PP_ALIGN.CENTER)
    H.add_text(slide, 7.05, 3.3, 5.45, 0.55,
               '首次加载壳 → 后续只请求 JSON → 局部替换视图，不整页刷新',
               9.8, T.BODY, spacing=1.2)

    rows = [
        ['维度', '多页应用 MPA', '单页应用 SPA'],
        ['页面切换', '请求新 HTML，整页刷新', '前端路由，换视图'],
        ['数据来源', '服务端渲染 HTML', 'fetch /api，返回 JSON'],
        ['状态保持', '刷新后丢失，靠 Cookie/存储', '内存状态保留，需状态管理'],
        ['首屏', '通常更快、实现简单', '首次 JS 体积大，可能更慢'],
        ['SEO', '天然友好', '需 SSR / 预渲染'],
        ['适用', '内容型、多入口', '交互型、应用型'],
    ]
    H.add_table(slide, 0.55, 4.15, 12.1, 1.95, rows, [1.8, 5.2, 5.1], font_size=8.6)
    H.add_text(slide, 0.55, 6.12, 11.95, 0.25,
               '本课是多页 + fetch 局部更新；Vue 版才把页面切换交给前端路由。',
               9.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'SPA 不是不要页面，而是把“换页”从服务器搬到浏览器；代价是首屏、SEO 与状态管理。')


# ---------------------------------------------------------------- P46
def draw_vue_why(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.85, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, '原生前端变复杂后的问题', 13.0, T.DANGER, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 5.3, 3.2, [
        '状态与 DOM 手工同步，容易不一致',
        '组件复用靠复制 HTML/JS，改一处漏一处',
        '路由、权限、加载态、错误态重复手写',
        '没有构建与依赖管理，第三方库难引入',
        '多人协作缺少统一约定，代码风格漂移',
    ], size=10.2, gap=0.1)
    H.add_round_rect(slide, 6.75, 1.8, 5.75, 4.2, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_text(slide, 7.0, 1.95, 5.2, 0.3, 'Vue 提供什么', 13.0, T.BLUE, bold=True)
    H.add_bullets(slide, 7.0, 2.45, 5.2, 3.2, [
        '响应式状态：数据变，视图自动更新',
        '组件化：模板 + 逻辑 + 样式封装',
        'Vue Router：路由、守卫、懒加载',
        'Pinia：跨页面状态管理',
        'Vite：构建、热更新、依赖管理',
    ], size=10.2, gap=0.1)
    H.add_text(slide, 0.55, 6.1, 11.95, 0.3,
               '框架在“页面与状态复杂度超过手工同步临界点”时划算；P0 原生足够。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '框架不是银弹；它解决的是规模化后的状态、复用、路由与协作问题。')


# ---------------------------------------------------------------- P46
def draw_vue_structure(slide, spec):
    rows = [
        ['原生（本课）', 'Vue 版'],
        ['HTML 页面 + 页面模块', '单文件组件 .vue + components/'],
        ['手动 DOM 更新', '模板 + reactive/ref 自动更新'],
        ['api.js', 'api client + 拦截器 / composable'],
        ['auth.js 缓存用户', 'Pinia store + 路由守卫'],
        ['无构建', 'Vite 构建/热更新'],
        ['共享 CSS', 'scoped CSS + design tokens'],
    ]
    H.add_table(slide, 0.55, 1.8, 6.3, 3.9, rows, [3.0, 3.3], font_size=9.2)
    code = '''<script setup>
import { ref } from 'vue'
import { api } from '@/api'
const loading = ref(false)
async function submit() {
  loading.value = true
  try { await api.post('/api/auth/login', form) }
  finally { loading.value = false }
}
</script>
<template>
  <button :disabled="loading">
    {{ loading ? '登录中…' : '登录' }}
  </button>
</template>'''
    H.add_code_block(slide, 7.05, 1.8, 5.45, 4.0, code, (4, 5, 9, 10), (),
                     'Vue 单文件组件（示意）')
    H.add_text(slide, 0.55, 5.95, 6.3, 0.4,
               '迁移路径：保留 /api 契约 → 封装 api → 逐页替换 → 不动后端',
               10.2, T.DARK_BLUE, bold=True)
    _takeaway(slide, '框架换的是组织方式，不换 HTTP、会话、CSRF；后端契约保持不变。')


# ---------------------------------------------------------------- fetch 与 XHR
def draw_fetch_xhr(slide, spec):
    rows = [
        ['维度', 'fetch', 'XMLHttpRequest'],
        ['写法', 'Promise + async/await', '事件回调（onload/onerror）'],
        ['JSON 请求', '简洁，统一错误处理', '样板代码多'],
        ['上传进度', '无标准 upload progress', 'xhr.upload.onprogress 取 loaded/total'],
        ['取消', 'AbortController', 'xhr.abort()'],
        ['4xx/5xx', '需自己判断 response.ok', '看 xhr.status'],
        ['本项目', 'api.get/post/patch/delete', '仅 api.upload()'],
    ]
    H.add_table(slide, 0.55, 1.8, 7.0, 4.2, rows, [1.25, 2.85, 2.9], font_size=8.8)

    H.add_text(slide, 7.85, 1.72, 5.0, 0.25, 'JSON 请求：fetch', 11.5, T.DARK_BLUE, bold=True)
    fetch_code = '''const response = await fetch(path, init);
const payload = await response.json();
if (!response.ok) throw new ApiError(...);'''
    H.add_code_block(slide, 7.85, 2.0, 5.0, 1.3, fetch_code, (1, 3))

    H.add_text(slide, 7.85, 3.5, 5.0, 0.25, '文件上传：XMLHttpRequest', 11.5, T.DARK_BLUE, bold=True)
    xhr_code = '''const xhr = new XMLHttpRequest();
xhr.open('POST', path);
xhr.upload.onprogress = (e) => {
  if (e.lengthComputable)
    onProgress(Math.round(e.loaded / e.total * 100));
};
xhr.send(formData);'''
    H.add_code_block(slide, 7.85, 3.78, 5.0, 2.35, xhr_code, (3, 5))
    _takeaway(slide, '两套请求不是重复：fetch 负责简洁的 JSON，XHR 负责唯一能可靠拿到上传进度的场景。')


# ---------------------------------------------------------------- Chrome DevTools
def draw_devtools(slide, spec):
    cards = [
        ('Console：先看异常', [
            '红色报错先看第一行与堆栈',
            '$0 指当前选中节点；copy(...) 导出',
            '执行 fetch("/api/home").then(r=>r.json()) 复现接口',
        ]),
        ('Network：看请求契约', [
            '过滤 Fetch/XHR；看 Method / Status / 耗时',
            'Request Headers：Cookie、X-CSRF-Token',
            'Response：data / error.code；401/403/422/500',
            'Preserve log、Disable cache；上传看进度',
        ]),
        ('Application：看会话', [
            'Cookies：campus_sid（HttpOnly / SameSite / 过期）',
            'Clear site data 复现未登录',
            '本项目不把 token 放 localStorage',
        ]),
        ('Elements & Sources：看渲染', [
            'Elements：选中 DOM、改样式、强制 :hover',
            'Sources：行断点、事件监听断点',
            '手机模式验证响应式',
        ]),
    ]
    for idx, (title, items) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = 0.55 + col * 6.15
        y = 1.8 + row * 2.15
        H.add_round_rect(slide, x, y, 5.9, 1.95, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.2, y + 0.13, 5.5, 0.28, title, 12.5, T.DARK_BLUE, bold=True)
        H.add_bullets(slide, x + 0.22, y + 0.52, 5.45, 1.3, items, size=8.9, gap=0.03)
    H.add_text(slide, 0.55, 6.02, 11.95, 0.3,
               '排查顺序：Console 报错 → Network 状态码/响应 → Application 会话 → Elements 渲染。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'DevTools 不是只看报错：它把请求、会话、渲染三层的证据同时摆在面前。')


SLIDES = [
    {'kind': 'section', 'number': '03', 'title': '前端：页面如何与后端交互',
     'english': 'Frontend as a Client of the API',
     'cards': [('交互', '请求、会话、错误、渲染'), ('安全', 'Cookie、CSRF 与 XSS'), ('形态', 'MPA、SPA 与 Vue')],
     'notes': '这一幕围绕页面如何与后端交互，并补充 MPA/SPA 两种页面形态与 Vue 的演进。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '一次前端交互的五个问题',
     'subtitle': '发起、携带、路由、处理、渲染：前端的主线就这五步',
     'draw': draw_overview, 'notes': '先给主线，后面每一页都回答其中一个问题。'},
    A34[1],
    {'kind': 'code', 'act_label': '第三幕 · 前端', 'number': '3a', 'title': '统一请求入口：api.js',
     'subtitle': '页面不直接 fetch；JSON、错误、401、CSRF 都在这里统一处理',
     'code': A34[2]['code'], 'highlights': A34[2]['highlights'],
     'annotations': A34[2]['annotations'], 'path_label': A34[2]['path_label'],
     'bullets': ['页面只关心业务数据；网络细节集中在一个入口。', '写请求自动带 CSRF；失败按状态码统一处理。'],
     'takeaway': '把网络细节关进一个入口，页面代码才会干净。',
     'notes': '这一页讲统一入口；CSRF 细节下一页展开。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': 'fetch 与 XHR：为什么保留两套请求',
     'subtitle': 'JSON 请求用 fetch；文件上传要进度条，只能用 XHR 的 upload.onprogress',
     'draw': draw_fetch_xhr,
     'notes': '对比写法与进度能力；强调 fetch 没有标准 upload progress，XHR 只在 upload 用。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '跨站请求与 CSRF',
     'subtitle': '浏览器会自动带 Cookie，所以写请求必须再证明“来自我们自己的页面”',
     'draw': draw_csrf, 'notes': '用恶意站点→浏览器→校园 API 的图讲 CSRF；再讲四件套。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': 'Cookie：是什么、有什么用、怎么用',
     'subtitle': '浏览器自动携带的键值凭证；会话、记住我与 CSRF 都靠它',
     'draw': draw_cookie, 'notes': '先讲 Set-Cookie / Cookie 头的往返，再讲 HttpOnly/Secure/SameSite/Max-Age。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '会话管理：Cookie 与 Session',
     'subtitle': 'Cookie 只是钥匙；用户状态在服务端 MySQL',
     'draw': draw_session, 'notes': '先承接上一页 Cookie，再讲 Session 存服务端；刷新靠 Cookie+/me；401 统一跳登录。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '用 Chrome DevTools 调试前端',
     'subtitle': 'Console 看异常，Network 看契约，Application 看会话，Elements 看渲染',
     'draw': draw_devtools,
     'notes': '按 Console → Network → Application → Elements 四面板讲；最后给一条排查顺序。'},
    A34[4],
    A34[5],
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '安全渲染：XSS 与 textContent',
     'subtitle': '用户内容是数据，不是 HTML；innerHTML 是最危险的入口',
     'draw': draw_xss, 'notes': '对比危险/安全写法；讲属性、URL、富文本白名单。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '管理端前端：独立登录与五个面板',
     'subtitle': 'campus_admin_sid、30 分钟、currentSchoolId、stage 驱动',
     'draw': draw_admin_frontend, 'notes': '管理端从 Cookie 与登录阶段就与用户端分开。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '单页应用（SPA）与多页应用（MPA）',
     'subtitle': '整页重载 vs 局部渲染；本课是多页 + fetch，Vue 才走向 SPA',
     'draw': draw_spa, 'notes': '对比 MPA 与 SPA 的页面切换、数据来源、状态、首屏、SEO 与适用场景；说明本课不是 SPA。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': '如果引入 Vue：为什么加框架',
     'subtitle': '状态同步、组件复用、路由、构建与协作：规模化后的痛点',
     'draw': draw_vue_why, 'notes': '先讲原生变复杂后的痛点，再讲 Vue 提供什么；不要贬低原生。'},
    {'kind': 'custom', 'act_label': '第三幕 · 前端', 'title': 'Vue 版结构与迁移',
     'subtitle': 'SFC、响应式、路由、Pinia、Vite；但 /api 契约不变',
     'draw': draw_vue_structure, 'notes': '用对照表与 SFC 示例讲变化；强调逐页迁移、后端不动。'},
]
