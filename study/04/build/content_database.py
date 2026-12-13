import theme as T
import helpers as H
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE


def _takeaway(slide, text):
    H.add_round_rect(slide, 0.55, 6.45, 11.95, 0.38, fill=T.INFO, line=None, radius=0.3)
    H.add_text(slide, 0.8, 6.51, 11.45, 0.26, text, 11.0, T.DARK_BLUE, bold=True,
               align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- P75
def draw_write(slide, spec):
    code = '''INSERT INTO exams
  (school_id, title, file_id, uploader_id)
VALUES (?, ?, ?, ?);

UPDATE exams
SET status = 'approved', reviewer_id = ?
WHERE id = ? AND school_id = ?;

DELETE FROM posts
WHERE id = ? AND school_id = ?;'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '三类写操作', 13.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.2, 2.4, code, (1, 5, 9), (),
                     'server/src/modules（简化示意）')
    H.add_bullets(slide, 7.1, 1.9, 5.3, 4.0, [
        'INSERT：返回 insertId，用于后续关联',
        'UPDATE / DELETE：用 affectedRows 判断是否命中',
        '所有写操作参数化，绝不拼 SQL',
        '每条写 SQL 带 school_id（隔离）',
        '删除优先软删除（status=deleted），保留审计',
        '写后需要时再查一次，确认最终状态',
    ], size=10.2, gap=0.1)
    _takeaway(slide, '写入关注三件事：参数化、影响行数、学校隔离。')


# ---------------------------------------------------------------- P76
def draw_query(slide, spec):
    code = '''SELECT e.*, f.mime_type, u.nickname
FROM exams e
JOIN files f ON f.id = e.file_id
JOIN users u ON u.id = e.uploader_id
WHERE e.school_id = ? AND e.status = ?
ORDER BY e.created_at DESC
LIMIT ? OFFSET ?;'''
    H.add_text(slide, 0.6, 1.75, 6.0, 0.3, '查询：只取需要的列', 13.0, T.DARK_BLUE, bold=True)
    H.add_code_block(slide, 0.6, 2.2, 6.2, 2.2, code, (3, 5, 7), (),
                     'server/src/modules/exams/routes.js（简化示意）')
    H.add_bullets(slide, 7.1, 1.9, 5.3, 4.0, [
        'SELECT 只列需要的字段，避免 SELECT *',
        'JOIN 把 files/users 的展示字段带出来',
        'WHERE 先带 school_id 与 status',
        'COUNT + 列表两条查询实现分页',
        '索引：(school_id, status, created_at)',
        '慢查询用 EXPLAIN 看是否走索引',
    ], size=10.2, gap=0.1)
    _takeaway(slide, '查询关注四件事：条件、连接、排序分页、索引。')


# ---------------------------------------------------------------- P77
def draw_pool(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 1.6, 2.2, fill=T.BLUE, line=None, radius=0.05)
    H.add_text(slide, 0.6, 2.55, 1.5, 0.5, '应用\nExpress', 11.0, T.WHITE, bold=True,
               align=PP_ALIGN.CENTER)
    H.add_round_rect(slide, 2.75, 1.8, 4.3, 2.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 2.95, 1.95, 3.9, 0.3, '连接池（10 个连接）', 12.0, T.DARK_BLUE, bold=True)
    for row in range(2):
        for col in range(5):
            H.add_rect(slide, 3.0 + col * 0.78, 2.5 + row * 0.62, 0.55, 0.42,
                       fill=T.MID_BLUE, shape=MSO_SHAPE.OVAL)
    H.add_round_rect(slide, 7.6, 1.8, 1.8, 2.2, fill=T.DARK_BLUE, line=None, radius=0.05)
    H.add_text(slide, 7.65, 2.55, 1.7, 0.5, 'MySQL', 11.0, T.WHITE, bold=True,
               align=PP_ALIGN.CENTER)
    H.add_arrow(slide, 2.15, 2.9, 2.75, 2.9, color=T.MUTED, width=1.4)
    H.add_arrow(slide, 7.05, 2.9, 7.6, 2.9, color=T.MUTED, width=1.4)
    H.add_text(slide, 0.55, 4.2, 11.95, 2.0,
               '连接池是什么：预先建好一组数据库连接，请求借用，用完归还。\n'
               '为什么：每次新建连接要 TCP + 认证 + 分配内存，代价高；池化后复用连接、限制并发、保护数据库。\n'
               '关键：连接上限 10；排队等待；事务期间一直占用同一条连接；finally 必须 release。',
               10.5, T.BODY, spacing=1.35)
    _takeaway(slide, '连接池 = 复用 + 限流 + 生命周期管理；连接不释放，池会耗尽。')


# ---------------------------------------------------------------- P78
def draw_transaction(slide, spec):
    acks = [
        ('A 原子性', '要么全成功，要么全回滚'),
        ('C 一致性', '约束与业务规则不被破坏'),
        ('I 隔离性', '并发事务互不干扰'),
        ('D 持久性', '提交后即使宕机也不丢'),
    ]
    for idx, (title, body) in enumerate(acks):
        x = 0.55 + idx * 2.95
        H.add_round_rect(slide, x, 1.8, 2.8, 1.15, fill=T.PANEL, line=T.BORDER, radius=0.05)
        H.add_text(slide, x + 0.15, 1.92, 2.5, 0.28, title, 11.5, T.DARK_BLUE, bold=True)
        H.add_text(slide, x + 0.15, 2.35, 2.5, 0.5, body, 9.0, T.BODY, spacing=1.1)
    code = '''await connection.beginTransaction();
try {
  await connection.execute('INSERT INTO files ...');
  await connection.execute('INSERT INTO exams ...');
  await connection.commit();
} catch (error) {
  await connection.rollback();
  throw error;
}'''
    H.add_code_block(slide, 0.55, 3.25, 6.6, 2.1, code, (1, 5, 7), (),
                     'server/src/db/pool.js withTransaction（简化示意）')
    H.add_bullets(slide, 7.45, 3.2, 5.0, 2.3, [
        '事务：一组 SQL 当成一个不可分割的工作单元',
        '上传：files + exams 必须一起成功',
        '审核：改状态 + 写审计必须一起成功',
        '隔离级别：默认 Repeatable Read；按需调整',
        '事务要短，避免长时间锁行/锁表',
    ], size=9.8, gap=0.08)
    _takeaway(slide, '事务不是“多条 SQL”，而是“要么全做、要么全不做”的边界。')


# ---------------------------------------------------------------- P79
def draw_isolation(slide, spec):
    H.add_round_rect(slide, 0.55, 1.8, 5.8, 4.2, fill=T.PANEL, line=T.BORDER, radius=0.05)
    H.add_text(slide, 0.8, 1.95, 5.3, 0.3, '危险在哪里：越权（IDOR）', 13.0, T.DANGER, bold=True)
    H.add_bullets(slide, 0.8, 2.45, 5.3, 3.2, [
        '只按 id 查询：别的学校猜到 id 就能读/改',
        '前端隐藏按钮没用，攻击者可直接发请求',
        '跨校数据泄露是权限问题，不是“显示问题”',
        '返回 403 会暴露“资源存在”；应统一 404',
        '所有读写 SQL 都必须带 school_id',
    ], size=10.0, gap=0.1)
    code = '''SELECT e.* FROM exams e
WHERE e.id = ? AND e.school_id = ?;

-- school_id 来自会话，不来自 URL
-- 查不到 → 404，不暴露是否存在'''
    H.add_code_block(slide, 6.6, 2.2, 5.9, 1.7, code, (2, 5), (),
                     'server/src/modules/exams/routes.js:117-124（简化示意）')
    H.add_text(slide, 6.6, 4.15, 5.9, 1.4,
               'school_id 来自 req.user / req.currentSchool；\n'
               '每条 SQL 带它，跨校自然查不到；\n'
               '索引 (school_id, status, created_at) 保证性能。',
               10.0, T.BODY, spacing=1.3)
    _takeaway(slide, '学校隔离防的是越权：不是前端隐藏，而是每条 SQL 的 school_id 条件。')


# ---------------------------------------------------------------- P80
def draw_databases(slide, spec):
    rows = [
        ['数据库', '类型/模型', '强项', '典型用途', '本课'],
        ['MySQL', '关系型，表/行/SQL', '事务、约束、JOIN、成熟', '业务主数据', '使用'],
        ['Oracle', '关系型，商业数据库', '强事务、PL/SQL、企业级工具', '银行/大型企业核心', '了解'],
        ['MongoDB', '文档型，JSON/BSON', '灵活 schema、嵌套文档、易扩展', '内容/日志/快速迭代', '了解'],
        ['Redis', '内存 KV，数据结构', '极快、TTL、原子操作', '缓存、会话、限流、排行榜', '可选'],
        ['向量数据库', '向量索引，近似检索', '相似度搜索（ANN）', 'RAG、语义搜索、推荐', '了解'],
    ]
    H.add_table(slide, 0.55, 1.8, 12.1, 4.0, rows, [1.5, 2.6, 3.0, 3.2, 1.8], font_size=8.9)
    H.add_text(slide, 0.55, 5.95, 11.95, 0.4,
               '没有最好的数据库，只有适合的数据模型与访问模式：事务主数据、文档、缓存、向量检索各司其职。',
               10.2, T.DARK_BLUE, bold=True)
    _takeaway(slide, '关系型管事务，文档型管灵活结构，Redis 管速度，向量库管语义相似。')


SLIDES = [
    {'kind': 'section', 'number': '06', 'title': '数据库：写入、查询与事务',
     'english': 'Database: Write, Read and Transactions',
     'cards': [('读写', 'INSERT/UPDATE/SELECT/JOIN'), ('连接', '连接池与生命周期'), ('一致性', '事务、隔离、选型')],
     'notes': '数据库单独成章：先读写，再连接池与事务，最后隔离与选型。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '如何写入数据库',
     'subtitle': 'INSERT/UPDATE/DELETE：参数化、影响行数、学校隔离',
     'draw': draw_write, 'notes': '三类写操作逐条讲：insertId、affectedRows、school_id。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '如何查询数据库',
     'subtitle': 'SELECT/JOIN/WHERE/排序分页/索引；COUNT + 列表',
     'draw': draw_query, 'notes': '讲只取需要的列、JOIN、分页与索引；慢查询用 EXPLAIN。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '连接池：是什么、为什么',
     'subtitle': '复用连接、限制并发、管理生命周期；连接不释放会耗尽',
     'draw': draw_pool, 'notes': '讲池化成本、池大小、借用/归还、事务占用连接。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '事务：是什么、为什么',
     'subtitle': 'ACID、begin/commit/rollback；上传与审核的原子性',
     'draw': draw_transaction, 'notes': '讲 ACID 与代码边界：files+exams、状态+审计。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '学校隔离：防的是越权',
     'subtitle': '只按 id 查会跨校泄露；每条 SQL 带 school_id，查不到统一 404',
     'draw': draw_isolation, 'notes': '重点讲 IDOR 与权限：不是前端隐藏，而是 SQL 条件。'},
    {'kind': 'custom', 'act_label': '第六幕 · 数据库', 'title': '其它数据库：Oracle、MongoDB、Redis、向量库',
     'subtitle': '关系型、文档型、内存 KV、向量检索：数据模型决定用途',
     'draw': draw_databases, 'notes': '用表对比五类数据库；强调按数据模型与访问模式选型。'},
]
