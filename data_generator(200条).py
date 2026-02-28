import pandas as pd
import random
import itertools

# --- 1. 构造唯一的姓名池 ---
surnames = ['王', '李', '张', '刘', '陈', '杨', '赵', '黄', '周', '吴', '徐', '孙', '马', '朱', '胡', '郭', '林', '何', '高', '罗']
first_names = ['小明', '佳颖', '宇', '薇', '博', '悦', '磊', '琪', '伟', '芳', '秀英', '敏', '静', '丽', '强', '军', '杰', '娟', '涛', '兰']

# 使用 itertools 生成所有不重复的组合 (20 * 20 = 400 种组合)
all_possible_names = [s + f for s, f in itertools.product(surnames, first_names)]
# 打乱顺序，让分布看起来更自然，但依然保证每个名字只出现一次
random.shuffle(all_possible_names)
name_iter = iter(all_possible_names) # 创建迭代器，按顺序取名

# --- 2. 生成节点数据 (80个) ---
nodes_data = []
majors = ['计算机科学', '金融学', '电子工程', '市场营销', '数学', '心理学', '土木工程', '临床医学']

# 生成学生 (S001 - S50) - 50人
for i in range(1, 51):
    nodes_data.append({
        'ID': f'S{i:03}',
        'Name': next(name_iter), # 按顺序取一个唯一的名字
        'Type': '学生',
        'Major': random.choice(majors)
    })

# 生成老师 (T001 - T15) - 15人
for i in range(1, 16):
    nodes_data.append({
        'ID': f'T{i:03}',
        'Name': next(name_iter) + "教授", # 取唯一名 + 教授后缀
        'Type': '老师',
        'Major': random.choice(majors) + "系"
    })

# 生成课程 (C101 - C108) - 8门
courses = ['人工智能', '微积分', '金融市场', '高等代数', '心理学导论', '物理实验', '近代史', '经济学原理']
for i, c_name in enumerate(courses, 1):
    nodes_data.append({'ID': f'C{100+i}', 'Name': c_name, 'Type': '课程', 'Major': '学术'})

# 生成社团 (Org01 - Org04) - 4个
orgs = ['编程俱乐部', '话剧社', '篮球协会', '学生会']
for i, o_name in enumerate(orgs, 1):
    nodes_data.append({'ID': f'Org{i:02}', 'Name': o_name, 'Type': '社团', 'Major': '综合'})

# 生成地点 (Loc01 - Loc03) - 3个
locs = ['图书馆主楼', '西区宿舍楼', '东区体育场']
for i, l_name in enumerate(locs, 1):
    nodes_data.append({'ID': f'Loc{i:02}', 'Name': l_name, 'Type': '地点', 'Major': '公共区域'})

# --- 3. 生成边数据 (120条) ---
edges_data = []
edge_set = set()

def add_edge(source, target, relation):
    if (source, target) not in edge_set and source != target:
        edges_data.append({'Source': source, 'Target': target, 'Relation': relation})
        edge_set.add((source, target))

# 建立核心教学关系
students = [n['ID'] for n in nodes_data if n['Type'] == '学生']
teachers = [n['ID'] for n in nodes_data if n['Type'] == '老师']
course_ids = [n['ID'] for n in nodes_data if n['Type'] == '课程']

# 老师授课
for t_id in teachers:
    add_edge(t_id, random.choice(course_ids), '负责授课')

# 学生选课 (确保每个学生都选课)
for s_id in students:
    for _ in range(random.randint(1, 2)):
        add_edge(s_id, random.choice(course_ids), '选修')

# 随机填充其他关系直到达到 120 条
rel_types = [
    ('学生', '学生', '同宿舍室友'), ('学生', '学生', '同级同学'),
    ('学生', '社团', '参与活动'), ('老师', '社团', '指导老师'),
    ('学生', '地点', '居住在'), ('学生', '老师', '请教学习')
]

while len(edges_data) < 120:
    s_type, t_type, rel = random.choice(rel_types)
    s_pool = [n['ID'] for n in nodes_data if n['Type'] == s_type]
    t_pool = [n['ID'] for n in nodes_data if n['Type'] == t_type]
    add_edge(random.choice(s_pool), random.choice(t_pool), rel)

# --- 4. 保存文件 ---
pd.DataFrame(nodes_data).to_csv('nodes.csv', index=False, encoding='utf-8')
pd.DataFrame(edges_data).to_csv('edges.csv', index=False, encoding='utf-8')

print(f"✅ 成功生成 80 个节点和 120 条边（总计 200 条数据）。")
print(f"✅ 所有人名均从 {len(all_possible_names)} 种组合中按顺序提取，确保绝无重复。")