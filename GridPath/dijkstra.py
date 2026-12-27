import heapq


def dijkstra(graph, start, goal):
    """计算非负权图中从起点到终点的最短路径。"""

    # 1. 检查起点和终点
    if start not in graph or goal not in graph:
        raise ValueError("起点或终点不存在")

    # 2. 检查边权
    for neighbors in graph.values():
        for neighbor, weight in neighbors.items():
            if neighbor not in graph:
                raise ValueError("邻接节点不存在")

            if weight < 0:
                raise ValueError("Dijkstra不支持负权边")

    # 3. 初始化距离
    distances = {
        node: float("inf")
        for node in graph
    }

    distances[start] = 0

    # 4. 记录前驱节点
    parent = {start: None}

    # 5. 初始化优先队列
    queue = [(0, start)]

    # 6. 记录已确定最短距离的节点
    visited = []

    # 7. 开始搜索
    while queue:

        current_distance, current_node = heapq.heappop(queue)

        # 跳过已经失效的距离记录
        if current_distance > distances[current_node]:
            continue

        visited.append(current_node)

        # 终点最短距离已经确定
        if current_node == goal:
            break

        # 8. 遍历邻居节点
        for neighbor, weight in graph[current_node].items():

            new_distance = current_distance + weight

            # 9. 松弛操作
            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance

                parent[neighbor] = current_node

                heapq.heappush(
                    queue,
                    (new_distance, neighbor)
                )

    # 10. 判断终点是否可达
    if distances[goal] == float("inf"):
        return {
            "path": None,
            "distance": float("inf"),
            "visited": visited
        }

    # 11. 路径回溯
    path = []
    node = goal

    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()

    # 12. 返回搜索结果
    return {
        "path": path,
        "distance": distances[goal],
        "visited": visited
    }


if __name__ == "__main__":

    graph = {
        "A": {"B": 8, "C": 3},
        "B": {"A": 8, "C": 2, "D": 1, "E": 9},
        "C": {"A": 3, "B": 2, "D": 7},
        "D": {"B": 1, "C": 7, "E": 4},
        "E": {"B": 9, "D": 4}
    }

    result = dijkstra(graph, "A", "E")

    print("===== Dijkstra 最短路径实验 =====")

    print("最短路径：", result["path"])

    print("最短距离：", result["distance"])

    print("节点确定顺序：", result["visited"])