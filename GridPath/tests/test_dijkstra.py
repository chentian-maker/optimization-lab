import unittest
from dijkstra import dijkstra


class TestDijkstra(unittest.TestCase):

    def setUp(self):

        self.graph = {
            "A": {"B": 8, "C": 3},
            "B": {"A": 8, "C": 2, "D": 1, "E": 9},
            "C": {"A": 3, "B": 2, "D": 7},
            "D": {"B": 1, "C": 7, "E": 4},
            "E": {"B": 9, "D": 4}
        }

    # 测试1：最短路径
    def test_shortest_path(self):

        result = dijkstra(self.graph, "A", "E")

        self.assertEqual(
            result["path"],
            ["A", "C", "B", "D", "E"]
        )

    # 测试2：最短距离
    def test_shortest_distance(self):

        result = dijkstra(self.graph, "A", "E")

        self.assertEqual(result["distance"], 10)

    # 测试3：起点等于终点
    def test_start_equals_goal(self):

        result = dijkstra(self.graph, "A", "A")

        self.assertEqual(result["distance"], 0)
        self.assertEqual(result["path"], ["A"])

    # 测试4：终点不可达
    def test_unreachable(self):

        graph = {
            "A": {"B": 2},
            "B": {"A": 2},
            "C": {}
        }

        result = dijkstra(graph, "A", "C")

        self.assertIsNone(result["path"])

        self.assertEqual(
            result["distance"],
            float("inf")
        )

    # 测试5：负权边
    def test_negative_weight(self):

        graph = {
            "A": {"B": -2},
            "B": {}
        }

        with self.assertRaises(ValueError):
            dijkstra(graph, "A", "B")

    # 测试6：零权边
    def test_zero_weight(self):

        graph = {
            "A": {"B": 0, "C": 5},
            "B": {"C": 2},
            "C": {}
        }

        result = dijkstra(graph, "A", "C")

        self.assertEqual(result["distance"], 2)

    # 测试7：非法起点
    def test_invalid_start(self):

        with self.assertRaises(ValueError):
            dijkstra(self.graph, "X", "E")

    # 测试8：非法终点
    def test_invalid_goal(self):

        with self.assertRaises(ValueError):
            dijkstra(self.graph, "A", "X")

    # 测试9：节点确定顺序
    def test_visited_order(self):

        result = dijkstra(self.graph, "A", "E")

        self.assertEqual(
            result["visited"],
            ["A", "C", "B", "D", "E"]
        )

    # 测试10：失效记录不能重复访问
    def test_outdated_record(self):

        result = dijkstra(self.graph, "A", "E")

        visited = result["visited"]

        self.assertEqual(
            len(visited),
            len(set(visited))
        )


if __name__ == "__main__":
    unittest.main()