# study/02 学习版页面实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在 `study/02/` 生成 10 个面向 HTML/CSS 初学者的静态页面、共享设计令牌和一份逐页学习要点，桌面端视觉效果与 `design/` 原稿一致。

**Architecture:** 共享 `assets/tokens.css` 提供设计变量；每个页面使用自己的 `<style>` 展示该页全部样式；源码按“基础 → 布局 → 组件 → 状态”分区并注释。`design/` 下的原页面是视觉数值的唯一来源，任何颜色、间距、字号都从对应源文件复制，不重新设计。

**Tech Stack:** HTML5 + CSS3，无 JavaScript，无构建工具，无后端。

## Global Constraints

- 所有产物位于 `study/02/`。
- 共享样式只放 `assets/tokens.css`；不新增 `base.css` 或公共组件 CSS。
- 每个页面使用 `<style>` 内置本页样式。
- 桌面端视觉数值以对应 `design/PX-*.html` 为准：颜色、字号、行高、padding、margin、gap、圆角、阴影、边框、渐变全部照抄。
- 允许的结构改写仅限设计文档 5.2 节列出的项目。
- 不新增 JavaScript、响应式断点、业务功能或新配色。
- 不添加全局 `box-sizing: border-box`。
- 所有页面补 `viewport`、语义标签、表单 `label`；删除行内 `style="..."`。
- HTML/CSS 使用 2 空格缩进；每页用注释标出主要区块。
- 页面间链接必须指向 `study/02/` 内的真实文件。
- 未经用户明确要求，不执行 `git commit` 或 `git push`。

---

## 公共页面骨架

所有内容页（`index`、`app-center`、`exam-lib`、`exam-upload`、`community`、`profile`）使用以下骨架；导航内部结构按页面增减：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>页面标题</title>
  <link rel="stylesheet" href="assets/tokens.css">
  <style>
    /* ===== 基础 ===== */
    body {
      margin: 0;
      font-family: var(--font);
      background: var(--bg);
      color: var(--ink);
      font-size: 14px;
      line-height: 1.6;
    }

    /* ===== 顶部导航 ===== */
    ...

    /* ===== 页面布局 ===== */
    ...

    /* ===== 组件 ===== */
    ...

    /* ===== 状态 ===== */
    ...
  </style>
</head>
<body>
  <header class="site-header">
    <nav class="nav" aria-label="主导航">
      <a class="logo" href="index.html">
        <span class="mark" aria-hidden="true">校</span>
        校内网 2.0
      </a>
      <a href="index.html">首页</a>
      <a href="app-center.html">应用中心</a>
      <a href="exam-lib.html">真题库</a>
      <a href="community.html">校园社区</a>
      <div class="search">
        <span class="mag" aria-hidden="true">⌕</span>
        <input type="text" aria-label="站内搜索" placeholder="搜索内容">
      </div>
      <button class="school" type="button">🏫 中山大学 ▾</button>
    </nav>
  </header>

  <main class="wrap">
    <!-- 页面内容 -->
  </main>

  <footer class="footer">
    <!-- 页面页脚 -->
  </footer>
</body>
</html>
```

导航共用规则（从 `design/P1-home.html:9-17` 复制后展开）：

```css
.nav {
  height: var(--nav-h);
  background: var(--card);
  border-bottom: 1px solid var(--line);
  display: flex;
  align-items: center;
  padding: 0 32px;
  gap: 26px;
  position: sticky;   /* 仅 index.html 保留；其他页面删除这两行 */
  top: 0;
  z-index: 10;
}

.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 700;
  font-size: 16px;
  color: inherit;
  text-decoration: none;
}

.logo .mark { /* 原 .logo .mark 的数值照抄 */ }

.nav a {
  color: var(--ink-2);
  text-decoration: none;
}

.nav a.on {
  color: var(--brand);
  font-weight: 600;
}
```

注意：`index.html` 的导航右侧还包含学校下拉和注册/登录，按 `design/P1-home.html:75-87` 还原；其他页面只保留搜索 + 学校按钮。

---

## Task 1: 共享设计令牌 + 首页样稿

**Files:**
- Create: `study/02/assets/tokens.css`
- Create: `study/02/index.html`
- Source: `design/tokens.css`, `design/P1-home.html`

**Produces:** 后续所有页面引用的 `assets/tokens.css` 与首页样式模板。

- [ ] **Step 1: 创建 `assets/tokens.css`**

逐条复制 `design/tokens.css` 的变量与值，改为多行格式，并补充教学注释。文件内容：

```css
/* ============================================================
   设计令牌（Design Tokens）
   把颜色、圆角、阴影、字体、布局尺寸集中定义在这里。
   其他页面通过 var(--变量名) 使用，改一处即可全站生效。
   ============================================================ */

:root {
  /* ===== 品牌色 ===== */
  --brand: #2F6BFF;        /* 主色 */
  --brand-deep: #1B4DD8;   /* hover / 强调 */
  --brand-soft: #EEF3FF;   /* 浅色背景 */

  /* ===== 语义色 ===== */
  --good: #0F9D58;         /* 成功 */
  --warn: #C47F17;         /* 警示 */
  --danger: #E24B4A;       /* 危险 / 删除 */

  /* ===== 中性色阶 ===== */
  --ink: #1C1F26;          /* 主文字 */
  --ink-2: #4A5160;        /* 次级文字 */
  --ink-3: #9AA2B1;        /* 占位 / 禁用 */
  --line: #E4E7EC;         /* 分割线 */
  --bg: #F5F6F8;           /* 页面底色 */
  --card: #FFFFFF;         /* 卡片底色 */

  /* ===== 圆角 ===== */
  --r-sm: 8px;
  --r-md: 12px;
  --r-lg: 16px;
  --r-pill: 999px;

  /* ===== 阴影 ===== */
  --shadow: 0 1px 2px rgba(16, 24, 40, .05);

  /* ===== 字体 ===== */
  --font: -apple-system, BlinkMacSystemFont, "PingFang SC",
          "Hiragino Sans GB", "Microsoft YaHei", sans-serif;

  /* ===== 布局 ===== */
  --nav-h: 56px;
  --max-w: 1200px;
}
```

- [ ] **Step 2: 创建 `index.html`**

以 `design/P1-home.html` 为源，保留全部文案和样式数值，按以下规则改写：

1. `<head>` 增加 viewport；`<link>` 改为 `assets/tokens.css`。
2. 展开压缩 CSS，分组注释：基础 / 顶部导航 / 首页布局 / 组件 / 状态。
3. 导航改为公共骨架；`.logo` 用 `<a>`，`.mark` 用 `<span aria-hidden="true">`。
4. 搜索输入补 `type="text"` 与 `aria-label="站内搜索"`。
5. 学校下拉保留原结构；`.cur` 改为 `<button type="button" class="cur">`，其 CSS 补 `font-family: inherit`。
6. 主体用 `<main class="wrap">`。
7. `.hero` 改为 `<section class="hero" aria-labelledby="hero-title">`；`h1` 加 `id="hero-title"`。
8. `.grid` 改为 `<section class="grid" aria-label="首页三栏内容">`；三个 `.panel` 改为 `<article class="panel">`。
9. `.notice` 改为 `<aside class="notice">`。
10. 页脚改为 `<footer class="footer">`，保留四个 `<span>`。
11. `.panel .more` 的 `float + 负 margin` 原样保留，加注释说明这是为了还原设计稿，学习要点中给出 flex 改法。
12. 链接目标：应用中心 → `app-center.html`，真题库 → `exam-lib.html`，校园社区 → `community.html`，注册 → `register.html`，登录 → `login.html`。

- [ ] **Step 3: 验证首页**

启动本地服务器：

```bash
cd study/02
python3 -m http.server 8765
```

另一个终端执行：

```bash
curl -s -o /dev/null -w "%{http_code} %{content_type}\n" http://127.0.0.1:8765/index.html
curl -s -o /dev/null -w "%{http_code} %{content_type}\n" http://127.0.0.1:8765/assets/tokens.css
```

Expected: 两行都是 `200`，第二行类型为 `text/css`。

- [ ] **Step 4: 截图对照**

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --hide-scrollbars \
  --window-size=1440,2200 \
  --screenshot=/tmp/study02-index.png \
  "file:///Users/zhengxueming/work/campus2.0/course/study/02/index.html"

"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --hide-scrollbars \
  --window-size=1440,2200 \
  --screenshot=/tmp/design-p1.png \
  "file:///Users/zhengxueming/work/campus2.0/course/design/P1-home.html"
```

用图片查看工具对比 `/tmp/study02-index.png` 与 `/tmp/design-p1.png`；布局、颜色、间距、文案应一致，允许学校下拉改为 button 带来的默认字体差异（已用 `font-family: inherit` 消除）。发现差异先修首页，再进入后续任务。

---

## Task 2: 应用中心

**Files:**
- Create: `study/02/app-center.html`
- Source: `design/P2-app-center.html`

- [ ] **Step 1: 生成页面**

按公共骨架与首页模板生成，保留 `design/P2-app-center.html` 全部内容与样式值。差异规则：

1. 导航：当前页 `应用中心` 加 `.on`；搜索 placeholder 为“搜小工具”；学校按钮移入导航（源文件在 nav 外）。
2. `<main class="wrap">` 内依次为 pagehead、pagesub、toolbar、cats、两个 sec-title + grid、idea。
3. `.pagehead` 改为 `<header class="pagehead">`。
4. toolbar 改为 `<form class="toolbar" action="#">`；输入补 `aria-label="搜索工具"`；搜索按钮 `type="submit"`。
5. 两个 `.grid` 改为 `<section class="grid" aria-label="热门工具">` 和 `<section class="grid" aria-label="更多工具">`；`.app` 改为 `<article class="app">`。
6. `.ico` 的行内背景色改为类：`.ico-nav`(`#EEF3FF`)、`.ico-team`(`#FBEAF0`)、`.ico-study`(`#E9F7EF`)、`.ico-life`(`#FDF5E6`)、`.ico-muted`(`#F1EFE8`)、`.ico-algo`(`#E1F5EE`)；在 `<style>` 中定义。
7. `.idea` 改为 `<aside class="idea">`。
8. 展开 CSS、分区注释；导航/卡片/标签数值照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/app-center.html
```

Expected: `200`。截图与 `design/P2-app-center.html` 对照，重点检查学校按钮位置（已统一到导航右侧）和图标底色。

---

## Task 3: 真题库

**Files:**
- Create: `study/02/exam-lib.html`
- Source: `design/P4-exam-lib.html`

- [ ] **Step 1: 生成页面**

1. 导航：当前页 `真题库` 加 `.on`；搜索 placeholder“搜科目，如「高等数学」”；学校按钮移入导航。
2. `.wrap` 使用 `display: grid; grid-template-columns: 220px 1fr; gap: 24px;`，内部改为 `<aside class="side">` + `<main class="main">`。
3. `.side` 的“上传真题”改为 `<a class="upbtn" href="exam-upload.html">`，CSS 补 `display:flex; align-items:center; justify-content:center; text-decoration:none;`。
4. `.qa` 改为 `<section class="qa" aria-labelledby="qa-title">`；`.qa .h` 改 `<h2 id="qa-title" class="h">`，CSS 的 margin/字号照抄。
5. exam 列表改为 `<section class="list" aria-label="真题列表">`；每条 `.exam` 改为 `<article class="exam">`。
6. 分页 `.pager` 改为 `<nav class="pager" aria-label="分页">`；保留 span 结构。
7. 展开 CSS、分区注释；渐变、sticky 侧栏、`.file` 尺寸等数值照抄。
8. 页面内链接：`exam-upload.html` 生效；侧栏条目保留 `div.item`，学习要点中说明可改为链接。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/exam-lib.html
```

Expected: `200`。截图对照 `design/P4-exam-lib.html`，重点检查两栏宽度、侧栏 sticky、渐变卡片、列表行对齐。

---

## Task 4: 上传真题

**Files:**
- Create: `study/02/exam-upload.html`
- Source: `design/P6-exam-upload.html`

- [ ] **Step 1: 生成页面**

1. 导航：当前页 `真题库` 加 `.on`；学校按钮已在 nav 内，把行内样式改为 `.school` 类。
2. 面包屑改为 `<nav class="crumb" aria-label="面包屑"><a href="exam-lib.html">真题库</a> / 上传真题</nav>`。
3. `.panel` 改为 `<form class="panel" action="#" method="get">`。
4. 每个字段使用 `<label for="...">` + `id`；文件字段使用 `<input type="file" id="file" hidden>` + `<label class="drop" for="file">`，`.drop` 补 `display:block`。
5. `.frow` 两列 Grid 保留；select 补 id。
6. `.aibox` 改为 `<section class="aibox" aria-labelledby="ai-title">`；`.aibox .h` 改为 `<h2 id="ai-title" class="h">`，字号/边距照抄。
7. 操作区：取消按钮 `type="button"`，提交按钮 `type="submit"`；保留 `.ghost` / `.primary`。
8. 删除全部行内 style，展开 CSS、分区注释；表单控件尺寸与 focus 颜色照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/exam-upload.html
```

Expected: `200`。截图对照 `design/P6-exam-upload.html`，重点检查 640px 表单宽度、两列字段、虚线拖拽区、AI 信息框。

---

## Task 5: 校园社区

**Files:**
- Create: `study/02/community.html`
- Source: `design/P7-community.html`

- [ ] **Step 1: 生成页面**

1. 导航：当前页 `校园社区` 加 `.on`；搜索 placeholder“搜帖子”；“＋ 发帖”保留 `.post`，改为 `<button type="button" class="post">`，CSS 补 `border:none; font-family:inherit;`；学校按钮移入导航。
2. `.wrap` 改为 `display:grid; grid-template-columns:230px 1fr; gap:24px;`；内部 `<aside class="side">` + `<section class="feed-column">`。
3. 侧栏链接 `<a href="#">` 原样保留；`.on` 保持“全部”。
4. topbar 的 tab 保留 div，补 `role="tablist"`/`role="tab"` 或保持原样；不引入 JS。
5. `.feed` 改为 `<section class="feed" aria-label="帖子列表">`；`.postcard` 改为 `<article class="postcard">`。
6. 头像 `<div class="avatar" aria-hidden="true">`；图片占位保留 `.img` div。
7. 帖子底部改为 `<footer class="foot">`。
8. 展开 CSS、分区注释；标签配色、侧栏 sticky、卡片 hover 数值照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/community.html
```

Expected: `200`。截图对照 `design/P7-community.html`，重点检查两栏宽度、侧栏 sticky、帖子卡片结构与标签颜色。

---

## Task 6: 个人中心

**Files:**
- Create: `study/02/profile.html`
- Source: `design/P10-profile.html`

- [ ] **Step 1: 生成页面**

1. 导航：搜索 placeholder“搜索”；学校按钮的行内样式改为 `.school` 类；`.me` 改为 `<a class="me" href="profile.html">`，CSS 补 `color:inherit; text-decoration:none;`。
2. `.wrap` 使用 `grid-template-columns:240px 1fr; gap:24px;`；左列 `<aside class="profile-column">`，右列 `<main>`。
3. `.pcard`、`.stats`、`.side` 保留；`.side a.on` 为“个人资料”。
4. 个人资料面板改为 `<form class="panel" action="#">`；昵称、学院、简介用 `<label for>` + `id`；学号/邮箱保留 `readonly`；select 的行内样式改为 `.field select`，数值照抄。
5. `#rule-note` 改为 `<aside class="rule-note">`，行内样式改为类。
6. 修改密码区 `.sec-pwd` 保留；密码输入补 `type="password"`。
7. “我上传的真题”“我发的帖子”“我的收藏”继续用 `<section class="panel">`；列表项改为 `<article>` 或保留 div，保持视觉。
8. 展开 CSS、分区注释；状态徽章 `.st-ok` / `.st-wait`、文件图标尺寸照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/profile.html
```

Expected: `200`。截图对照 `design/P10-profile.html`，重点检查 240px 左栏、统计条、表单两列、规则提示框。

---

## Task 7: 登录

**Files:**
- Create: `study/02/login.html`
- Source: `design/P11-login.html`

- [ ] **Step 1: 生成页面**

1. 无导航；保留 body 的 `min-height:100vh; display:flex; align-items:center; justify-content:center;`。
2. `.card` 改为 `<main class="card">`；`.logo` 用 div；`.sub` 用 `<p>`。
3. 用 `<form action="#">` 包裹两个字段、记住我、登录按钮。
4. 字段用 `<label for>` + `<input id>`；密码 `type="password"`；复选框补 `id` 并让 label 关联。
5. “忘记密码？”链接到 `forgot-password.html`；注册链接到 `register.html`；管理员入口链接到 `admin-console.html`。
6. `.divider` 保留伪元素实现；`.adminlink` 用 `<a>`。
7. 展开 CSS、分区注释；`box-sizing:border-box`、focus 颜色、卡片阴影数值照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/login.html
```

Expected: `200`。截图对照 `design/P11-login.html`，重点检查卡片居中、400px 宽度、分隔线、管理员入口虚线框。

---

## Task 8: 注册

**Files:**
- Create: `study/02/register.html`
- Source: `design/P12-register.html`

- [ ] **Step 1: 生成页面**

1. 无导航；body 居中规则照抄。
2. `.card` 改为 `<main class="card">`；用 `<form action="#">` 包裹所有字段和注册按钮。
3. 每个字段用 `<label for>` + `id`；select 的行内样式改为 `.field select`。
4. 验证码行 `.vrow` 保留 flex；按钮 `type="button"`。
5. 协议复选框用 `<input type="checkbox" id="agree">` + `<label for="agree" class="agree">`，保留协议链接。
6. `.frow` 两列 Grid 保留；展开 CSS、分区注释；输入框 height 44、focus 颜色照抄。
7. “直接登录”链接到 `login.html`。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/register.html
```

Expected: `200`。截图对照 `design/P12-register.html`，重点检查两列字段、验证码按钮、协议行。

---

## Task 9: 忘记密码

**Files:**
- Create: `study/02/forgot-password.html`
- Source: `design/P13-forgot.html`

- [ ] **Step 1: 生成页面**

1. 无导航；body 居中规则照抄。
2. `.card` 改为 `<main class="card">`；用 `<form action="#">` 包裹字段与按钮。
3. 步骤条改为 `<ol class="steps" aria-label="找回密码步骤">`，每个 `.step` 改为 `<li>`；CSS 补 `list-style:none; padding:0; margin:0;`；“重设密码”项加 `aria-current="step"`。
4. 邮箱输入保留 `readonly`，行内背景/文字色改为 `.field input[readonly]` 或 `.ro` 类。
5. 验证码行、密码字段补 `label for` + `id`。
6. “重设密码” `type="submit"`；“上一步”`type="button"`；保留 `.btn.ghost`。
7. “直接登录”链接到 `login.html`。
8. 展开 CSS、分区注释；步骤圆点状态色、按钮尺寸照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/forgot-password.html
```

Expected: `200`。截图对照 `design/P13-forgot.html`，重点检查步骤条、只读邮箱、两个按钮。

---

## Task 10: 后台工作台

**Files:**
- Create: `study/02/admin-console.html`
- Source: `design/P9-admin-console.html`

- [ ] **Step 1: 生成页面**

1. 深色顶栏 `.top` 改 `<header class="top">`；`.who` 用 `<span>`。
2. `.wrap` 保留 `grid-template-columns:190px 1fr; gap:22px;`；侧栏 `<nav class="side">`，右侧 `<main>`。
3. KPI 区 `<section class="kpis">`，每项 `<article class="kpi">`。
4. 各面板 `<section class="panel">`；标题行 `<header class="h">`。
5. 表格改为语义结构：`<table class="table"><thead><tr><th>…</th></tr></thead><tbody><tr><td>…</td></tr></tbody></table>`；CSS 的 `th/td/tr:last-child` 规则保持。
6. “后台口令管理”的行内样式改为类：`.panel-note`、`.pwd-form`、`.pwd-field`、`.pwd-input`、`.pwd-button`、`.pwd-hint`；数值照抄。
7. 口令表单用 `<form class="pwd-form" action="#">` + `<label for>`。
8. 展开 CSS、分区注释；表格边框、状态徽章、AI 行颜色照抄。

- [ ] **Step 2: 验证**

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8765/admin-console.html
```

Expected: `200`。截图对照 `design/P9-admin-console.html`，重点检查深色顶栏、190px 侧栏、四列 KPI、两张表格。

---

## Task 11: 编写《学习要点.md》

**Files:**
- Create: `study/02/学习要点.md`

- [ ] **Step 1: 写总览**

包含：

1. 打开方式：`open study/02/index.html` 或本地服务器。
2. 文件与页面对照表（与设计文档第 2 节一致）。
3. 推荐学习顺序：首页 → 登录/注册/忘记密码 → 应用中心 → 真题库 → 上传真题 → 校园社区 → 个人中心 → 后台工作台。
4. 公共基础：设计令牌、盒模型、Flex vs Grid、定位与层叠、选择器优先级、类名复用。

- [ ] **Step 2: 写逐页要点**

每页固定五段：

```markdown
## N. 页面名（文件名）

**对应设计稿：** `design/PX-xxx.html`

### 这页在练什么
一句话。

### HTML 结构要点
- 用了哪些语义标签，为什么。
- 表单/列表/表格的结构。

### CSS 要点
- 布局方式（Flex/Grid）与关键选择器。
- 颜色、尺寸如何复用 tokens。

### 建议阅读顺序
1. 先看 `<body>` 的区块划分。
2. 再看该区块对应的 `<style>` 规则。
3. 最后看 hover/focus 等状态。

### 动手练习
1. 具体改法 + 预期效果。
2. 具体改法 + 预期效果。
3. 具体改法 + 预期效果。
```

10 页全部覆盖，不能跳过。

- [ ] **Step 3: 写全站练习**

至少包含：

1. 给 `.grid` 加 `repeat(auto-fit, minmax(280px, 1fr))`，观察列数变化。
2. 给 `body` 加 `box-sizing` 规则，观察输入框宽度变化。
3. 把首页 `.panel .more` 的 float 改为 flex 布局。
4. 把重复的导航样式抽成 `assets/nav.css`。
5. 给可点击 div 加键盘可达性（改为 button/a，或补 tabindex + 键盘事件）。

---

## Task 12: 全站验证

**Files:**
- Verify: `study/02/*`

- [ ] **Step 1: 启动服务器并检查全部资源**

```bash
cd study/02
python3 -m http.server 8765
```

另一个终端：

```bash
for f in index.html app-center.html exam-lib.html exam-upload.html community.html profile.html login.html register.html forgot-password.html admin-console.html assets/tokens.css; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:8765/$f")
  echo "$code $f"
done
```

Expected: 11 行全部以 `200` 开头。

- [ ] **Step 2: 检查本地链接**

```bash
cd study/02
grep -ohE 'href="[^"]+"' *.html \
  | sed 's/^href="//; s/"$//' \
  | grep -vE '^(#|https?:|mailto:)' \
  | sort -u \
  | while read -r link; do
      [ -f "$link" ] || echo "BROKEN: $link"
    done
```

Expected: 无输出。

- [ ] **Step 3: 检查无 JavaScript 与行内样式**

```bash
cd study/02
grep -n "<script" *.html || echo "no script tags"
grep -n 'style="' *.html || echo "no inline styles"
```

Expected: `no script tags` 和 `no inline styles`。

- [ ] **Step 4: 逐页截图对照**

对 `index.html`、`app-center.html`、`exam-lib.html`、`exam-upload.html`、`community.html`、`profile.html`、`login.html`、`register.html`、`forgot-password.html`、`admin-console.html` 分别截图，与对应 `design/PX-*.html` 对照。发现差异记录并修正，直到布局、颜色、间距、文案一致（仅允许设计文档 5.2 节的差异）。

- [ ] **Step 5: 汇总结果**

输出：

- 10 个页面清单与 HTTP 状态；
- 链接检查结果；
- 截图对照结论；
- 已知差异（学校按钮位置、管理员入口链接）；
- 未提交说明（按约束不自动 commit）。
