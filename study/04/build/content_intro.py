import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


def _panel(slide, x, y, w, h, title, accent, items):
    H.add_round_rect(slide, x, y, w, h, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_rect(slide, x, y, w, 0.06, fill=accent)
    H.add_text(slide, x + 0.18, y + 0.16, w - 0.36, 0.3, title, 13.0, T.DARK_BLUE, bold=True)
    yy = y + 0.58
    for name, example in items:
        H.add_pill(slide, x + 0.18, yy, 0.3, 0.22, '·', fill=accent, size=8.0)
        H.add_text(slide, x + 0.58, yy - 0.03, 1.75, 0.24, name, 10.0, T.TEXT, bold=True)
        H.add_text(slide, x + 2.3, yy - 0.03, w - 2.45, 0.24, example, 8.8, T.BODY)
        yy += 0.36


def _card(slide, x, y, w, h, title, essence, tech, examples, accent=T.BLUE, prereq=''):
    H.add_round_rect(slide, x, y, w, h, fill=T.WHITE, line=T.BORDER, radius=0.05)
    H.add_rect(slide, x, y, 0.06, h, fill=accent)
    H.add_text(slide, x + 0.18, y + 0.12, w - 0.3, 0.28, title, 12.5, T.DARK_BLUE, bold=True)
    body = f'本质：{essence}\n技术：{tech}\n例子：{examples}'
    if prereq:
        body += f'\n前置：{prereq}'
    H.add_text(slide, x + 0.18, y + 0.48, w - 0.3, h - 0.55,
               body, 9.2, T.BODY, spacing=1.2)


# ---------------------------------------------------------------- P02
def draw_what_is_software(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 4.1, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 3.55, 0.3, '软件不是一段代码', 14.0, T.DARK_BLUE, bold=True)
    H.add_text(slide, 0.8, 2.4, 3.6, 1.15, '软件 =\n代码 + 数据\n+ 运行环境 + 使用者',
               19.0, T.BLUE, bold=True, spacing=1.25)
    H.add_text(slide, 0.8, 3.9, 3.55, 1.9,
               '代码只有跑起来、有人用、数据能留下，\n才变成“软件”。\n\n'
               '看一个软件，先问三件事：\n代码在哪运行？数据存在哪？\n有没有其他用户或服务器？',
               11.0, T.BODY, spacing=1.3)
    comparisons = [
        ('计算器', '代码在本机\n数据在本机\n没有服务器'),
        ('微信', '代码在手机 + 服务器\n数据在服务器\n有后端与数据库'),
        ('校园网', '代码在浏览器 + 服务器\n数据在学校数据库\n有后端与数据库'),
    ]
    for idx, (title, body) in enumerate(comparisons):
        x = 5.0 + idx * 2.7
        H.add_round_rect(slide, x, 1.8, 2.5, 4.35, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_rect(slide, x, 1.8, 2.5, 0.06, fill=[T.BLUE, T.DARK_BLUE, T.MID_BLUE][idx])
        H.add_text(slide, x + 0.15, 2.0, 2.2, 0.3, title, 14.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.15, 2.65, 2.2, 3.0, body, 11.0, T.BODY, spacing=1.45)
    _takeaway(slide, '软件 = 代码 + 数据 + 运行环境 + 使用者；三问决定它属于哪一类。')


# ---------------------------------------------------------------- P03
def draw_landscape(slide, spec):
    _panel(slide, 0.55, 1.8, 5.9, 2.1, '用户侧', T.BLUE, [
        ('GUI 客户端', 'Word、Photoshop、微信 PC'),
        ('Web 前端', 'B 站、飞书文档、后台管理'),
        ('图形 / 媒体 / 游戏', '原神、剪映、Blender'),
        ('实时通信', '微信、腾讯会议、抖音直播'),
    ])
    _panel(slide, 6.75, 1.8, 5.75, 2.1, '服务侧', T.DARK_BLUE, [
        ('服务端 / 分布式', '微信后台、淘宝交易、你的 API'),
        ('数据与存储', 'MySQL、Redis、ES、网盘后端'),
        ('系统与基础设施', 'Linux、Docker、V8、LLVM'),
    ])
    _panel(slide, 0.55, 4.1, 5.9, 2.1, '设备与芯片', T.MID_BLUE, [
        ('设备端 / 实时控制', '洗衣机、汽车 ECU、路由器'),
        ('硬件描述 / 芯片设计', '手机 SoC、CPU、SSD 主控'),
        ('异构并行计算', 'CUDA 算子、游戏渲染、气象仿真'),
    ])
    _panel(slide, 6.75, 4.1, 5.75, 2.1, '智能', T.ACCENT, [
        ('机器学习 / 大模型', 'ChatGPT、推荐系统、图像生成'),
    ])
    H.add_text(slide, 7.0, 5.25, 5.2, 0.65,
               '大模型不是一个格子，而是横跨\n“异构计算 + 分布式后端 + 应用”的一整套栈。',
               9.8, T.BODY, spacing=1.25)
    _takeaway(slide, '你熟悉的 App 只用到前几种；剩下八种藏在芯片、服务器、汽车、模型里。')


# ---------------------------------------------------------------- P04
def draw_low_level(slide, spec):
    rows = [
        ['层级', '是什么', '写什么代码', '跑在哪', '典型产物'],
        ['L0 硬件描述层', '用代码设计电路本身', 'Verilog / SystemVerilog / VHDL', '不“跑”，被综合成电路', 'ASIC、FPGA 比特流'],
        ['L1 固件 / 微码', '芯片出厂后加载的可编程层', 'C / 汇编 / 微码', '芯片内 MCU 核或控制单元', 'SSD 主控、网卡固件、CPU 微码、UEFI'],
        ['L2 驱动与内核', '让 OS 认识硬件', 'C / Rust', 'CPU 内核态', '显卡驱动、文件系统'],
        ['L3 运行时与编译器', '把上层程序翻译到异构硬件', 'C++ / MLIR / LLVM', 'CPU + 编译器工具链', 'CUDA runtime、TVM、NPU 图编译器'],
        ['L4 异构并行程序', '在加速器上跑计算', 'CUDA / HIP / OpenCL / Shader', 'GPU / NPU / DSP', '深度学习算子、游戏渲染、科学计算'],
        ['L5 设备端应用', '传统“嵌入式”', 'C / C++ / Rust', 'MCU / SoC', '洗衣机、车控、路由器'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.2, rows, [1.7, 2.6, 3.0, 2.4, 2.4], font_size=8.6)
    H.add_round_rect(slide, 0.55, 6.1, 12.0, 0.3, fill=T.WARN, line=None, radius=0.2)
    H.add_text(slide, 0.75, 6.14, 11.6, 0.24,
               '关键区分：L0 是“用代码描述硬件”，L1–L5 是“在硬件上跑软件”；两者都是写代码，只是约束不同。',
               9.5, T.TEXT, bold=True)
    _takeaway(slide, '“嵌入式”不是一个小框，而是一条从固件到芯片设计的完整谱系。')


# ---------------------------------------------------------------- P05
def draw_chips(slide, spec):
    rows = [
        ['芯片', '能编程吗', '你写的“程序”是什么', '语言 / 工具'],
        ['MCU 单片机', '能，通用可编程', '固件：裸机主循环 + 中断，或 RTOS 任务', 'C / C++ / Rust，Keil / IAR / PlatformIO'],
        ['DSP', '能', '定点/浮点信号处理算法，手写流水线与 DMA', 'C + 内联汇编，CCS'],
        ['GPU', '能', '① Kernel：SIMT 并行计算  ② Shader：图形管线', 'CUDA / HIP / OpenCL；GLSL / HLSL / MSL'],
        ['NPU', '能（受限）', '一般不直接写，写算子库/编译器让框架映射', 'C++ + MLIR / TVM / 厂商 SDK'],
        ['FPGA', '能，“编程”= 重构电路', '用 HDL 描述并行硬件逻辑，综合成 LUT 网表', 'Verilog / VHDL / SystemVerilog；HLS'],
        ['ASIC', '不能（流片后固化）', '不是写程序，是设计电路：RTL→验证→综合→流片', 'Verilog / SystemVerilog + UVM；DC / Innovus'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 3.85, rows, [1.45, 1.9, 5.0, 3.75], font_size=8.7)
    H.add_round_rect(slide, 0.55, 5.78, 5.9, 0.6, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 0.75, 5.83, 5.5, 0.5,
               '① ASIC 里通常还藏着可编程部分：手机 ISP、SSD 主控、网卡都是“硬逻辑 + 内置 MCU 跑固件”。',
               9.0, T.TEXT, spacing=1.15)
    H.add_round_rect(slide, 6.65, 5.78, 6.0, 0.6, fill=T.WARN, line=None, radius=0.05)
    H.add_text(slide, 6.85, 5.83, 5.6, 0.5,
               '② FPGA 不是顺序执行：所有逻辑同时存在、同时工作；带 C 的直觉写 Verilog，必然时序出错。',
               9.0, T.TEXT, spacing=1.15)
    _takeaway(slide, '芯片越底层，编程越不是“写业务”，而是控制时序、面积、功耗与并行度。')


# ---------------------------------------------------------------- P06
def draw_llm(slide, spec):
    rows = [
        ['层', '干什么', '代表技术', '难点'],
        ['L1 训练', '用海量数据调出海量参数', 'PyTorch / JAX、Megatron-LM、DeepSpeed / FSDP、混合精度、张量/流水线并行', '千卡集群通信、显存墙、训练稳定性、数据管线'],
        ['L2 推理服务', '把模型高效跑起来对外服务', 'vLLM / SGLang、TensorRT-LLM、KV Cache、连续批处理、投机解码、量化', '吞吐 vs 延迟、显存调度、批处理合并'],
        ['L3 对齐与微调', '让模型听话、专业', 'SFT、LoRA / QLoRA、RLHF（PPO）、DPO', '数据质量、奖励模型、灾难性遗忘'],
        ['L4 应用', '把模型变成产品', 'RAG（Milvus / pgvector）、Agent、Function Calling、Prompt 工程、评测集', '幻觉控制、上下文管理、成本'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 3.55, rows, [1.5, 2.8, 5.0, 2.8], font_size=8.6)
    H.add_text(slide, 0.55, 5.55, 11.9, 0.3, '和前面分类的接口', 11.5, T.DARK_BLUE, bold=True)
    pills = [
        ('训练 / 推理', '→ 异构计算（L4）'),
        ('推理服务', '→ 分布式后端'),
        ('应用层', '→ 普通应用软件'),
        ('Cursor / Copilot', '→ 开发工具'),
    ]
    x = 0.55
    for label, target in pills:
        H.add_round_rect(slide, x, 5.95, 2.9, 0.4, fill=T.PANEL, line=T.BORDER, radius=0.3)
        H.add_text(slide, x + 0.1, 6.02, 2.7, 0.26, f'{label}  {target}', 8.8, T.TEXT,
                   align=PP_ALIGN.CENTER)
        x += 3.02
    _takeaway(slide, '大模型看着全新，底层还是“分布式系统 + 异构计算 + Web 服务”，只是把计算换成了矩阵乘法。')


# ---------------------------------------------------------------- P07
def draw_paradigms_1(slide, spec):
    _card(slide, 0.55, 1.8, 5.9, 2.05, '范式 1 · GUI 客户端',
          '事件循环 + 界面树 + 状态管理，把操作翻译成状态变化再重绘',
          'Swift/SwiftUI、Kotlin/Compose、Flutter、React Native、Electron、Qt',
          'Word、Photoshop、微信 PC 版、VS Code',
          prereq='面向对象、事件驱动、UI 布局')
    _card(slide, 6.75, 1.8, 5.75, 2.05, '范式 2 · Web 前端',
          '浏览器下载 HTML/CSS/JS，构建 DOM，响应交互并异步请求后端',
          'Vue/React、Vite/Webpack、Pinia/Redux、路由、组件库、CDN',
          'B 站网页、飞书文档、在线 Excel、后台管理', accent=T.MID_BLUE,
          prereq='HTML/CSS/JS、HTTP、浏览器渲染')
    _card(slide, 0.55, 4.05, 5.9, 2.05, '范式 3 · 服务端 / 分布式后端',
          '无状态服务 + 数据库 + 缓存 + 消息队列，横向扩副本扛并发',
          'Java/Go/Node、Spring/Gin/Express、MySQL/Redis/Kafka、Nginx/K8s',
          '微信后台、淘宝交易、银行核心、你写的 API', accent=T.DARK_BLUE,
          prereq='数据结构、操作系统、网络、数据库')
    _card(slide, 6.75, 4.05, 5.75, 2.05, '范式 4 · 数据与存储',
          '解决“数据放哪、怎么找得快、怎么不丢”',
          'B+ 树/LSM、WAL、事务与隔离、索引、Raft、倒排索引、S3',
          'MySQL、Redis、Elasticsearch、网盘后端', accent=T.ACCENT,
          prereq='数据结构、操作系统、分布式理论')
    _takeaway(slide, '这四种是大多数人接触最多的方向；你正在学的 Web 前端 + 后端 + 数据存储就在其中。')


# ---------------------------------------------------------------- P08
def draw_paradigms_2(slide, spec):
    _card(slide, 0.55, 1.8, 5.9, 2.05, '范式 5 · 实时通信',
          '维持长连接，把消息/媒体流低延迟推到对端',
          'WebSocket、可靠投递、WebRTC、H.264/AV1、RTMP/HLS、CDN',
          '微信、腾讯会议、抖音直播、B 站',
          prereq='计算机网络（TCP/UDP、NAT）')
    _card(slide, 6.75, 1.8, 5.75, 2.05, '范式 6 · 图形 / 媒体 / 游戏',
          '把数据变成像素或声音，并且要在 16ms 内完成一帧',
          'OpenGL/Vulkan/DirectX/Metal、Shader、Unity/Unreal、FFmpeg',
          '原神、剪映、Blender、Photoshop', accent=T.MID_BLUE,
          prereq='线性代数、计算机图形学、C++')
    _card(slide, 0.55, 4.05, 5.9, 2.05, '范式 7 · 设备端 / 实时控制',
          '资源极小、硬实时：读传感器→算→控执行器',
          '裸机+中断、FreeRTOS/RT-Thread/Zephyr、GPIO/UART/I2C/SPI/CAN',
          '洗衣机、汽车 ECU、路由器、智能门锁', accent=T.DARK_BLUE,
          prereq='C（指针/位操作）、数字电路、微机原理')
    _card(slide, 6.75, 4.05, 5.75, 2.05, '范式 8 · 硬件描述与芯片设计',
          '用代码描述逻辑门怎么连，综合工具把它变成真实电路',
          'Verilog/SystemVerilog、UVM、逻辑综合、布局布线、STA',
          '手机 SoC、CPU、GPU、SSD 主控', accent=T.ACCENT,
          prereq='数字电路、计算机组成、时序分析')
    _takeaway(slide, '这四种分别对应连接、像素、控制、电路；约束完全不同。')


# ---------------------------------------------------------------- P09
def draw_paradigms_3(slide, spec):
    cards = [
        ('范式 9 · 异构并行计算',
         '把一个大计算拆成几千个线程同时算，靠“多”换速度',
         'CUDA/HIP/OpenCL、SIMT、共享内存、占用率、MLIR/TVM',
         '深度学习框架底层、游戏渲染、气象仿真、科学计算',
         'C/C++、计算机体系结构、并行算法'),
        ('范式 10 · 机器学习 / 大模型',
         '用数据调参数，再把模型高效服务化',
         'PyTorch/JAX、DeepSpeed/FSDP、vLLM/SGLang、LoRA/DPO、RAG/Agent',
         'ChatGPT、推荐系统、图像生成、语音识别',
         '线性代数、概率统计、微积分、Python'),
        ('范式 11 · 系统与基础设施',
         '管理硬件资源，给上层提供抽象',
         'OS 调度/内存/文件系统、编译器 LLVM/MLIR、虚拟化/容器、网络协议栈',
         'Linux、Docker、V8 引擎、LLVM',
         '计算机组成、操作系统、编译原理'),
    ]
    for idx, (title, essence, tech, examples, prereq) in enumerate(cards):
        x = 0.55 + idx * 3.95
        H.add_round_rect(slide, x, 1.8, 3.75, 4.35, fill=T.WHITE, line=T.BORDER, radius=0.05)
        H.add_rect(slide, x, 1.8, 3.75, 0.06, fill=[T.BLUE, T.MID_BLUE, T.DARK_BLUE][idx])
        H.add_text(slide, x + 0.18, 2.0, 3.4, 0.3, title, 12.0, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.18, 2.55, 3.4, 3.35,
                   f'本质：{essence}\n\n技术：{tech}\n\n例子：{examples}\n\n前置：{prereq}',
                   9.2, T.BODY, spacing=1.25)
    _takeaway(slide, '这三种是底座：算力、智能、系统。App 只是它们上面的薄薄一层。')


# ---------------------------------------------------------------- P10
def draw_foundations(slide, spec):
    left_rows = [
        ['基础课', '撑起哪些方向'],
        ['数据结构与算法', '所有方向的地基'],
        ['计算机组成原理', '嵌入式、驱动、GPU/NPU、芯片设计、OS、编译器'],
        ['操作系统', '后端、驱动、容器、OS、数据库'],
        ['计算机网络', '后端、IM/音视频、CDN、安全'],
        ['数据库原理', '后端、数据系统、数据分析'],
        ['数字电路 / 逻辑设计', '芯片设计、FPGA、嵌入式'],
        ['线性代数', '图形学、机器学习、信号处理、科学计算'],
        ['概率统计', '机器学习、推荐、风控、A/B 实验'],
        ['编译原理', '编译器、NPU 图编译、DSL、静态分析'],
    ]
    H.add_table(slide, 0.55, 1.8, 6.7, 4.5, left_rows, [2.1, 4.6], font_size=8.7)
    right_rows = [
        ['想做什么', '首选语言'],
        ['Web 前端', 'JavaScript / TypeScript'],
        ['后端服务', 'Java / Go / Node / Python'],
        ['嵌入式 / 驱动', 'C / C++ / Rust'],
        ['游戏 / 图形', 'C++ / C#'],
        ['芯片设计', 'Verilog / SystemVerilog'],
        ['异构计算', 'CUDA / C++'],
        ['AI / 大模型', 'Python（+ C++ 底层）'],
    ]
    H.add_table(slide, 7.45, 1.8, 4.9, 4.5, right_rows, [2.2, 2.7], font_size=8.8)
    _takeaway(slide, '基础课决定你能走多远；语言只是入口，不是方向本身。')


# ---------------------------------------------------------------- P11
def draw_case(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 3.9, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 3.4, 0.3, '定位', 13.5, T.DARK_BLUE, bold=True)
    H.add_pill(slide, 0.8, 2.4, 2.5, 0.34, '多角色 B/S Web 应用', fill=T.BLUE, size=10.5)
    H.add_text(slide, 0.8, 2.95, 3.4, 2.9,
               '属于范式 2 + 3 + 4：\nWeb 前端 + 服务端 + 数据与存储。\n\n'
               '不涉及 GUI 客户端、实时通信、\n图形媒体、设备控制、芯片设计、\n异构计算与 AI。',
               10.0, T.BODY, spacing=1.3)
    H.add_round_rect(slide, 4.65, 1.8, 3.9, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 4.9, 1.95, 3.4, 0.3, '技术栈', 13.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 4.9, 2.45, 3.4, 3.4, [
        '前端：原生 HTML / CSS / JS',
        '入口：Nginx（静态 + /api 反代）',
        '后端：Node 24 + Express 5',
        '数据：MySQL 8.0，按学校隔离',
        '部署：单机 + systemd + 备份',
    ], size=10.2, gap=0.1)
    H.add_round_rect(slide, 8.75, 1.8, 3.75, 4.35, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 9.0, 1.95, 3.3, 0.3, '五块基础', 13.5, T.DARK_BLUE, bold=True)
    H.add_bullets(slide, 9.0, 2.45, 3.3, 3.4, [
        '客户端 / 服务器',
        '网络与 HTTP',
        '数据持久化',
        '身份与权限',
        '运行与部署',
    ], size=10.2, gap=0.12)
    H.add_text(slide, 0.55, 6.15, 11.95, 0.3,
               '你熟悉的 App 只用到前几种；剩下八种藏在芯片、服务器、汽车、模型里——但思维方式相同：抽象、模块化、调试、版本管理。',
               9.8, T.DARK_BLUE, bold=True)
    _takeaway(slide, '先把“软件世界有多大”看清楚，再学“这一种软件”的完整链路。')


SLIDES = [
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '软件是什么：从一段程序到一套系统',
     'subtitle': '软件 = 代码 + 数据 + 运行环境 + 使用者；三问决定它属于哪一类',
     'draw': draw_what_is_software,
     'notes': '先建立软件的概念：代码、数据、运行环境、使用者缺一不可。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '软件世界有多大：11 种技术范式',
     'subtitle': '先看全景：用户侧、服务侧、设备与芯片、智能',
     'draw': draw_landscape,
     'notes': '先给全景地图，告诉学生 App 只是其中一小块；后面逐层展开。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '底层软件六层谱系：L0–L5',
     'subtitle': '“嵌入式”不是一个小框，而是一条从固件到芯片设计的谱系',
     'draw': draw_low_level,
     'notes': '重点区分 L0 用代码描述硬件，L1–L5 在硬件上跑软件；两者都是写代码。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '芯片上的“程序”到底是什么',
     'subtitle': 'MCU、DSP、GPU、NPU、FPGA、ASIC：能不能编程、写什么、用什么工具',
     'draw': draw_chips,
     'notes': '逐行讲六类芯片；点破 ASIC 里仍有可编程部分、FPGA 是并行硬件。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '大模型：横跨四层的新栈',
     'subtitle': '训练、推理服务、对齐微调、应用；它不是“一个格子”',
     'draw': draw_llm,
     'notes': '大模型底层仍是分布式系统 + 异构计算 + Web 服务，只是计算换成矩阵乘法。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '范式 1–4：界面、网页、后端、存储',
     'subtitle': '大多数人接触最多的四种方向；你正在学的 Web 全栈就在其中',
     'draw': draw_paradigms_1,
     'notes': '四种范式的本质、关键技术与代表软件；不要逐字念，讲差异。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '范式 5–8：连接、像素、控制、电路',
     'subtitle': '实时通信、图形媒体游戏、设备控制、硬件描述与芯片设计',
     'draw': draw_paradigms_2,
     'notes': '四种范式的约束完全不同：低延迟、16ms、硬实时、时序收敛。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '范式 9–11：算力、智能、系统',
     'subtitle': '异构并行计算、机器学习 / 大模型、系统与基础设施',
     'draw': draw_paradigms_3,
     'notes': '这三种是底座；App 只是它们上面的薄薄一层。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '基础课 → 方向 → 语言',
     'subtitle': '基础课决定你能走多远；语言只是入口，不是方向本身',
     'draw': draw_foundations,
     'notes': '带学生看“想做什么 → 学什么课 → 用什么语言”的对应关系。'},
    {'kind': 'custom', 'act_label': '开场 · 软件世界', 'title': '回到我们的案例：校内网 2.0 属于哪一类',
     'subtitle': '多角色 B/S Web 应用：范式 2 + 3 + 4，五块基础全部用到',
     'draw': draw_case,
     'notes': '把全景收束到本课：我们只做 11 种范式里的 3 种，但五块基础都要用。'},
]
