/* =========================================================================
 * 第 3 周 Demo · Mini 社区
 * -------------------------------------------------------------------------
 * 这一份文件里演示本周的四件事：
 *   ① DOM 渲染：列表由数据驱动，没有一条帖子写死在 HTML 里
 *   ② 事件监听：submit / input / change / click（含事件委托）
 *   ③ 表单处理：FormData 取值 + 自定义校验 + 错误提示节点
 *   ④ 假后台 + 异步：Promise / async-await，取到返回再更新页面
 *
 * 阅读顺序：① 数据层 store → ② 假后台 api → ③ 渲染层 render → ④ 事件层 events
 *
 * 小提示：所有代码都放在一个 IIFE（立即执行函数）里，
 *        这样可以避免变量泄漏到全局作用域，和别的脚本打架。
 * ========================================================================= */

(function () {
  'use strict';

  /* =======================================================================
   * 工具函数
   * ===================================================================== */

  // $ '#id'  → 取单个元素；$$ '.cls' → 取一堆（已转成真正的数组）
  const $  = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  // 把时间戳格式化成「刚刚 / N 分钟前 / MM-DD」
  function formatTime(ts) {
    const diff = Date.now() - ts;
    if (diff < 60 * 1000) return '刚刚';
    if (diff < 60 * 60 * 1000) return Math.floor(diff / 60000) + ' 分钟前';
    if (diff < 24 * 60 * 60 * 1000) return Math.floor(diff / 3600000) + ' 小时前';
    const d = new Date(ts);
    return `${d.getMonth() + 1}-${String(d.getDate()).padStart(2, '0')}`;
  }

  /* =======================================================================
   * ① 数据层：localStorage（本周的「假数据库」）
   * ===================================================================== */

  const KEY = 'campus.posts';

  function loadPosts() {
    try {
      // localStorage 只能存字符串，所以要 JSON.parse 回来
      // ?? [] 是「取不到就给个空数组」的兜底写法（第一次打开页面时是 null）
      return JSON.parse(localStorage.getItem(KEY)) ?? [];
    } catch (err) {
      // 数据被手改坏了，JSON.parse 会抛异常，这里兜住，别让整个页面挂掉
      console.error('本地数据读取失败，已重置：', err);
      return [];
    }
  }

  function savePosts(list) {
    localStorage.setItem(KEY, JSON.stringify(list));
  }

  // 第一次打开页面时给几条种子数据，方便观察效果
  function seedIfEmpty() {
    if (loadPosts().length > 0) return;
    const now = Date.now();
    savePosts([
      { id: now - 3, author: '小明', section: '二手闲置', title: '出一台九成新显示器',
        body: '24 寸，买了一年，搬家不方便带走，自提 300。', likes: 2, createdAt: now - 300000 },
      { id: now - 2, author: '阿华', section: '失物招领', title: '三教捡到一个蓝色水杯',
        body: '星期三下午在三教 302 捡到，联系我去拿。', likes: 0, createdAt: now - 7200000 },
      { id: now - 1, author: '小林', section: '学习互助', title: '组队刷数据结构期末题',
        body: '想找两个人一起复盘红黑树和 B+ 树，晚上图书馆三楼。', likes: 5, createdAt: now - 86400000 },
    ]);
  }

  /* =======================================================================
   * ② 假后台：用 Promise 模拟一个「忙了几百毫秒」的服务器
   * ---------------------------------------------------------------------
   * 统一的返回格式：{ ok: boolean, data?: any, message?: string }
   * 这样做的好处：第 4 周换成真后台时，调用方的代码一行都不用改。
   * ===================================================================== */

  // Promise：一个「承诺将来给结果」的对象
  function delay(ms = 400) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }

  const api = {
    // 查询列表
    async listPosts() {
      await delay(300);                                  // 假装网络花了 300ms
      return { ok: true, data: loadPosts() };
    },

    // 新增一条
    async createPost(post) {
      await delay(500);                                  // 假装服务器处理了一下

      // 服务端这一层的校验（前端校验可以被绕过，所以这里永远要有）
      if (!post.title || post.title.trim().length < 2) {
        return { ok: false, message: '标题至少 2 个字' };
      }
      if (!post.body || post.body.trim().length < 5) {
        return { ok: false, message: '正文至少 5 个字' };
      }

      const list = loadPosts();
      const saved = {
        id: Date.now(),                                  // 临时方案：时间戳当主键
        author: post.author.trim(),
        section: post.section,
        title: post.title.trim(),
        body: post.body.trim(),
        likes: 0,
        createdAt: Date.now(),
      };
      list.unshift(saved);                               // 新的放最前面
      savePosts(list);
      return { ok: true, data: saved };
    },

    // 点赞
    async likePost(id, delta) {
      await delay(120);
      const list = loadPosts();
      const item = list.find(p => String(p.id) === String(id));   // 注意类型一致
      if (!item) return { ok: false, message: '帖子不存在' };
      item.likes = Math.max(0, item.likes + delta);
      savePosts(list);
      return { ok: true, data: item };
    },

    // 删除
    async deletePost(id) {
      await delay(200);
      const list = loadPosts().filter(p => String(p.id) !== String(id));
      savePosts(list);
      return { ok: true };
    },
  };

  /* =======================================================================
   * ③ 渲染层：把数据画成 DOM（只负责「画」，不做业务判断）
   * ===================================================================== */

  // 当前页面状态：全量数据 + 搜索条件
  const state = {
    posts: [],
    keyword: '',
    section: '',
  };

  function renderTip(type, text) {
    const tip = $('#tip');
    if (!text) { tip.hidden = true; return; }
    tip.hidden = false;
    tip.className = 'tip ' + type;      // info / success / error
    tip.textContent = text;             // ← 用 textContent，不用 innerHTML
  }

  // 一条数据 → 一个 <li> 节点
  function buildPostNode(post) {
    const li = document.createElement('li');
    li.className = 'post';
    li.dataset.id = post.id;            // 把主键挂在节点上，点赞/删除时要用

    const title = document.createElement('h3');
    title.textContent = post.title;     // ★ 用户输入一律 textContent，防 XSS

    const body = document.createElement('p');
    body.className = 'body';
    body.textContent = post.body;

    const meta = document.createElement('div');
    meta.className = 'meta';

    const tag = document.createElement('span');
    tag.className = 'tag';
    tag.textContent = post.section;

    const info = document.createElement('span');
    info.textContent = `${post.author} · ${formatTime(post.createdAt)}`;

    const ops = document.createElement('div');
    ops.className = 'ops';

    const likeBtn = document.createElement('button');
    likeBtn.className = 'like';
    likeBtn.type = 'button';
    likeBtn.textContent = `👍 ${post.likes}`;
    likeBtn.dataset.act = 'like';       // 事件委托里靠这个属性判断点了什么

    const delBtn = document.createElement('button');
    delBtn.className = 'del';
    delBtn.type = 'button';
    delBtn.textContent = '删除';
    delBtn.dataset.act = 'delete';

    ops.append(likeBtn, delBtn);
    meta.append(tag, info, ops);
    li.append(title, body, meta);
    return li;
  }

  function renderPosts(list) {
    const feed = $('#feed');
    feed.innerHTML = '';                // ① 先清空，保证「同一份数据渲染两次结果一样」（幂等）

    $('#count').textContent = `共 ${list.length} 条`;

    if (list.length === 0) {            // ② 空状态，别让玩家对着一块白板发呆
      // 「一条都没有」和「搜不到」是两种状态，提示要不一样
      const filtered = state.keyword.trim() !== '' || state.section !== '';
      const empty = document.createElement('li');
      empty.className = 'empty';
      empty.textContent = filtered
        ? '没有找到相关内容，换个关键词试试'
        : '还没有帖子，来发第一条吧';
      feed.append(empty);
      return;
    }

    // ③ 数据 → 节点：一条数据一个 li
    list.forEach(post => feed.append(buildPostNode(post)));
  }

  // 按关键词 + 版块过滤后重新渲染
  function applyFilter() {
    const kw = state.keyword.trim().toLowerCase();
    const list = state.posts.filter(p => {
      const matchKw = kw === ''
        || p.title.toLowerCase().includes(kw)
        || p.body.toLowerCase().includes(kw);
      const matchSec = state.section === '' || p.section === state.section;
      return matchKw && matchSec;
    });
    renderPosts(list);
  }

  /* =======================================================================
   * 表单校验
   * ===================================================================== */

  // 规则写成一张表：[判断函数, 错误提示]
  const rules = {
    author: [[v => v.trim().length >= 2 && v.trim().length <= 16, '昵称需 2-16 个字符']],
    title:  [[v => v.trim().length >= 2, '标题至少 2 个字']],
    body:   [
      [v => v.trim().length >= 5, '正文至少 5 个字'],
      [v => v.trim().length <= 200, '正文不能超过 200 字'],
    ],
  };

  function validate(data) {
    const errors = {};
    for (const [field, checks] of Object.entries(rules)) {
      for (const [test, msg] of checks) {
        if (!test(data[field] ?? '', data)) {
          errors[field] = msg;          // 一个字段只提示第一条错误就够了
          break;
        }
      }
    }
    return errors;
  }

  function clearErrors() {
    $$('.err').forEach(n => n.remove());
    $$('#postForm .invalid').forEach(n => n.classList.remove('invalid'));
  }

  function showErrors(errors) {
    clearErrors();
    for (const [field, msg] of Object.entries(errors)) {
      const input = $(`#postForm [name="${field}"]`);
      if (!input) continue;
      input.classList.add('invalid');
      const tip = document.createElement('p');
      tip.className = 'err';
      tip.textContent = msg;            // ★ 提示语也是用户输入相关的，用 textContent
      input.closest('.field').append(tip);
    }
    // 焦点跳到第一个出错的字段，体验立刻不一样
    const first = $('#postForm .invalid');
    if (first) first.focus();
  }

  /* =======================================================================
   * ④ 事件层：所有 addEventListener 集中在这里，方便对照。
   *
   * 小知识（本周最难的坑）：
   *   下面这段代码如果写成
   *     $$('.like').forEach(btn => btn.addEventListener('click', ...))
   *   那么「新发出来的帖子」的点赞按钮是没反应的——因为它绑定时还不存在。
   *   解决办法是「事件委托」：监听绑在不会消失的父元素 #feed 上，
   *   靠 e.target.closest() 找到真正被点的东西。
   * ===================================================================== */

  function bindEvents() {
    // ---- 表单提交 ----
    $('#postForm').addEventListener('submit', async e => {
      e.preventDefault();               // ★ 不写这句，页面会刷新/跳转，全部白搭

      const form = e.currentTarget;
      // FormData 一次拿到全部字段（前提是每个字段都有 name 属性！）
      const data = Object.fromEntries(new FormData(form));

      const errors = validate(data);
      if (Object.keys(errors).length > 0) {
        showErrors(errors);
        renderTip('error', '请先修正表单中的错误');
        return;
      }
      clearErrors();

      const btn = $('#submitBtn');
      btn.disabled = true;              // 防止连点两次
      btn.textContent = '发布中…';
      renderTip('info', '正在提交…');      // UI 状态 ①：加载中

      try {
        const res = await api.createPost(data);     // ★ await 忘了写，拿到的是 Promise

        if (!res.ok) {                              // UI 状态 ③：失败
          renderTip('error', res.message || '提交失败，请重试');
          return;
        }

        renderTip('success', '发布成功！');           // UI 状态 ②：成功
        form.reset();
        // keepTip=true：重新拉数据时不要把「发布成功」这句提示冲掉
        await refresh(true);
        setTimeout(() => renderTip('', ''), 2500);   // 2.5 秒后自动收起提示
      } catch (err) {
        // 网络异常、代码异常都会走到这里
        console.error('发布失败：', err);
        renderTip('error', '出了点问题，请稍后再试');
      } finally {
        // 不管成功还是失败，按钮都要恢复可用 —— 所以写在这里，不要写两遍
        btn.disabled = false;
        btn.textContent = '发布';
      }
    });

    // ---- 清空 ----
    $('#resetBtn').addEventListener('click', () => {
      $('#postForm').reset();
      clearErrors();
      renderTip('', '');
    });

    // ---- 实时搜索：一定要用 input 事件，不是 change ----
    // change 要等输入框失焦才触发，体验完全不同
    let timer = null;
    $('#kw').addEventListener('input', e => {
      const value = e.target.value;
      clearTimeout(timer);
      timer = setTimeout(() => {                    // 300ms 防抖：别每敲一个字就算一遍
        state.keyword = value;
        applyFilter();
      }, 300);
    });

    // ---- 版块筛选 ----
    $('#filter').addEventListener('change', e => {
      state.section = e.target.value;
      applyFilter();
    });

    // ---- 列表内的点赞 / 删除：事件委托 ----
    $('#feed').addEventListener('click', async e => {
      const btn = e.target.closest('button[data-act]');   // 从被点的元素往上找最近的按钮
      if (!btn) return;                                   // 点的不是操作按钮，忽略

      const li = btn.closest('.post');
      if (!li) return;
      const id = li.dataset.id;                            // 建列表时挂上的主键

      if (btn.dataset.act === 'like') {
        const res = await api.likePost(id, 1);
        if (!res.ok) return renderTip('error', res.message);
        const likeBtn = $('.like', li);
        likeBtn.textContent = `👍 ${res.data.likes}`;
        // 顺手同步一下内存里的数据，避免下次重渲染时数字回退
        const item = state.posts.find(p => String(p.id) === String(id));
        if (item) item.likes = res.data.likes;
      }

      if (btn.dataset.act === 'delete') {
        if (!confirm('确定要删除这条帖子吗？')) return;
        const res = await api.deletePost(id);
        if (!res.ok) return renderTip('error', res.message);
        renderTip('success', '已删除');
        await refresh(true);
        setTimeout(() => renderTip('', ''), 2000);
      }
    });
  }

  /* =======================================================================
   * 启动：拉数据 → 渲染
   * ===================================================================== */

  // keepTip = true 表示「这次刷新不要动顶部提示」，用于刚操作成功后的静默刷新
  async function refresh(keepTip = false) {
    if (!keepTip) renderTip('info', '加载中…');
    try {
      const res = await api.listPosts();
      if (!res.ok) throw new Error(res.message);
      state.posts = res.data;
      if (!keepTip) renderTip('', '');
      applyFilter();
    } catch (err) {
      console.error(err);
      renderTip('error', '帖子加载失败');
    }
  }

  // DOMContentLoaded：HTML 解析完成时触发（不等图片加载完）
  // 所有初始化代码都从这里开始，是最稳妥的写法
  document.addEventListener('DOMContentLoaded', () => {
    seedIfEmpty();
    bindEvents();
    refresh();
  });

})();
