# demo：Mini 社区（第 3 周可运行示例）

这是一个**能直接跑起来**的最小示例，把本周四个知识点串在一页里：

| 知识点 | 在哪里看代码 |
|---|---|
| ① DOM 渲染（数据 → 页面） | `js/app.js` 的「渲染层」，`buildPostNode` / `renderPosts` |
| ② 事件监听（含事件委托） | `js/app.js` 的「事件层」，`#postForm` submit、`#feed` click 委托 |
| ③ 表单处理 + 校验 | `rules` / `validate` / `showErrors` / `clearErrors` |
| ④ 假后台 + 异步 + localStorage | `delay` / `api.*` / `loadPosts` / `savePosts` |

## 一、怎么跑

```bash
cd study/03/demo
python3 -m http.server 8000
# 打开 http://localhost:8000/
```

> **必须用 localhost，不要双击 html 用 `file://` 打开。**
> `file://` 下 localStorage 行为怪异，等第 4 周开始真的发请求时会被浏览器直接拦住。
> 从现在起养成习惯：**网页永远用本地服务器打开**。

## 二、先看什么（按顺序做四件事）

1. 什么都不填，直接点「发布」→ 三条红色错误提示出现，焦点自动跳到第一个出错字段
2. 填好再点「发布」→ 按钮变灰显示「发布中…」，约 0.5 秒后新帖子出现在列表最上方（**页面没有刷新**）
3. 在搜索框输入帖子标题里的一个词 → 列表实时变少；输入乱码 → 出现空状态提示
4. **刷新页面** → 刚才发的帖子还在（数据存在 localStorage）

打开 DevTools → Application → Local Storage → `campus.posts`，能看到原始 JSON 数据。

## 三、动手改这三条（改完再看讲义，理解会快一倍）

**① 关掉 `preventDefault`，看会怎样**

把 `js/app.js` 里 submit 监听的第一行注释掉：

```js
// e.preventDefault();
```

重新提交，你会发现：页面要么跳转要么刷新，刚才的操作全白费。
**这一条记住了，表单就算入门了。**

**② 把事件委托改回逐个绑定**

在 delete 的实现旁尝试：

```js
// 试试这样写，然后点「新发布出来的帖子」的删除按钮
$$('.del').forEach(b => b.addEventListener('click', () => b.closest('.post').remove()));
```

会发现：**只有原本就在页面上的帖子有反应，新发的没有**。
这就是本周唯一需要背的结论：**动态元素的监听要绑在不会消失的祖先上。**

**③ 给 `.post` 加一个「回复数」字段**

要改四处：`index.html` 的表单加输入框 → `rules` 加校验规则 → `api.createPost` 里存下来 → `buildPostNode` 里画出来。
能独立做完这四处，说明整条链路你已经通了。

## 四、目录说明

```
demo/
├── index.html      结构：一个 form、一个搜索栏、一个空 ul#feed
├── style.css       样式（本周重点不在这里）
└── js/
    └── app.js      全部逻辑，分四层：store → api → render → events
```

> 第 4 周这份 `app.js` 会被拆成三个文件（`store.js` / `api.js` / `app.js`），
> 到时候真后台一来，只改 `api.js` 里那五个函数就够了。现在这版是为了便于一次读完。

## 五、和下周的关系

现在：

```js
async listPosts() {
  await delay(300);                          // 假装在忙
  return { ok: true, data: loadPosts() };    // 从 localStorage 取
}
```

第 4 周（真的 Node.js 服务起来之后）：

```js
async listPosts() {
  const r = await fetch('/api/posts');
  return { ok: r.ok, data: await r.json() };
}
```

**页面上的其它代码一行都不用动。** 这就是这周特意留的「接缝」。
