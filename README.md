# campus2.0-course

校内网 2.0 · 课程资料仓库。

> 应用代码、部署配置和应用文档已拆分到独立应用仓库。  
> 本仓库只保留设计稿、课程材料和备课记录。

## 📐 UI 设计稿（design/）

15 页高保真设计（HTML），对应《需求文档 V0.4.1》。

**在线浏览（推荐）**：https://stone2005.github.io/campus2.0-course/design/

| 页面 | 说明 |
|---|---|
| P0-index | 设计总览（从这里开始看） |
| P1-home | 首页 |
| P2-app-center | 应用中心（百宝箱） |
| P3-app-detail | 企微导航条目详情 |
| P4-exam-lib | 真题库（内嵌 AI 问答入口） |
| P5-exam-qa | AI 问答展开态 |
| P6-exam-upload | 上传真题 |
| P7-community | 校园社区（6 版块） |
| P8-admin-login | 管理后台登录（按学校） |
| P9-admin-console | 管理后台工作台 |
| P10-profile | 个人中心 |
| P11-login | 登录 |
| P12-register | 注册 |
| P13-forgot | 忘记密码 |
| P14-guest-gate | 游客访问控制规范 |

## 📚 课程材料（study/）

| 周次 | 内容 |
|---|---|
| `study/01` | HTML / CSS 基础：页面结构、样式、知识点速查 |
| `study/02` | 静态页面还原：首页、应用中心、真题库、社区、登录注册等 |
| `study/03` | 动态页面与前后端交互：课件、讲义、逐页讲解、交互演示 |
| `study/04` | 全栈链路：从浏览器到 Nginx、Node、MySQL，含讲解稿和 PPT 构建脚本 |
| `study/05` | 从新服务器到上线：Ubuntu 24 部署实战课件 |
| `study/06` | AI 应用与 Agent：Agent 使用、Skills/MCP、RAG 问答与校园新闻模块 |

### 重点文件

- `study/01/HTML-CSS基础.pptx`
- `study/02/学习要点.md`
- `study/03/动态页面与前后端交互.pptx`
- `study/03/第3周讲义.md`
- `study/04/第4周-全栈链路.pptx`
- `study/04/第4周-讲解稿.md`
- `study/05/从新服务器到上线-后台部署实战.pptx`
- `study/06/第6周-AI应用与Agent.pptx`
- `study/06/第6周-AI应用与Agent-讲解稿.md`

## 🛠 课件生成脚本

部分 PPT 由 Python 脚本生成：

- `study/04/build/`：第 4 周 PPT 构建、主题、内容拆分和 QA
- `study/05/build/`：部署实战 PPT 构建
- `study/06/build/`：AI 应用与 Agent PPT 构建和 QA

预览图属于本地生成物，不提交到仓库；如需生成，可通过 `PREVIEW_DIR` 指定仓库外目录：

```bash
cd study/04/build
PREVIEW_DIR=../../../../local/preview/week04 python3 render_preview.py
```

## 👀 本地查看

```bash
git clone https://github.com/stone2005/campus2.0-course.git
open design/P0-index.html
```

`study/01` 和 `study/02` 的 HTML 页面可以直接用浏览器打开；`study/03` 的演示页建议通过本地静态服务器访问。

## 📁 仓库边界

本仓库只包含：

```text
design/     UI 设计稿
study/      课程材料
docs/       备课计划与设计记录
```

以下内容在独立的应用仓库或仓库外的本地目录中，不在本仓库：

- 应用前端和后端源码
- Nginx / systemd / 发布脚本
- 需求、架构、部署等应用文档
- 上传文件、数据库备份、发布包、日志

## 说明

- 设计令牌：`design/tokens.css`，颜色、圆角、布局的教学基准
- 本仓库是课程资料仓库，不是应用生产仓库
