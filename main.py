import pandas as pd
import networkx as nx
from pyvis.network import Network

# --- 1. 读取数据并初始化图谱 ---
print("--- 1. 读取数据并初始化图谱 ---")
try:
    # 假设数据文件在同一目录下
    nodes_df = pd.read_csv('nodes.csv')
    edges_df = pd.read_csv('edges.csv')
except FileNotFoundError:
    print("错误：请确保 nodes.csv 和 edges.csv 文件在 main.py 的同一目录下。")
    exit()

# 使用无向图 ，忽略关系方向找到更短的路径
G = nx.Graph()

# --- 2. 添加节点及其属性 ---
for index, row in nodes_df.iterrows():
    # 为 pyvis 可视化准备颜色和大小（节点越大，表示越重要）
    node_color = ''
    if row['Type'] == '学生':
        node_color = '#4CAF50'  # 绿色
    elif row['Type'] == '课程':
        node_color = '#2196F3'  # 蓝色
    elif row['Type'] == '社团':
        node_color = '#FF9800'  # 橙色
    elif row['Type'] == '老师':
        node_color = '#E91E63'  # 红色
    else:
        # 处理未识别类型，避免 node_color 为空
        node_color = '#9C27B0'  # 默认灰色

    node_title = f"ID: {row['ID']}\n名称: {row['Name']}\n类型: {row['Type']}\n专业: {row['Major']}"

    G.add_node(
        row['ID'],
        label=row['Name'],  # pyvis/networkx 显示的名称
        type=row['Type'],  # 实体类型
        major=row['Major'],  # 实体其他属性
        color=node_color,  # pyvis 颜色
        size=15,  # 初始大小
        title = node_title
    )

print(f"成功添加 {G.number_of_nodes()} 个节点。")

# --- 3. 添加边及其属性  ---
for index, row in edges_df.iterrows():
    # 根据关系类型设置权重，用于最短路径计算
    relation = row['Relation']

    if relation in ['请教', '指导', '导师']:
        edge_weight = 1  # 强关系，路径短
    elif relation in ['选修', '授课']:
        edge_weight = 2  # 一般关系
    elif relation in ['参与', '加入']:
        edge_weight = 5  # 弱关系，路径长，倾向于避开
    else:
        edge_weight = 3

    G.add_edge(
        row['Source'],
        row['Target'],
        label=relation,
        title=relation,
        color='gray',
        weight=edge_weight  # 使用基于关系的新权重
    )

print(f"成功添加 {G.number_of_edges()} 条边。")

# --- 4. 图谱分析：中心度分析（找出关键人物） ---
print("\n--- 4. 图谱分析：中心度分析（找出关键人物） ---")

# 计算节点的度中心性（一个节点连接了多少其他节点）
degree_centrality = nx.degree_centrality(G)

# 找出中心度最高的前3个节点
top_3_nodes = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:3]

print("网络中活跃度最高的3个实体：")
for node_id, score in top_3_nodes:
    node_name = G.nodes[node_id]['label']
    print(f"- {node_name} ({node_id})，中心度：{score:.4f}")
    # 同时增大这些关键节点的大小，使其在可视化中更突出
    G.nodes[node_id]['size'] = 35
    G.nodes[node_id]['color'] = '#FFD700'  # 标为金色

# --- 5. 图谱分析：最短路径查询（社交路径） ---
print("\n--- 5. 图谱分析：最短路径查询（社交路径） ---")

# 选取两个节点进行最短路径查询
source_id = 'T002'
target_id = 'T001'

try:
    # 寻找权重总和最小的路径
    shortest_path =nx.shortest_path( G, source=source_id, target=target_id, weight='weight')
    path_names = [G.nodes[node]['label'] for node in shortest_path]

    print(f"\n寻找 {G.nodes[source_id]['label']} 到 {G.nodes[target_id]['label']} 的最短社交路径：")
    print(" -> ".join(path_names))
    print(f"路径长度：{len(shortest_path) - 1} 步")

    # 可视化中高亮路径的连接线，不改变节点颜色
    for i in range(len(shortest_path) - 1):  # 循环次数减少1，只处理边
        node_id = shortest_path[i]
        next_node_id = shortest_path[i + 1]

        # 只修改边的颜色
        try:
            G.edges[node_id, next_node_id]['color'] = '#FF0000'  # 路径边标为红色
        except Exception:
            pass

except nx.NetworkXNoPath:
    print(f"在当前网络中，{G.nodes[source_id]['label']} 和 {G.nodes[target_id]['label']} 之间没有路径相连。")

# --- 6. 交互式可视化（使用 Pyvis） ---
print("\n--- 6. 交互式可视化：生成图谱文件 ---")
net = Network(
    height="100vh",  # 消除上下留白
    width="100%",
    bgcolor="#222222",
    font_color="white",
    notebook=False,
    cdn_resources='local'
)

# 导入 NetworkX 图到 pyvis
net.from_nx(G)


# 使用 net.barnes_hut() 增加连线长度和排斥力
net.barnes_hut(spring_length=250, gravity=-8000)

# 保存为 HTML 文件
net.save_graph('campus_kg.html')

print("\n图谱已成功生成！请在浏览器中打开项目文件夹中的 'campus_kg.html' 文件查看。")
print("报告中请附上图谱截图和分析结果。")