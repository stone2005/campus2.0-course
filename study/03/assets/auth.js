/* =========================================================================
 * 校内网 2.0 · 登录态模拟
 * -------------------------------------------------------------------------
 * 账号数据：campus.accounts（由 register-d.html 写入）
 * 会话数据：campus.auth.sessions = { [token]: { userId, createdAt } }
 * 当前 token：campus.auth.token
 *
 * 说明：这是课程演示用的假登录，hash 只是简单散列，不能用于真实项目。
 * ========================================================================= */
(function () {
  'use strict';

  var ACCOUNTS_KEY = 'campus.accounts';
  var SESSIONS_KEY = 'campus.auth.sessions';
  var TOKEN_KEY = 'campus.auth.token';

  function readJSON(key, fallback) {
    try {
      var value = JSON.parse(localStorage.getItem(key));
      return value == null ? fallback : value;
    } catch (err) {
      console.error('读取 ' + key + ' 失败：', err);
      return fallback;
    }
  }

  function writeJSON(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
  }

  function loadAccounts() {
    var value = readJSON(ACCOUNTS_KEY, []);
    return Array.isArray(value) ? value : [];
  }

  // 演示用的简单散列；真实项目请使用服务端加盐哈希
  function hashPassword(password) {
    var hash = 5381;
    for (var i = 0; i < password.length; i++) {
      hash = ((hash << 5) + hash + password.charCodeAt(i)) >>> 0;
    }
    return 'h' + hash.toString(16);
  }

  function publicUser(account) {
    if (!account) return null;

    var user = {};
    for (var key in account) {
      if (Object.prototype.hasOwnProperty.call(account, key) && key !== 'passwordHash') {
        user[key] = account[key];
      }
    }
    return user;
  }

  function createToken() {
    if (window.crypto && typeof window.crypto.randomUUID === 'function') {
      return window.crypto.randomUUID();
    }
    return 'tok-' + Date.now() + '-' + Math.random().toString(36).slice(2, 10);
  }

  function getToken() {
    return localStorage.getItem(TOKEN_KEY) || '';
  }

  // 用 token 查询当前用户：token → session → 账号
  function getCurrentUser() {
    var token = getToken();
    if (!token) return null;

    var sessions = readJSON(SESSIONS_KEY, {});
    var session = sessions[token];
    if (!session) return null;

    var accounts = loadAccounts();
    var account = accounts.find(function (item) {
      return String(item.id) === String(session.userId);
    });

    return publicUser(account);
  }

  function login(accountValue, password) {
    var account = String(accountValue || '').trim();
    if (!account) return { ok: false, message: '请输入学号或邮箱' };

    // 密码校验暂时关闭，后续启用时恢复以下逻辑：
    // if (!password) return { ok: false, message: '请输入密码' };
    // if (!user.passwordHash) return { ok: false, message: '该账号缺少密码信息，请重新注册' };
    // if (user.passwordHash !== hashPassword(password)) return { ok: false, message: '密码不正确' };

    var accounts = loadAccounts();
    var lowered = account.toLowerCase();

    var user = accounts.find(function (item) {
      return (item.studentId && item.studentId === account) ||
             (item.email && item.email.toLowerCase() === lowered);
    });

    if (!user) {
      return { ok: false, message: '账号不存在，请先注册' };
    }

    var token = createToken();
    var sessions = readJSON(SESSIONS_KEY, {});
    sessions[token] = { userId: user.id, createdAt: Date.now() };
    writeJSON(SESSIONS_KEY, sessions);
    localStorage.setItem(TOKEN_KEY, token);

    return { ok: true, token: token, user: publicUser(user) };
  }

  // 修改当前用户的账号信息（昵称、学校、学历等）
  function updateCurrentUser(patch) {
    var user = getCurrentUser();
    if (!user) return { ok: false, message: '未登录' };

    var accounts = loadAccounts();
    var account = accounts.find(function (item) {
      return String(item.id) === String(user.id);
    });
    if (!account) return { ok: false, message: '账号不存在' };

    Object.keys(patch || {}).forEach(function (key) {
      if (key === 'id' || key === 'passwordHash') return;
      account[key] = patch[key];
    });

    writeJSON(ACCOUNTS_KEY, accounts);

    var updated = publicUser(account);
    window.currentUser = updated;

    // 同步注册页曾经写入的 campus.user 缓存
    try {
      var cached = JSON.parse(localStorage.getItem('campus.user'));
      if (cached && String(cached.id) === String(account.id)) {
        localStorage.setItem('campus.user', JSON.stringify(updated));
      }
    } catch (err) {
      console.error('同步本地用户缓存失败：', err);
    }

    return { ok: true, user: updated };
  }

  function logout() {
    var token = getToken();
    if (token) {
      var sessions = readJSON(SESSIONS_KEY, {});
      delete sessions[token];
      writeJSON(SESSIONS_KEY, sessions);
    }
    localStorage.removeItem(TOKEN_KEY);
  }

  // 页面进入时调用：查不到用户就提示并跳转登录页
  function requireAuth() {
    var user = getCurrentUser();
    if (!user) {
      alert('未登录，请先登录');
      window.location.replace('login-d.html');
      return null;
    }
    window.currentUser = user;
    return user;
  }

  window.CampusAuth = {
    getCurrentUser: getCurrentUser,
    requireAuth: requireAuth,
    login: login,
    logout: logout,
    updateCurrentUser: updateCurrentUser,
    hashPassword: hashPassword,
    publicUser: publicUser
  };
})();
