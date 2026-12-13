import pathlib
import sys

from pptx import Presentation
from pptx.enum.text import PP_ALIGN

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import theme as T
import helpers as H

OUT = pathlib.Path(__file__).resolve().parents[1] / '从新服务器到上线-后台部署实战.pptx'


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 12.2, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.7, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


def _header(slide, page, total, label='后台部署实战'):
    H.add_base(slide, page, total, label)


# ---------------------------------------------------------------- 1 封面
def draw_cover(slide, spec):
    H.add_rect(slide, 0, 0, 13.333, 7.5, fill=T.WHITE)
    H.add_rect(slide, 0, 0, 0.14, 7.5, fill=T.BLUE)
    H.add_text(slide, 0.75, 0.65, 8.5, 0.3, '校园 2.0 · 从开发机到公网访问', 13.0, T.BODY)
    H.add_text(slide, 0.75, 1.15, 8.6, 1.9,
               '从一台新服务器\n到可访问的网站', 42.0, T.DARK_BLUE, bold=True, spacing=1.08)
    H.add_text(slide, 0.78, 3.25, 8.4, 0.4,
               'Ubuntu 24 后台部署实战 · 零基础版', 16.0, T.MID_BLUE)
    H.add_rect(slide, 0.78, 3.75, 1.0, 0.04, fill=T.BLUE)
    H.add_text(slide, 0.78, 4.0, 7.8, 0.9,
               '把课堂上的代码、配置、数据库和进程，\n放到一台真实的 Linux 服务器上。',
               13.5, T.BODY, spacing=1.3)
    tags = [
        ('Ubuntu 24.04', T.BLUE),
        ('Nginx', T.MID_BLUE),
        ('Node.js 24', T.DARK_BLUE),
        ('MySQL 8.0', T.rgb('70AD47')),
    ]
    x = 0.78
    for text, color in tags:
        H.add_pill(slide, x, 5.35, 1.75, 0.36, text, fill=color, size=10.0)
        x += 1.95

    H.add_round_rect(slide, 9.35, 1.3, 3.25, 4.7, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 9.6, 1.5, 2.8, 0.3, '六站 + 拓展', 13.0, T.DARK_BLUE, bold=True)
    steps = ['准备', '环境', '数据', '应用', '入口', '验收']
    y = 2.0
    for idx, text in enumerate(steps, 1):
        H.add_pill(slide, 9.6, y, 0.36, 0.3, f'{idx}', fill=T.BLUE, size=9.0)
        H.add_text(slide, 10.08, y - 0.01, 2.2, 0.3, text, 11.5, T.TEXT)
        y += 0.58
    H.add_text(slide, 9.6, 5.55, 2.8, 0.3, '每站都回答：做什么、为什么', 8.8, T.MUTED)

    H.add_text(slide, 0.78, 6.75, 11.8, 0.3,
               '目标：下课时，你能独立把一套 Web 应用部署到一台新服务器，并知道出问题先看哪里。',
               10.5, T.MUTED)


# ---------------------------------------------------------------- 2 路线图
def draw_goals(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '今天只做一件事：把代码变成别人能访问的服务',
                '三个问题 + 六个站 + 拓展，先看地图再动手', )
    cards = [
        ('1', '做什么', '把代码、配置、数据、进程放到正确的位置'),
        ('2', '为什么', '每一步命令解决什么问题，不理解就不敲'),
        ('3', '出问题', '先定位在哪一层：Nginx、Node、MySQL、权限'),
    ]
    for idx, (num, title, desc) in enumerate(cards):
        x = 0.55 + idx * 4.0
        H.add_round_rect(slide, x, 1.8, 3.8, 1.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.16, 1.95, 0.38, 0.28, num, fill=T.BLUE, size=9.0)
        H.add_text(slide, x + 0.65, 1.95, 3.0, 0.3, title, 13.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 2.45, 3.45, 0.75, desc, 9.6, T.BODY, spacing=1.2)

    H.add_text(slide, 0.55, 3.65, 6.0, 0.3, '六个站 + 拓展', 13.0, T.DARK_BLUE, bold=True)
    steps = [
        ('01', '准备', '服务器、端口、账号'),
        ('02', '环境', 'Nginx、Node、目录'),
        ('03', '数据', 'MySQL、建库建用户'),
        ('04', '应用', '发布包、.env、依赖、迁移'),
        ('05', '入口', 'systemd、Nginx、HTTPS'),
        ('06', '验收', '验证、日志、备份、回滚'),
    ]
    for idx, (num, title, desc) in enumerate(steps):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.0
        y = 4.05 + row * 1.1
        H.add_round_rect(slide, x, y, 3.8, 0.95, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.12, y + 0.12, 0.45, 0.26, num, fill=T.BLUE, size=8.6)
        H.add_text(slide, x + 0.68, y + 0.1, 1.4, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.68, y + 0.42, 2.95, 0.3, desc, 9.0, T.BODY)
    _takeaway(slide, '部署的主线：用户 → Nginx → Node → MySQL；再把日志、备份、回滚补齐。')


# ---------------------------------------------------------------- 3 部署是什么
def draw_what(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '部署到底在做什么？', '不是“把文件传上去”，而是让四样东西在服务器上成立')
    rows = [
        ['维度', '开发机', '服务器（生产）'],
        ['运行', 'npm run dev，前台，改完重启', 'systemd 后台运行，开机自启'],
        ['数据', '本机或 Docker MySQL', '独立 MySQL，只监听本机'],
        ['访问', 'localhost，只有自己', '公网 IP / 域名，所有人'],
        ['配置', 'server/.env，可有默认值', '/srv/campus2.0/.env，密钥必填'],
        ['日志', '终端直接看', 'journald + Nginx 日志文件'],
    ]
    H.add_table(slide, 0.55, 1.85, 7.3, 3.7, rows, [1.2, 2.9, 3.2], font_size=9.2)

    boxes = [
        ('代码', 'web/ server/', '从发布包来'),
        ('配置', '.env', '密钥与数据库'),
        ('数据', 'MySQL + uploads', '表和文件'),
        ('进程', 'systemd + Nginx', '常驻与入口'),
    ]
    for idx, (title, value, note) in enumerate(boxes):
        col, row = idx % 2, idx // 2
        x = 8.15 + col * 2.4
        y = 1.9 + row * 1.75
        H.add_round_rect(slide, x, y, 2.25, 1.55, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.12, 1.95, 0.3, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.15, y + 0.52, 1.95, 0.3, value, 9.5, T.TEXT, font=T.MONO)
        H.add_text(slide, x + 0.15, y + 0.92, 1.95, 0.4, note, 8.6, T.BODY)

    H.add_text(slide, 0.55, 5.75, 11.9, 0.45,
               '四件事都成立，网站才“活着”；再加三件事：入口（Nginx）、观测（日志）、恢复（备份）。',
               11.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '开发是厨房试菜，部署是开门营业：代码、配置、数据、进程缺一不可。')


# ---------------------------------------------------------------- 4 架构图
def draw_arch(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '目标架构：用户只认识 Nginx',
                '浏览器 → Nginx:443 → Node:3100 → MySQL:3306；上传文件单独放')

    def box(x, y, w, h, title, sub, color=T.BLUE, text_color=T.WHITE):
        H.add_round_rect(slide, x, y, w, h, fill=color, line=None, radius=0.06)
        H.add_text(slide, x + 0.1, y + 0.12, w - 0.2, 0.28, title, 11.5, text_color,
                   bold=True, align=PP_ALIGN.CENTER)
        H.add_text(slide, x + 0.08, y + 0.45, w - 0.16, 0.25, sub, 8.4,
                   text_color, align=PP_ALIGN.CENTER)

    box(0.6, 2.25, 1.85, 0.9, '浏览器', '用户', T.MID_BLUE)
    box(3.05, 2.1, 2.15, 1.2, 'Nginx', '80 / 443', T.DARK_BLUE)
    box(5.85, 2.25, 1.95, 0.9, 'Node', ':3100', T.BLUE)
    box(8.45, 2.25, 1.95, 0.9, 'MySQL', ':3306', T.rgb('70AD47'))

    H.add_arrow(slide, 2.45, 2.7, 3.05, 2.7, color=T.MUTED, width=1.5)
    H.add_arrow(slide, 5.2, 2.7, 5.85, 2.7, color=T.MUTED, width=1.5)
    H.add_arrow(slide, 7.8, 2.7, 8.45, 2.7, color=T.MUTED, width=1.5)

    box(3.05, 4.15, 2.15, 0.85, 'web/', 'HTML / CSS / JS', T.PANEL, T.DARK_BLUE)
    box(5.85, 4.15, 1.95, 0.85, 'uploads/', '/__files 内部', T.PANEL, T.DARK_BLUE)
    H.add_arrow(slide, 3.7, 3.3, 3.7, 4.15, color=T.MUTED, width=1.2,
                dash=__import__('pptx.enum.dml', fromlist=['MSO_LINE_DASH_STYLE']).MSO_LINE_DASH_STYLE.DASH)
    H.add_arrow(slide, 6.4, 3.3, 6.4, 4.15, color=T.MUTED, width=1.2,
                dash=__import__('pptx.enum.dml', fromlist=['MSO_LINE_DASH_STYLE']).MSO_LINE_DASH_STYLE.DASH)

    H.add_text(slide, 10.7, 2.1, 2.2, 0.3, '端口规则', 11.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 10.7, 2.5, 2.2, 2.5, [
        '80 / 443：公网开放',
        '3100：只给 Nginx',
        '3306：只给 Node',
        '上传文件不在 web/',
    ], size=9.0, gap=0.06)

    H.add_text(slide, 0.55, 5.45, 11.95, 0.7,
               'Nginx 是学校大门：静态页面它直接给，/api 转给 Node，/__files 内部发文件。\n'
               'Node 是办公室，MySQL 是档案室；MySQL 和 Node 都不直接暴露公网。',
               10.5, T.BODY, spacing=1.25)
    _takeaway(slide, '浏览器只认识 Nginx；Node 和 MySQL 都只监听本机，这是安全的第一道边界。')


# ---------------------------------------------------------------- 5 账号模型
def draw_accounts(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '三个账号：谁开荒、谁运维、谁跑应用',
                '不用 root 跑 Node；日常也不用 root 登录')
    cards = [
        ('root', '校长钥匙', '首次开荒、救援', [
            '创建 deploy 账号',
            '紧急修复',
            '不用于日常 SSH',
            '不用于跑 Node',
        ], T.DARK_BLUE),
        ('deploy', '运维管理员', 'SSH 日常操作', [
            'sudo apt / systemctl',
            '改 Nginx 与 systemd',
            '部署、升级、排错',
            '需要 sudo，但不是 root',
        ], T.BLUE),
        ('campus2', '值班员', '只运行应用', [
            '拥有 /srv/campus2.0',
            'Node 进程以它运行',
            '无 shell、无 sudo',
            '不能登录系统',
        ], T.rgb('70AD47')),
    ]
    for idx, (name, role, sub, items, color) in enumerate(cards):
        x = 0.55 + idx * 4.05
        H.add_round_rect(slide, x, 1.8, 3.85, 3.6, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.18, 1.98, 1.45, 0.34, name, fill=color, size=10.5)
        H.add_text(slide, x + 0.18, 2.45, 3.4, 0.3, role, 13.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 2.8, 3.4, 0.3, sub, 9.2, T.MUTED)
        H.add_bullets(slide, x + 0.2, 3.2, 3.4, 1.9, items, size=9.2, gap=0.05)

    H.add_text(slide, 0.55, 5.7, 11.95, 0.55,
               '数据库同理：MySQL root 只用来建库建用户；应用连接用 campus2 数据库账号，只给 campus2.* 权限。',
               10.5, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, '最小权限：root 只开荒，deploy 用 sudo 运维，campus2 只跑应用。')


# ---------------------------------------------------------------- 6 第1站
def draw_section_1(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '01', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '准备：机器、端口、账号', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '先把“谁能进门、从哪进门”定清楚', 14.0, T.MID_BLUE)
    cards = [
        ('安全组', '开放 22 / 80 / 443', '不开放 3100 / 3306'),
        ('两个账号', 'deploy 运维', 'campus2 跑应用'),
        ('一个原则', '最小权限', 'root 只开荒'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + idx * 4.1
        H.add_round_rect(slide, x, 4.85, 3.9, 1.0, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, 4.95, 3.5, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 5.28, 3.5, 0.25, a, 9.2, T.BODY)
        H.add_text(slide, x + 0.18, 5.55, 3.5, 0.25, b, 9.2, T.BODY)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3,
               '这一站只做一次；做完就可以把 root 放到一边。', 10.5, T.MUTED)


# ---------------------------------------------------------------- 7 安全组
def draw_security(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '安全组：只开必要的门', '端口就是门；开得越少，攻击面越小')
    open_ports = [
        ('22', 'SSH', '只允许你的固定 IP', T.BLUE),
        ('80', 'HTTP', '跳转到 HTTPS', T.MID_BLUE),
        ('443', 'HTTPS', '对所有人开放', T.DARK_BLUE),
    ]
    for idx, (port, name, desc, color) in enumerate(open_ports):
        x = 0.55 + idx * 2.7
        H.add_round_rect(slide, x, 1.9, 2.5, 1.25, fill=color, line=None, radius=0.06)
        H.add_text(slide, x + 0.12, 2.0, 2.25, 0.4, f'{port} · {name}', 15.0, T.WHITE, bold=True)
        H.add_text(slide, x + 0.12, 2.5, 2.25, 0.45, desc, 9.2, T.HEADER_SUB)
    H.add_text(slide, 0.55, 3.35, 7.8, 0.3, '以下端口不要对公网开放', 12.0, T.DARK_BLUE, bold=True)
    closed = [
        ('3100', 'Node API', '只让本机 Nginx 访问'),
        ('3306', 'MySQL', '只让本机 Node 访问'),
    ]
    for idx, (port, name, desc) in enumerate(closed):
        x = 0.55 + idx * 3.9
        H.add_round_rect(slide, x, 3.75, 3.7, 0.9, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, 3.85, 1.4, 0.3, port, 13.0, T.DANGER, bold=True,
                   font=T.MONO)
        H.add_text(slide, x + 0.15, 4.18, 3.3, 0.3, f'{name}：{desc}', 8.8, T.BODY)

    H.add_round_rect(slide, 8.45, 1.9, 4.3, 3.25, fill=T.INFO, line=None, radius=0.05)
    H.add_text(slide, 8.65, 2.05, 3.9, 0.3, '为什么', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.68, 2.45, 3.85, 2.4, [
        '公网只暴露 Nginx，不暴露 Node/MySQL',
        'SSH 限制来源 IP，降低爆破风险',
        '大陆域名需要 ICP 备案',
        '无域名时先用 IP + 自签名 HTTPS',
    ], size=9.0, gap=0.06)
    H.add_text(slide, 0.55, 5.1, 7.8, 0.8,
               '类比：学校只开正门、侧门和教职工通道；档案室和办公室不直接临街。',
               10.5, T.BODY, spacing=1.2)
    _takeaway(slide, '安全组是第一道边界：80/443 对外，22 限来源，3100/3306 永不对公网。')


# ---------------------------------------------------------------- 8 root 创建 deploy
def draw_root_deploy(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '第一次登录：root 只做三件事', '创建 deploy、配置 SSH 公钥、确认能 sudo')
    code = '''adduser deploy
usermod -aG sudo deploy

install -d -m 700 -o deploy -g deploy /home/deploy/.ssh
cp /root/.ssh/authorized_keys /home/deploy/.ssh/
chown deploy:deploy /home/deploy/.ssh/authorized_keys
chmod 600 /home/deploy/.ssh/authorized_keys'''
    H.add_code_block(slide, 0.55, 1.8, 7.0, 3.0, code, (1, 2, 4, 5, 6))

    H.add_text(slide, 7.85, 1.8, 4.9, 0.3, '每条命令在做什么', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.87, 2.2, 4.85, 3.4, [
        'adduser：建用户、家目录、密码',
        'usermod -aG sudo：加入 sudo 组，可临时借 root 权限',
        'install -d：建 .ssh，权限 700',
        'authorized_keys：放公钥，实现免密登录',
        'chmod 600：私钥/公钥文件只给本人读写',
        '测试：ssh deploy@IP；sudo whoami 应为 root',
    ], size=9.0, gap=0.07)

    H.add_round_rect(slide, 0.55, 5.05, 12.2, 1.1, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 0.75, 5.15, 11.8, 0.28, '确认 deploy 能登录后，再禁用 root 远程登录', 11.0,
               T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.75, 5.5, 11.8, 0.5,
               'PermitRootLogin no / PasswordAuthentication no；改完 reload ssh，保留一个 root 会话做兜底。',
               9.5, T.BODY)
    _takeaway(slide, 'root 只负责开荒；日常用 deploy + sudo，应用用 campus2。')


# ---------------------------------------------------------------- 9 第2站
def draw_section_2(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '02', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '环境：装软件、建目录', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '让服务器具备运行 Web 应用的基本能力', 14.0, T.MID_BLUE)
    cards = [
        ('Nginx', '入口与静态文件', '80 / 443'),
        ('Node 24', '运行 Express', '/usr/bin/node'),
        ('MySQL 8', '保存业务数据', '只监听本机'),
        ('目录', 'releases / shared', 'campus2 拥有'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + (idx % 2) * 6.15
        y = 4.6 + (idx // 2) * 0.95
        H.add_round_rect(slide, x, y, 5.9, 0.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.1, 1.6, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 1.75, y + 0.1, 2.2, 0.28, a, 9.5, T.TEXT)
        H.add_text(slide, x + 4.1, y + 0.1, 1.7, 0.28, b, 9.0, T.MUTED, align=PP_ALIGN.RIGHT)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3, '这一站会安装 4 个东西；每个都对应后面的一层。',
               10.5, T.MUTED)


# ---------------------------------------------------------------- 10 apt & Node
def draw_install(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '用 apt 装系统软件，用 NodeSource 装 Node',
                'Ubuntu 自带软件仓库；Node 用官方仓库拿新版')
    code = '''sudo apt update
sudo apt upgrade -y
sudo apt install -y nginx mysql-server build-essential python3 curl

curl -fsSL https://deb.nodesource.com/setup_24.x | sudo -E bash -
sudo apt install -y nodejs

node -v
which node'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 3.35, code, (1, 3, 5, 6, 8, 9))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '命令原理', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.4, [
        'apt update：刷新软件清单，不装东西',
        'apt upgrade：升级已安装的包',
        'apt install：安装指定包',
        'build-essential / python3：编译 native 模块（argon2）',
        'NodeSource：加 Node 24 的软件源',
        'which node：确认路径，systemd 要用',
        'sudo：临时借 root 权限，命令结束就归还',
    ], size=9.0, gap=0.05)
    H.add_text(slide, 0.55, 5.45, 12.0, 0.7,
               'Ubuntu 自带的 Node 版本通常偏旧；Express 5 与项目依赖需要 Node 24。装完先 node -v 再继续。',
               10.5, T.BODY, spacing=1.2)
    _takeaway(slide, 'apt 管系统软件，NodeSource 管 Node；装完必须确认 node 的真实路径。')


# ---------------------------------------------------------------- 11 campus2 目录
def draw_app_dirs(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '创建应用账号与目录：把“应用”关进一个房间',
                'campus2 只跑应用；目录结构决定发版与回滚')
    code = '''sudo useradd --system --create-home \\
  --home-dir /srv/campus2.0 \\
  --shell /usr/sbin/nologin campus2

sudo mkdir -p /srv/campus2.0/{releases,shared/uploads,logs,backups}
sudo chown -R campus2:campus2 /srv/campus2.0
sudo chmod 750 /srv/campus2.0
sudo usermod -aG campus2 www-data'''
    H.add_code_block(slide, 0.55, 1.8, 7.1, 3.1, code, (1, 2, 3, 6, 7, 8))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '目录地图', 12.0, T.DARK_BLUE, bold=True)
    dirs = [
        ('releases/', '每个版本一个目录'),
        ('current', '软链接，指向当前版本'),
        ('shared/uploads/', '上传文件，跨版本共享'),
        ('logs/', '日志'),
        ('backups/', '备份产物'),
    ]
    y = 2.2
    for name, desc in dirs:
        H.add_text(slide, 8.0, y, 1.9, 0.25, name, 9.5, T.DARK_BLUE, bold=True, font=T.MONO)
        H.add_text(slide, 9.95, y, 2.7, 0.25, desc, 9.0, T.BODY)
        y += 0.42

    H.add_bullets(slide, 8.0, 4.55, 4.7, 1.2, [
        '--system：服务账号；nologin：不能登录',
        '{a,b,c}：bash 花括号展开，一次建多个目录',
        '750：主人 rwx，同组 r-x，其他人无权限',
        'www-data 加入组，Nginx 才能读静态文件',
    ], size=8.8, gap=0.04)
    _takeaway(slide, 'campus2 拥有应用；releases/current 负责版本；uploads 跨版本共享。')


# ---------------------------------------------------------------- 12 第3站
def draw_section_3(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '03', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '数据：安装并初始化 MySQL', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '数据库是独立服务；应用只拿最小权限', 14.0, T.MID_BLUE)
    cards = [
        ('安装', 'mysql-server', 'systemctl enable --now mysql'),
        ('加固', 'mysql_secure_installation', '删匿名用户、禁止 root 远程'),
        ('建库', 'campus2', 'utf8mb4 / 0900_ai_ci'),
        ('建用户', 'campus2@127.0.0.1', '只给 campus2.* 权限'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + (idx % 2) * 6.15
        y = 4.6 + (idx // 2) * 0.95
        H.add_round_rect(slide, x, y, 5.9, 0.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.1, 1.1, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 1.3, y + 0.1, 4.4, 0.28, f'{a}  ·  {b}', 9.0, T.BODY)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3, '数据库只监听 127.0.0.1；公网永远看不到 3306。',
               10.5, T.MUTED)


# ---------------------------------------------------------------- 13 MySQL 安装
def draw_mysql_install(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, 'MySQL：先加固，再让应用连进来',
                'root 只用于管理；业务用独立账号')
    code = '''sudo mysql_secure_installation
sudo mysql

grep '^bind-address' /etc/mysql/mysql.conf.d/mysqld.cnf
sudo systemctl enable --now mysql
sudo systemctl status mysql --no-pager'''
    H.add_code_block(slide, 0.55, 1.8, 7.0, 2.6, code, (1, 2, 4, 5, 6))

    H.add_text(slide, 7.8, 1.8, 4.95, 0.3, '原理', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.82, 2.2, 4.9, 3.2, [
        'MySQL 是独立进程，不是 Node 的一部分',
        'Ubuntu 的 root 默认 auth_socket：sudo mysql 即可',
        'secure_installation：删匿名用户、test 库、禁止 root 远程',
        'bind-address=127.0.0.1：只接受本机连接',
        'systemctl enable --now：开机自启 + 立即启动',
    ], size=9.0, gap=0.07)
    H.add_text(slide, 0.55, 4.7, 7.0, 0.6,
               '不要把 3306 开到公网，也不要让应用用 root 连接。',
               10.4, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, '数据库是独立服务：先加固、只监听本机，再创建最小权限账号。')


# ---------------------------------------------------------------- 14 SQL 建库
def draw_mysql_user(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '建库、建用户、授权：三条 SQL 讲清楚',
                '应用账号只拥有 campus2 库的权限')
    sql = '''CREATE DATABASE campus2
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

CREATE USER 'campus2'@'127.0.0.1'
  IDENTIFIED BY '<数据库强密码>';

GRANT ALL PRIVILEGES ON campus2.*
  TO 'campus2'@'127.0.0.1';

FLUSH PRIVILEGES;'''
    H.add_code_block(slide, 0.55, 1.8, 7.1, 3.35, sql, (1, 5, 8, 11))

    H.add_text(slide, 7.95, 1.8, 4.8, 0.3, '逐句解释', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.97, 2.2, 4.75, 3.2, [
        'CREATE DATABASE：创建业务库',
        'utf8mb4 / 0900_ai_ci：支持中文与 emoji，排序规则统一',
        'CREATE USER：账号 + 来源主机 127.0.0.1',
        'GRANT ... campus2.*：只给这个库的权限',
        'FLUSH：刷新权限缓存，立即生效',
        '应用永远不用 MySQL root 登录',
    ], size=9.0, gap=0.06)
    cmd = '''mysql -h 127.0.0.1 -P 3306 -u campus2 -p campus2 -e 'SELECT 1;' '''
    H.add_code_block(slide, 0.55, 5.45, 7.1, 0.65, cmd, ())
    H.add_text(slide, 7.95, 5.55, 4.8, 0.4,
               '建完先测一次：能连、能 SELECT 1，再往下走。',
               9.5, T.BODY)
    _takeaway(slide, '数据库账号要“只够用”：一个库、一个来源、最小权限。')


# ---------------------------------------------------------------- 15 第4站
def draw_section_4(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '04', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '应用：发布包、配置、依赖、迁移', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '代码怎么上去，配置放哪里，数据库怎么升级', 14.0, T.MID_BLUE)
    cards = [
        ('发布包', 'release.sh', 'tar + sha256'),
        ('配置', '.env', '发布目录之外'),
        ('依赖', 'npm ci', 'package-lock'),
        ('迁移', 'migrate', '建表 / 升级'),
        ('初始化', 'seed:admin', '首个管理员'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + idx * 2.45
        H.add_round_rect(slide, x, 4.8, 2.25, 1.1, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.12, 4.92, 2.0, 0.28, title, 11.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.12, 5.25, 2.0, 0.25, a, 9.0, T.TEXT, font=T.MONO)
        H.add_text(slide, x + 0.12, 5.55, 2.0, 0.25, b, 8.5, T.BODY)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3, '这一站是部署的核心：代码、配置、数据三者对齐。',
               10.5, T.MUTED)


# ---------------------------------------------------------------- 16 发布包
def draw_release(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '发布包：把代码装进一个可验证的箱子',
                '排除密钥、依赖、上传文件；带校验和')
    code = '''# 本地仓库
./deploy/scripts/release.sh v1.0.0-aliyun

scp dist/campus2.0-v1.0.0-aliyun.tar.gz \\
  deploy@8.148.183.90:/tmp/

sha256sum /tmp/campus2.0-v1.0.0-aliyun.tar.gz'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 2.55, code, (2, 4, 5, 7))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '包里有什么', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.3, [
        'web/：页面与静态资源',
        'server/：Express、迁移、测试',
        'deploy/：Nginx、systemd、脚本',
        'docs/：部署手册',
        '排除：node_modules、.env、uploads',
        'sha256：确认文件没被改坏',
    ], size=9.2, gap=0.07)
    H.add_text(slide, 0.55, 4.65, 7.2, 0.8,
               '为什么排除 .env：密钥不能进包；为什么排除 node_modules：目标机用 npm ci 重装，避免平台差异。',
               10.0, T.BODY, spacing=1.2)
    _takeaway(slide, '发布包只装“代码和部署文件”；密钥、依赖、用户文件都不进包。')


# ---------------------------------------------------------------- 17 解压与软链
def draw_extract(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '解压到 releases，用 current 指向它',
                '新版本先放好，再切换；回滚就是切回旧链接')
    code = '''sudo mkdir -p /srv/campus2.0/releases/v1.0.0-aliyun
sudo tar -xzf /tmp/campus2.0-v1.0.0-aliyun.tar.gz \\
  -C /srv/campus2.0/releases/v1.0.0-aliyun

sudo chown -R campus2:campus2 \\
  /srv/campus2.0/releases/v1.0.0-aliyun

sudo ln -sfn /srv/campus2.0/releases/v1.0.0-aliyun \\
  /srv/campus2.0/current'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 3.25, code, (1, 2, 5, 8))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '为什么这样设计', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.2, [
        '每个版本一个目录，互不覆盖',
        'current 是软链接，指向当前版本',
        '发布 = 解压新版本 + 切换链接',
        '回滚 = 链接切回旧版本 + 重启',
        'tar -C：解压到指定目录',
        '包内没有额外一层目录，先建目标目录',
    ], size=9.0, gap=0.06)
    H.add_text(slide, 0.55, 5.35, 7.2, 0.5,
               '验证：readlink -f /srv/campus2.0/current',
               10.0, T.TEXT, font=T.MONO)
    _takeaway(slide, 'releases 保存每个版本，current 决定哪个版本在服务；回滚只换链接。')


# ---------------------------------------------------------------- 18 .env
def draw_env(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '.env：把“环境差异”集中到一个文件',
                '同一份代码，开发/生产靠配置区分')
    env = '''NODE_ENV=production
PUBLIC_ORIGIN=https://8.148.183.90

DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=campus2
DB_USER=campus2
DB_PASSWORD=<强密码>

SESSION_SECRET=<64位随机>
ADMIN_SESSION_SECRET=<另一条64位>
TOTP_ENCRYPTION_KEY=<64位hex>

UPLOAD_DIR=/srv/campus2.0/shared/uploads
USE_X_ACCEL=true
RATE_LIMIT_DISABLED=0'''
    H.add_code_block(slide, 0.55, 1.8, 6.7, 4.2, env, (1, 4, 5, 8, 10, 11, 12, 14))

    H.add_text(slide, 7.5, 1.8, 5.25, 0.3, '五组配置', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.52, 2.2, 5.2, 3.8, [
        '运行：NODE_ENV、PORT、PUBLIC_ORIGIN',
        '数据库：DB_HOST/PORT/NAME/USER/PASSWORD',
        '密钥：两个 Session + 一个 TOTP 加密键',
        '文件：UPLOAD_DIR 指向 shared/uploads',
        '开关：USE_X_ACCEL、限流',
        '生成密钥：openssl rand -hex 32',
        '权限：640 root:campus2；不进 Git/发布包',
    ], size=8.8, gap=0.05)
    H.add_text(slide, 0.55, 6.08, 11.95, 0.25,
               '手动 migrate/seed 要 . /srv/campus2.0/.env；systemd 由 EnvironmentFile 注入。',
               9.0, T.DARK_BLUE, bold=True)
    _takeaway(slide, '.env 放在发布目录之外：发版不覆盖配置，密钥不进代码仓库。')


# ---------------------------------------------------------------- 19 npm ci
def draw_npm(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, 'npm ci：按清单装依赖',
                'package-lock 决定装哪些版本；生产不装开发依赖')
    code = '''sudo -u campus2 -H bash -lc \\
  'cd /srv/campus2.0/current/server && npm ci --omit=dev'

# 验证
sudo -u campus2 -H bash -lc \\
  'cd /srv/campus2.0/current/server && node -v'
ls /srv/campus2.0/current/server/node_modules | head'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 2.3, code, (2, 5))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, 'npm ci vs npm install', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.5, [
        'package.json：声明依赖与脚本',
        'package-lock.json：锁定精确版本',
        'npm install：缺什么补什么，可能改 lock',
        'npm ci：按 lock 全量重装，干净、可复现',
        '--omit=dev：不装测试/开发依赖',
        '不要 sudo npm：文件会变成 root 属主',
        '用 campus2 身份安装，node_modules 归应用',
    ], size=8.8, gap=0.05)
    H.add_text(slide, 0.55, 4.35, 7.2, 0.8,
               '类比：npm install 是“缺什么买什么”，npm ci 是“照着采购清单一次性买齐”。',
               10.2, T.BODY, spacing=1.2)
    _takeaway(slide, '生产用 npm ci --omit=dev；以 campus2 身份安装，避免 root 属主。')


# ---------------------------------------------------------------- 20 migrate & seed
def draw_migrate_seed(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, 'migrate 与 seed：建表，再播下初始数据',
                '迁移管结构；种子管数据；手动执行要加载 .env')
    migrate = '''sudo -u campus2 -H bash -lc '
  set -a
  . /srv/campus2.0/.env
  set +a
  cd /srv/campus2.0/current/server
  npm run migrate
\''''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 1.8, migrate, (3, 4, 7))

    seed = '''sudo -u campus2 -H bash -lc '
  set -a
  . /srv/campus2.0/.env
  set +a
  cd /srv/campus2.0/current/server
  npm run seed:admin
\''''
    H.add_code_block(slide, 0.55, 3.85, 7.2, 1.8, seed, (3, 4, 7))

    H.add_text(slide, 7.95, 1.8, 4.8, 0.3, '两个词的区别', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.97, 2.2, 4.75, 3.2, [
        'migrate：执行 migrations/*.sql，建表/升级',
        'schema_migrations：记录已执行，重复跑会跳过',
        'seed：播种初始数据（管理员、学校、演示）',
        'seed:admin：创建 pending_bind 管理员',
        '生产不要跑 seed:dev',
        '为什么 source .env：手动命令不经过 systemd',
        '不加载就会退回默认 3308 端口',
    ], size=8.7, gap=0.04)
    H.add_text(slide, 0.55, 5.9, 7.2, 0.4,
               'systemd 启动的 campus-api 由 EnvironmentFile 注入；手动脚本要自己加载。',
               9.2, T.DARK_BLUE, bold=True)
    _takeaway(slide, 'migrate 管结构和升级，seed 管初始数据；手动执行必须先加载 .env。')


# ---------------------------------------------------------------- 21 第5站
def draw_section_5(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '05', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '入口：systemd 与 Nginx', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '让进程常驻，让用户能访问', 14.0, T.MID_BLUE)
    cards = [
        ('systemd', '开机自启', '崩溃自动拉起'),
        ('journalctl', '看应用日志', '按 req.id 追踪'),
        ('Nginx', '静态 + 反代', '80 / 443'),
        ('HTTPS', '自签名证书', '无域名也能用'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + (idx % 2) * 6.15
        y = 4.6 + (idx // 2) * 0.95
        H.add_round_rect(slide, x, y, 5.9, 0.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.1, 1.5, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 1.7, y + 0.1, 2.3, 0.28, a, 9.5, T.TEXT)
        H.add_text(slide, x + 4.15, y + 0.1, 1.6, 0.28, b, 8.8, T.MUTED, align=PP_ALIGN.RIGHT)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3, '进程活着 + 入口正确，用户才能打开页面。',
               10.5, T.MUTED)


# ---------------------------------------------------------------- 22 systemd
def draw_systemd(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, 'systemd：把 Node 交给“物业管家”',
                '开机自启、崩溃拉起、统一日志')
    unit = '''[Unit]
Description=Campus 2.0 Express API
After=network.target mysql.service
Wants=mysql.service

[Service]
Type=simple
User=campus2
WorkingDirectory=/srv/campus2.0/current/server
EnvironmentFile=/srv/campus2.0/.env
ExecStart=/usr/bin/node src/server.js
Restart=always
RestartSec=3
ReadWritePaths=/srv/campus2.0/shared/uploads /srv/campus2.0/logs

[Install]
WantedBy=multi-user.target'''
    H.add_code_block(slide, 0.55, 1.8, 7.1, 4.45, unit,
                     (3, 4, 7, 9, 10, 11, 12, 15, 18))

    H.add_text(slide, 7.95, 1.8, 4.8, 0.3, '逐段解释', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.97, 2.2, 4.75, 3.7, [
        'Unit：网络/MySQL 先就绪',
        'Type=simple：前台进程，systemd 跟踪 PID',
        'User=campus2：不用 root 跑 Node',
        'WorkingDirectory：相对路径稳定',
        'EnvironmentFile：生产配置在发布目录外',
        'ExecStart：直接 node，不经 npm',
        'Restart=always：崩溃 3 秒后拉起',
        'ReadWritePaths：只允许 uploads/logs 可写',
        'Install：enable 后开机自启',
    ], size=8.6, gap=0.03)
    _takeaway(slide, 'systemd 直接托管 node：配置外置、自动重启、日志进 journald。')


# ---------------------------------------------------------------- 23 Nginx
def draw_nginx(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, 'Nginx：一个入口，三类请求',
                '静态、API、内部文件各走各的 location')
    conf = '''server {
  listen 80;
  return 301 https://$host$request_uri;
}
server {
  listen 443 ssl;
  root /srv/campus2.0/current/web;
  client_max_body_size 21m;

  location /api/ {
    proxy_pass http://127.0.0.1:3100;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
  location /__files/ {
    internal;
    alias /srv/campus2.0/shared/uploads/;
  }
  location /assets/ { expires 1h; }
  location / { try_files $uri $uri/ =404; }
}'''
    H.add_code_block(slide, 0.55, 1.8, 7.1, 4.35, conf, (2, 6, 9, 13, 14, 16))

    H.add_text(slide, 7.95, 1.8, 4.8, 0.3, '三类请求', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 7.97, 2.2, 4.75, 3.0, [
        '页面：Nginx 直接读 web/',
        '/api：反代到 Node:3100',
        '/__files：只允许内部重定向',
        '上传上限 21m（20MB + 余量）',
        'static 缓存 1h；开发用 no-store',
        '证书：无域名用 IP 自签名',
        '改完 nginx -t，再 reload',
    ], size=8.9, gap=0.05)
    H.add_text(slide, 7.95, 5.3, 4.8, 0.6,
               '为什么 internal：文件不在 web 根目录，\n必须由 Express 鉴权后“指路”。',
               9.2, T.DARK_BLUE, bold=True, spacing=1.2)
    _takeaway(slide, 'Nginx 是唯一入口：静态直出、/api 反代、/__files 内部交付。')


# ---------------------------------------------------------------- 24 验证
def draw_verify(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '启动与验证：从“进程在”到“真的能用”',
                '先直连 Node，再经 Nginx，最后走浏览器')
    code = '''sudo systemctl enable --now campus-api
sudo systemctl status campus-api --no-pager

curl -i http://127.0.0.1:3100/api/health
curl -k -fsS https://127.0.0.1/api/health
curl -k -I https://127.0.0.1/login.html'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 2.5, code, (1, 4, 5, 6))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '检查清单', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.4, [
        '健康检查返回 status=ok, db=ok',
        '登录页能打开，证书警告可继续',
        '管理员初始密码登录，强制改密',
        '绑定 TOTP，保存恢复码',
        '注册→审核→登录→上传→下载',
        '重启 ECS 后服务自动起来',
    ], size=9.0, gap=0.06)
    H.add_text(slide, 0.55, 4.55, 7.2, 1.0,
               'curl -k：忽略自签名证书校验；浏览器里要点“高级 → 继续访问”。\n'
               '健康检查内部执行 SELECT 1，所以同时验证 Node 与数据库。',
               9.6, T.BODY, spacing=1.2)
    _takeaway(slide, '验证顺序：Node 健康 → Nginx 健康 → 页面 → 登录 → 业务闭环。')


# ---------------------------------------------------------------- 25 第6站
def draw_section_6(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '06', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '验收：日志、备份、回滚', 28.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '上线不是结束，是运维的开始', 14.0, T.MID_BLUE)
    cards = [
        ('日志', 'journalctl + Nginx', '按 req.id 追踪'),
        ('备份', 'MySQL + uploads', '必须演练恢复'),
        ('升级', 'releases + current', '可回滚'),
        ('监控', '健康检查', '定期巡检'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + (idx % 2) * 6.15
        y = 4.6 + (idx // 2) * 0.95
        H.add_round_rect(slide, x, y, 5.9, 0.8, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, y + 0.1, 1.2, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 1.4, y + 0.1, 2.4, 0.28, a, 9.5, T.TEXT)
        H.add_text(slide, x + 4.2, y + 0.1, 1.5, 0.28, b, 8.8, T.MUTED, align=PP_ALIGN.RIGHT)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3, '能恢复，才算真正上线。', 10.5, T.MUTED)


# ---------------------------------------------------------------- 26 日志排错
def draw_logs(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '出问题先看哪里：按层定位',
                '502 看 Node，404 看路径/权限，413 看大小')
    rows = [
        ['现象', '先看哪里', '常见原因'],
        ['502 Bad Gateway', 'systemctl status campus-api', 'Node 没起 / 端口不对'],
        ['404 登录页', 'namei -l + Nginx error.log', '路径错 / www-data 无权限'],
        ['413 上传失败', 'Nginx client_max_body_size', '请求体超过 21m'],
        ['500 接口', 'journalctl -u campus-api', '用 req.id 找堆栈'],
        ['登录后又跳登录', '浏览器地址是否为 https', 'Secure Cookie 需要 HTTPS'],
    ]
    H.add_table(slide, 0.55, 1.8, 7.4, 3.6, rows, [1.8, 2.9, 2.7], font_size=8.8)

    H.add_text(slide, 8.2, 1.8, 4.55, 0.3, '常用命令', 12.0, T.DARK_BLUE, bold=True)
    cmds = '''sudo journalctl -u campus-api -n 50
sudo tail -f /var/log/nginx/error.log
sudo namei -l /srv/campus2.0/current/web/login.html
sudo -u www-data test -r /srv/campus2.0/current/web/login.html'''
    H.add_code_block(slide, 8.2, 2.2, 4.55, 2.1, cmds, ())
    H.add_text(slide, 8.2, 4.55, 4.55, 1.0,
               '请求日志带 req=<id>；500 响应里也有 requestId。\n'
               '拿同一个 id 把浏览器、Nginx、Node 串起来。',
               9.2, T.BODY, spacing=1.2)
    _takeaway(slide, '排错顺序：先分层（Nginx/Node/MySQL/权限），再看具体日志与请求 id。')


# ---------------------------------------------------------------- 27 备份升级
def draw_backup(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '备份与升级：给自己留后路',
                '数据库 + uploads 一起备；新版本可切换、可回滚')
    backup = '''sudo -u campus2 CAMPUS_ROOT=/srv/campus2.0 \\
  /srv/campus2.0/current/deploy/scripts/backup.sh

# cron：每天 02:30
30 2 * * * campus2 CAMPUS_ROOT=/srv/campus2.0 \\
  /srv/campus2.0/current/deploy/scripts/backup.sh \\
  >> /srv/campus2.0/logs/backup.log 2>&1'''
    H.add_code_block(slide, 0.55, 1.8, 7.2, 2.35, backup, (2, 5))

    H.add_text(slide, 8.0, 1.8, 4.75, 0.3, '备份与升级要点', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 8.02, 2.2, 4.7, 3.4, [
        'mysqldump --single-transaction：一致性、不锁表',
        'uploads 单独打包：数据库只存元数据',
        '只备数据库不够，文件丢了也恢复不了',
        '升级：解压新版本 → npm ci → migrate → 切 current',
        '回滚：切回旧 current → 重启',
        '备份必须演练恢复，不能只看文件存在',
        '数据库迁移尽量保持向后兼容',
    ], size=8.7, gap=0.04)
    H.add_text(slide, 0.55, 4.45, 7.2, 1.0,
               '恢复思路：sql.gz 导入临时库，uploads 解压到临时目录；\n'
               '核对表与文件数量，再切换正式环境。',
               9.8, T.BODY, spacing=1.2)
    _takeaway(slide, '数据库 + uploads 一起备；升级靠新目录 + 切链接，回滚靠切回旧链接。')


# ---------------------------------------------------------------- 28 复盘
def draw_recap(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '全流程复盘：12 步部署清单',
                '每一步都能对应到课堂上的一个概念')
    steps = [
        ('1', '安全组', '22/80/443'),
        ('2', 'root 开荒', '建 deploy'),
        ('3', 'SSH 加固', '禁 root 登录'),
        ('4', '装软件', 'Nginx/Node/MySQL'),
        ('5', '建 campus2', '目录与权限'),
        ('6', '建库建用户', '最小权限'),
        ('7', '传发布包', 'sha256 校验'),
        ('8', '解压切换', 'releases/current'),
        ('9', '写 .env', '密钥与数据库'),
        ('10', 'npm ci', '按 lock 装依赖'),
        ('11', 'migrate/seed', '建表/管理员'),
        ('12', 'systemd/Nginx', '常驻与入口'),
    ]
    for idx, (num, title, desc) in enumerate(steps):
        col, row = idx % 3, idx // 3
        x = 0.55 + col * 4.0
        y = 1.8 + row * 1.1
        H.add_round_rect(slide, x, y, 3.8, 0.95, fill=T.PANEL if row % 2 == 0 else T.WHITE,
                         line=T.BORDER, radius=0.05)
        H.add_pill(slide, x + 0.12, y + 0.12, 0.4, 0.26, num, fill=T.BLUE, size=8.4)
        H.add_text(slide, x + 0.62, y + 0.1, 1.7, 0.28, title, 10.8, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.62, y + 0.43, 3.0, 0.3, desc, 8.6, T.BODY)
    H.add_text(slide, 0.55, 6.1, 11.95, 0.3,
               '部署 = 代码 + 配置 + 数据 + 进程 + 入口 + 观测；开发时写的每一层，上线都要落地。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '把 12 步走一遍，你就拥有了一套可重复、可回滚的后台部署流程。')


# ---------------------------------------------------------------- 29 问题与结尾
def draw_questions(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '课堂问题：把“会敲”变成“懂”', '能回答这五个问题，才算真的会部署')
    questions = [
        '为什么不让 root 直接跑 Node？',
        '为什么 .env 不放进发布包？',
        '404、502、413 分别是谁返回的？',
        'migrate 和 seed 有什么区别？',
        '为什么回滚只需要切换 current？',
    ]
    for idx, q in enumerate(questions):
        y = 1.85 + idx * 0.72
        H.add_pill(slide, 0.55, y, 0.42, 0.28, f'{idx+1}', fill=T.BLUE, size=9.0)
        H.add_text(slide, 1.12, y - 0.02, 7.5, 0.32, q, 11.5, T.TEXT)
    H.add_round_rect(slide, 8.95, 1.8, 3.8, 3.7, fill=T.INFO, line=None, radius=0.05)
    H.add_text(slide, 9.2, 1.95, 3.3, 0.3, '带走一句话', 12.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 9.2, 2.45, 3.3, 2.6,
               '部署不是背命令，\n而是知道：\n\n'
               '代码在哪、\n配置在哪、\n数据在哪、\n进程由谁管、\n出问题看哪层。',
               11.5, T.BODY, spacing=1.35)
    H.add_text(slide, 0.55, 6.05, 11.95, 0.4,
               '作业：在自己的 ECS 上，按这份清单完整走一遍，并记录每一步的输出。',
               10.5, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.55, 6.55, 11.95, 0.3, '谢谢，提问时间。', 11.0, T.MUTED)


# ---------------------------------------------------------------- 07 多人练手
def draw_section_7(slide, spec):
    H.add_base(slide, spec['page'], spec['total'], '部署实战')
    H.add_text(slide, 0.55, 0.75, 2.2, 1.2, '07', 84.0, T.PALE_BLUE, bold=True)
    H.add_text(slide, 2.55, 0.95, 9.6, 0.6, '多人练手：一台服务器，三套服务', 28.0,
               T.DARK_BLUE, bold=True)
    H.add_text(slide, 2.58, 1.65, 9.6, 0.35, '共用基础设施，隔离应用；学生只碰自己那一份', 14.0,
               T.MID_BLUE)
    cards = [
        ('共用', '系统、Nginx、MySQL、证书', '老师装一次'),
        ('隔离', '账号、目录、数据库、端口、服务', '一人一份'),
        ('安全', '学生无 sudo；配置由老师安装', '最小权限'),
    ]
    for idx, (title, a, b) in enumerate(cards):
        x = 0.55 + idx * 4.1
        H.add_round_rect(slide, x, 4.85, 3.9, 1.0, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.18, 4.95, 3.5, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 5.28, 3.5, 0.25, a, 9.0, T.BODY)
        H.add_text(slide, x + 0.18, 5.55, 3.5, 0.25, b, 9.0, T.MUTED)
    H.add_text(slide, 0.55, 6.45, 11.95, 0.3,
               '目标：lele 和 yue 各自完整走一遍“发布包 → 配置 → 迁移 → 服务 → 验证”。',
               10.5, T.MUTED)


def draw_multi_shared(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '什么共用，什么自己做？',
                '共用基础设施，不共用应用、数据库和端口')
    left = [
        ['部分', '谁负责', '说明'],
        ['系统 / Nginx / Node / MySQL', '老师', '装一次，全机共用'],
        ['SSL 证书 / 安全组', '老师', '同一 IP，多个端口'],
        ['系统账号 / 目录', '老师建，学生用', '/srv/lele、/srv/yue'],
        ['数据库服务', '老师', '一个 MySQL 实例'],
        ['数据库 / 用户', '老师建，学生用', 'lele_db / yue_db'],
        ['应用代码 / .env / 迁移', '学生', '完整走一遍'],
        ['Nginx 站点 / systemd', '学生起草，老师安装', '特权操作归老师'],
    ]
    H.add_table(slide, 0.55, 1.8, 7.0, 3.9, left, [2.3, 2.0, 2.7], font_size=8.4)

    right = [
        ['项目', 'lele', 'yue'],
        ['访问', 'https://IP:8443', 'https://IP:8444'],
        ['Node', '3201', '3202'],
        ['目录', '/srv/lele', '/srv/yue'],
        ['数据库', 'lele_db', 'yue_db'],
        ['服务', 'lele-api', 'yue-api'],
    ]
    H.add_table(slide, 7.8, 1.8, 4.95, 3.0, right, [1.1, 1.9, 1.9], font_size=8.6)

    H.add_round_rect(slide, 7.8, 5.0, 4.95, 1.2, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 7.95, 5.1, 4.65, 0.25, 'Cookie 不区分端口', 11.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 7.95, 5.42, 4.65, 0.7,
               '同一浏览器同时开三个站点，campus_sid 会互相覆盖；\n每人用自己的电脑/浏览器 Profile。',
               8.6, T.BODY, spacing=1.2)
    _takeaway(slide, '共用基础设施，隔离账号/目录/数据库/端口/服务；学生不碰全局配置与 root。')


def draw_teacher_prep(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '老师提前准备：把共用部分搭好',
                '学生只负责自己的应用；系统级配置由老师安装')
    H.add_text(slide, 0.55, 1.8, 5.9, 0.28, '基础设施', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.57, 2.2, 5.85, 3.1, [
        '安全组开放 8443 / 8444；22 只放来源 IP',
        '安装 Nginx / Node 24 / MySQL 8，确认 /usr/bin/node',
        '创建普通账号 lele、yue（无 sudo），配置 SSH 公钥',
        '建目录 /srv/lele、/srv/yue；chown；chmod 750',
        '把 www-data 加入 lele、yue 组，Nginx 才能读静态文件',
    ], size=9.0, gap=0.06)

    H.add_text(slide, 6.85, 1.8, 5.9, 0.28, '数据与约定', 12.0, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 6.87, 2.2, 5.85, 3.1, [
        '建库 lele_db / yue_db；建用户 lele / yue，只授权各自库',
        '准备 /etc/nginx/ssl/ip.crt 与 ip.key（IP 自签名）',
        '端口约定：lele 8443/3201，yue 8444/3202',
        '特权操作：老师 cp 配置、nginx -t/reload、systemctl enable',
        'unit 限资源：MemoryMax=512M、CPUQuota=50%',
        '把账号、端口、库名、密码线下发给学生',
    ], size=9.0, gap=0.05)

    H.add_round_rect(slide, 0.55, 5.55, 12.2, 0.7, fill=T.INFO, line=None, radius=0.05)
    H.add_text(slide, 0.75, 5.65, 11.8, 0.5,
               '共用部分只装一次；学生不要拿 root、MySQL root、Nginx 全局配置权限。',
               10.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '老师预置共用基础设施与隔离边界；学生只在自己的目录、数据库和端口里操作。')


def draw_student_steps(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '学生安装清单：lele / yue 各走一遍',
                '除了共用软件，应用部署的每一步都自己做')
    left = [
        '1. SSH 登录 lele/yue；确认 node -v、nginx -v',
        '2. 上传发布包到 /tmp；解压到 /srv/<你>/releases/v1.0.0-aliyun',
        '3. ln -sfn 切换 current；readlink -f 验证',
        '4. 写 /srv/<你>/.env：PORT、DB、UPLOAD_DIR、PUBLIC_ORIGIN、密钥',
        '5. npm ci --omit=dev（不要 sudo npm）',
    ]
    right = [
        '6. set -a; . /srv/<你>/.env; set +a；npm run migrate；seed:admin',
        '7. 起草 /srv/<你>/nginx.conf 与 <你>-api.service',
        '8. 交给老师安装：cp → nginx -t/reload；systemctl enable --now',
        '9. curl -k https://IP:<端口>/api/health；浏览器登录',
        '10. 管理员改密 + TOTP；配置自己的备份 cron',
    ]
    H.add_bullets(slide, 0.57, 1.85, 5.85, 3.6, left, size=9.4, gap=0.12)
    H.add_bullets(slide, 6.87, 1.85, 5.85, 3.6, right, size=9.4, gap=0.12)

    code = '''# 以 lele 为例（yue 替换名字与端口）
cd /srv/lele/current/server
npm ci --omit=dev
set -a; . /srv/lele/.env; set +a
npm run migrate
npm run seed:admin'''
    H.add_code_block(slide, 0.55, 5.1, 7.2, 1.2, code, ())
    H.add_text(slide, 8.0, 5.2, 4.7, 0.9,
               '学生的完整动作：\n部署代码 → 写配置 → 装依赖 → 迁移 → 起草服务/入口 → 验证。',
               9.5, T.BODY, spacing=1.2)
    _takeaway(slide, '共用软件老师装；应用代码、配置、迁移、验证由学生完整走一遍。')


def draw_student_templates(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '学生模板：Nginx 与 systemd 由学生起草、老师安装',
                '以 lele 为例；yue 全部替换名字、端口、目录')
    nginx = '''server {
  listen 8443 ssl;
  server_name 8.148.183.90;
  ssl_certificate /etc/nginx/ssl/ip.crt;
  ssl_certificate_key /etc/nginx/ssl/ip.key;

  root /srv/lele/current/web;
  client_max_body_size 21m;

  location /api/ {
    proxy_pass http://127.0.0.1:3201;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
  location /__files/ {
    internal;
    alias /srv/lele/shared/uploads/;
  }
  location / { try_files $uri $uri/ =404; }
}'''
    H.add_code_block(slide, 0.55, 1.8, 6.1, 4.2, nginx, (2, 3, 5, 10, 14))

    unit = '''[Unit]
Description=lele Campus API
After=network.target mysql.service

[Service]
Type=simple
User=lele
Group=lele
WorkingDirectory=/srv/lele/current/server
EnvironmentFile=/srv/lele/.env
ExecStart=/usr/bin/node src/server.js
Restart=always
RestartSec=3
MemoryMax=512M
CPUQuota=50%
ReadWritePaths=/srv/lele/shared/uploads /srv/lele/logs

[Install]
WantedBy=multi-user.target'''
    H.add_code_block(slide, 6.9, 1.8, 5.85, 4.2, unit, (7, 8, 10, 11, 13))

    H.add_text(slide, 0.55, 6.18, 11.95, 0.25,
               'yue：lele→yue、8443→8444、3201→3202、/srv/lele→/srv/yue。',
               9.5, T.DARK_BLUE, bold=True)
    _takeaway(slide, '学生起草配置，老师完成特权安装：这样既练到，又不会误伤其他站点。')


def draw_teacher_install(slide, spec):
    _header(slide, spec['page'], spec['total'])
    H.add_title(slide, '老师安装学生提交物：从草稿到上线',
                '学生交两份文件；老师完成特权安装与验证')

    H.add_round_rect(slide, 0.55, 1.8, 4.6, 3.0, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.75, 1.95, 4.2, 0.28, '学生提交', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 0.77, 2.35, 4.2, 2.2, [
        'nginx.conf：端口、root、proxy、alias',
        'lele-api.service：User、目录、端口、资源限制',
        '.env：原地保留，systemd 用 EnvironmentFile 读取',
        'current/：代码已经就位',
        '目标：https://8.148.183.90:8443 可登录',
    ], size=8.8, gap=0.05)

    H.add_text(slide, 5.45, 1.8, 7.3, 0.28, '老师动作', 12.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 5.47, 2.2, 7.25, 2.6, [
        '审查：User=lele、端口 8443/3201、路径正确',
        'Nginx：cp → ln -s → nginx -t → reload',
        'systemd：cp → daemon-reload → enable --now',
        '查状态：status / journalctl，失败先看日志',
        '权限：namei、www-data 能读 web 与 uploads',
        '验证：curl + 浏览器登录 + 管理员 TOTP',
    ], size=9.0, gap=0.05)

    code = '''sudo cp /srv/lele/nginx.conf /etc/nginx/sites-available/lele
sudo ln -sfn /etc/nginx/sites-available/lele /etc/nginx/sites-enabled/lele
sudo nginx -t && sudo systemctl reload nginx

sudo cp /srv/lele/lele-api.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now lele-api'''
    H.add_code_block(slide, 0.55, 5.0, 12.2, 1.2, code, ())
    _takeaway(slide, '学生交配置，老师做特权安装；每步都要验证，不要只拷贝不测试。')


# ---------------------------------------------------------------- build
SLIDES = [
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_cover, 'notes': '开场：今天把开发机上的项目部署到一台新服务器。先建立主线：用户→Nginx→Node→MySQL。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_goals, 'notes': '先给地图：三个问题、六个站；后面每一步都挂在这条路线上。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_what, 'notes': '部署不是上传文件，而是让代码、配置、数据、进程四件事成立；再加入口、观测、备份。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_arch, 'notes': '画架构：浏览器只认识 Nginx；Nginx 静态、反代、内部文件；Node/MySQL 只监听本机。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_accounts, 'notes': '三个账号：root 开荒、deploy 运维、campus2 跑应用；数据库同理。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_1, 'notes': '第一站：准备机器、端口、账号。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_security, 'notes': '安全组：只开 22/80/443；3100/3306 永不对公网。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_root_deploy, 'notes': 'root 只创建 deploy、放 SSH 公钥、测试 sudo；随后禁用 root 远程登录。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_2, 'notes': '第二站：安装软件、建目录。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_install, 'notes': 'apt 安装系统软件；NodeSource 安装 Node 24；确认 which node。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_app_dirs, 'notes': '创建 campus2 服务账号；目录结构；750 权限与 www-data 组；这直接关系到 Nginx 能否读静态文件。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_3, 'notes': '第三站：MySQL 是独立服务，先加固再建库。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_mysql_install, 'notes': 'mysql_secure_installation、sudo mysql、bind-address、systemctl enable。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_mysql_user, 'notes': '建库、建用户、授权；应用账号只给 campus2.*。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_4, 'notes': '第四站：发布包、配置、依赖、迁移、seed。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_release, 'notes': 'release.sh 打包；排除 .env/node_modules/uploads；sha256 校验。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_extract, 'notes': '解压到 releases；current 软链；回滚只换链接。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_env, 'notes': '.env 五组配置；密钥生成；权限；手动脚本要 source。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_npm, 'notes': 'npm ci 与 npm install 区别；--omit=dev；以 campus2 身份安装。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_migrate_seed, 'notes': 'migrate 管结构，seed 管数据；手动执行必须加载 .env，否则退回 3308。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_5, 'notes': '第五站：systemd 让进程常驻，Nginx 让用户访问。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_systemd, 'notes': '逐段讲 unit：User、WorkingDirectory、EnvironmentFile、ExecStart、Restart、ReadWritePaths。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_nginx, 'notes': '三类请求；80→443；自签名证书；client_max_body_size；/__files internal。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_verify, 'notes': '先直连 3100，再走 Nginx；浏览器自签名警告；管理员首次登录。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_6, 'notes': '第六站：日志、备份、回滚。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_logs, 'notes': '按层排错：502/404/413/500/登录循环；journalctl、Nginx 日志、namei、req.id。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_backup, 'notes': 'mysqldump + uploads；cron；releases/current 升级回滚；恢复演练。'},
    {'kind': 'section', 'label': '部署实战', 'draw': draw_section_7, 'notes': '多人共用一台服务器：共用基础设施，隔离应用。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_multi_shared, 'notes': '共用 vs 自己做；lele/yue 端口、目录、数据库分配；Cookie 不区分端口。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_teacher_prep, 'notes': '老师提前准备：账号、目录、数据库、证书、端口、特权边界。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_student_steps, 'notes': 'lele/yue 的 10 步安装清单；应用层由学生完整走一遍。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_student_templates, 'notes': '学生起草 Nginx 与 systemd；老师安装并 reload/enable。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_teacher_install, 'notes': '老师如何审查并使用学生提交的两份文件：cp、nginx -t/reload、daemon-reload、enable --now、权限与验证。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_recap, 'notes': '12 步清单；把每一步映射回课堂上的代码、配置、数据库、进程与入口。'},
    {'kind': 'custom', 'label': '部署实战', 'draw': draw_questions, 'notes': '用五个问题收尾；强调理解而不是背命令。'},
]


def build():
    prs = Presentation()
    prs.slide_width = T.SLIDE_W
    prs.slide_height = T.SLIDE_H
    total = len(SLIDES)
    for idx, spec in enumerate(SLIDES, 1):
        spec = dict(spec)
        spec['page'] = idx
        spec['total'] = total
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        spec['draw'](slide, spec)
        if spec.get('notes'):
            H.add_note(slide, spec['notes'])
    prs.save(OUT)
    print(f'saved {OUT} with {total} slides')


if __name__ == '__main__':
    build()
