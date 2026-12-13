/* =========================================================================
 * 顶部导航的当前用户显示
 * -------------------------------------------------------------------------
 * - 隐藏「登录 / 注册」入口
 * - 右侧显示当前用户昵称，点击进入 profile-d.html
 * - 非首页的学校按钮同步显示当前用户学校
 * ========================================================================= */
(function () {
  'use strict';

  function getCurrentUser() {
    if (window.currentUser) return window.currentUser;
    if (window.CampusAuth) return window.CampusAuth.getCurrentUser();
    return null;
  }

  function createLogoutButton() {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'nav-logout';
    button.textContent = '退出';
    button.addEventListener('click', function () {
      if (window.CampusAuth) window.CampusAuth.logout();
      window.location.replace('login-d.html');
    });
    return button;
  }

  function render() {
    var user = getCurrentUser();
    if (!user) return;

    var nav = document.querySelector('.nav');
    if (!nav) return;

    var name = user.nickname || user.email || '我的';

    // 已登录时不再显示登录 / 注册入口
    document.querySelectorAll('.login, .reg').forEach(function (el) {
      el.style.display = 'none';
    });

    // 除首页（带下拉菜单）外，右上角学校按钮显示当前用户学校
    var school = nav.querySelector('.school');
    if (school && !school.querySelector('.menu') && user.school) {
      school.textContent = '🏫 ' + user.school + ' ▾';
    }

    // 个人中心页已有 .me，直接更新
    var me = nav.querySelector('.me');
    if (me) {
      var nameEl = me.querySelector('.me-name');
      if (nameEl) nameEl.textContent = name;

      var avatar = me.querySelector('.avatar');
      if (avatar) avatar.textContent = Array.from(name)[0] || '👤';

      me.href = 'profile-d.html';

      if (!nav.querySelector('.nav-logout')) {
        me.insertAdjacentElement('afterend', createLogoutButton());
      }
      return;
    }

    // 其它页面：在右上角追加昵称链接和退出按钮
    var link = nav.querySelector('.nav-user');
    if (!link) {
      link = document.createElement('a');
      link.className = 'nav-user';
      link.href = 'profile-d.html';
      link.title = '个人资料';

      if (school) school.insertAdjacentElement('afterend', link);
      else nav.append(link);
    }

    link.textContent = name;

    if (!nav.querySelector('.nav-logout')) {
      link.insertAdjacentElement('afterend', createLogoutButton());
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', render);
  } else {
    render();
  }
})();
