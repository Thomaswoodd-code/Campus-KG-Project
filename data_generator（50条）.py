import pandas as pd

# --- 1. 定义节点（实体）数据 (共 20 个节点) ---
# 增加：4 名新学生 (S005-S008)，2 名新老师 (T003-T004)，
# 2 门新课程 (C103-C104)，2 个新社团 (Org03-Org04)，1 个新地点 (Loc03)
nodes_data = [
    # 人物/老师 (共 6 名学生, 4 位老师)
    {'ID': 'S001', 'Name': '王小明', 'Type': '学生', 'Major': '计算机科学'},
    {'ID': 'S002', 'Name': '李佳颖', 'Type': '学生', 'Major': '金融学'},
    {'ID': 'S003', 'Name': '陈宇', 'Type': '学生', 'Major': '计算机科学'},
    {'ID': 'S004', 'Name': '林薇', 'Type': '学生', 'Major': '国际贸易'},
    {'ID': 'S005', 'Name': '张博', 'Type': '学生', 'Major': '电子工程'},
    {'ID': 'S006', 'Name': '刘悦', 'Type': '学生', 'Major': '市场营销'},
    {'ID': 'S007', 'Name': '赵磊', 'Type': '学生', 'Major': '金融学'},
    {'ID': 'S008', 'Name': '钱琪', 'Type': '学生', 'Major': '数学'},
    {'ID': 'T001', 'Name': '张教授', 'Type': '老师', 'Major': '计算机科学系'},
    {'ID': 'T002', 'Name': '杨老师', 'Type': '老师', 'Major': '数学系'},
    {'ID': 'T003', 'Name': '李导师', 'Type': '老师', 'Major': '经济学院'},
    {'ID': 'T004', 'Name': '周辅导员', 'Type': '老师', 'Major': '学生工作处'},

    # 课程/组织/地点 (共 4 门课程, 4 个社团, 3 个地点)
    {'ID': 'C101', 'Name': '人工智能导论', 'Type': '课程', 'Major': '计算机'},
    {'ID': 'C102', 'Name': '微积分', 'Type': '课程', 'Major': '基础课'},
    {'ID': 'C103', 'Name': '金融市场', 'Type': '课程', 'Major': '金融'},
    {'ID': 'C104', 'Name': '高等代数', 'Type': '课程', 'Major': '数学'},
    {'ID': 'Org01', 'Name': '编程俱乐部', 'Type': '社团', 'Major': '科技类'},
    {'ID': 'Org02', 'Name': '话剧社', 'Type': '社团', 'Major': '艺术类'},
    {'ID': 'Org03', 'Name': '篮球协会', 'Type': '社团', 'Major': '体育类'},
    {'ID': 'Org04', 'Name': '学生会', 'Type': '社团', 'Major': '管理类'},
    {'ID': 'Loc01', 'Name': '图书馆主楼', 'Type': '地点', 'Major': '学习'},
    {'ID': 'Loc02', 'Name': '西区宿舍楼', 'Type': '地点', 'Major': '生活'},
    {'ID': 'Loc03', 'Name': '东区体育场', 'Type': '地点', 'Major': '活动'},
]

# --- 2. 定义边（关系）数据 (共 24 条边) ---
edges_data = [
    # 初始学生关系 (4 条)
    {'Source': 'S001', 'Target': 'S003', 'Relation': '同宿舍室友'},
    {'Source': 'S002', 'Target': 'S004', 'Relation': '同级同学'},
    {'Source': 'S005', 'Target': 'S006', 'Relation': '同宿舍室友'},
    {'Source': 'S007', 'Target': 'S008', 'Relation': '同级同学'},

    # 选课关系 (8 条)
    {'Source': 'S001', 'Target': 'C101', 'Relation': '选修'},
    {'Source': 'S002', 'Target': 'C101', 'Relation': '选修'},
    {'Source': 'S003', 'Target': 'C101', 'Relation': '选修'},
    {'Source': 'S004', 'Target': 'C102', 'Relation': '选修'},
    {'Source': 'S005', 'Target': 'C103', 'Relation': '选修'},
    {'Source': 'S006', 'Target': 'C103', 'Relation': '选修'},
    {'Source': 'S007', 'Target': 'C104', 'Relation': '选修'},
    {'Source': 'S008', 'Target': 'C104', 'Relation': '选修'},

    # 老师授课关系 (4 条)
    {'Source': 'T001', 'Target': 'C101', 'Relation': '负责授课'},
    {'Source': 'T002', 'Target': 'C102', 'Relation': '负责授课'},
    {'Source': 'T003', 'Target': 'C103', 'Relation': '负责授课'},
    {'Source': 'T004', 'Target': 'C104', 'Relation': '负责授课'},

    # 社团关系 (6 条)
    {'Source': 'S003', 'Target': 'Org01', 'Relation': '参与活动'},
    {'Source': 'S004', 'Target': 'Org02', 'Relation': '参与活动'},
    {'Source': 'S005', 'Target': 'Org03', 'Relation': '参与活动'},
    {'Source': 'S006', 'Target': 'Org04', 'Relation': '任职'},
    {'Source': 'T001', 'Target': 'Org01', 'Relation': '指导老师'},
    {'Source': 'T004', 'Target': 'Org04', 'Relation': '指导老师'},

    # 师生/地点关系 (2 条)
    {'Source': 'S001', 'Target': 'Loc02', 'Relation': '居住在'},
    {'Source': 'S001', 'Target': 'T001', 'Relation': '请教学习'},
]

# --- 3. 转换为 DataFrame 并保存为 CSV 文件 ---

# 节点
nodes_df = pd.DataFrame(nodes_data)
# index=False 确保不将 DataFrame 的行号写入 CSV 文件
nodes_df.to_csv('nodes.csv', index=False, encoding='utf-8')
print(f"✅ nodes.csv 文件已自动生成。节点数: {len(nodes_data)}")

# 边
edges_df = pd.DataFrame(edges_data)
edges_df.to_csv('edges.csv', index=False, encoding='utf-8')
print(f"✅ edges.csv 文件已自动生成。边数: {len(edges_data)}")

print(f"总数据量 (节点 + 边): {len(nodes_data) + len(edges_data)} 条。")