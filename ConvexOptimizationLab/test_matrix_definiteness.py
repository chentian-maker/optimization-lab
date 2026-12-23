import unittest
import numpy as np

from matrix_definiteness import classify_matrix


class TestMatrixDefiniteness(unittest.TestCase):

    # 1. 正定矩阵
    def test_positive_definite(self):

        H = [[6, 2], [2, 8]]

        result, eigenvalues = classify_matrix(H)

        self.assertEqual(result, "正定矩阵")

        self.assertTrue(np.all(eigenvalues > 0))

    # 2. 半正定矩阵
    def test_positive_semidefinite(self):

        H = [[2, 0], [0, 0]]

        result, _ = classify_matrix(H)

        self.assertEqual(result, "半正定矩阵")

    # 3. 负定矩阵
    def test_negative_definite(self):

        H = [[-2, 0], [0, -6]]

        result, _ = classify_matrix(H)

        self.assertEqual(result, "负定矩阵")

    # 4. 半负定矩阵
    def test_negative_semidefinite(self):

        H = [[-3, 0], [0, 0]]

        result, _ = classify_matrix(H)

        self.assertEqual(result, "半负定矩阵")

    # 5. 不定矩阵
    def test_indefinite(self):

        H = [[2, 0], [0, -4]]

        result, _ = classify_matrix(H)

        self.assertEqual(result, "不定矩阵")

    # 6. 零矩阵
    def test_zero_matrix(self):

        H = np.zeros((2, 2))

        result, _ = classify_matrix(H)

        self.assertEqual(result, "数值零矩阵")

    # 7. 浮点数容差
    def test_tolerance(self):

        H = [[-1e-15, 0], [0, 4]]

        result, _ = classify_matrix(H)

        self.assertEqual(result, "半正定矩阵")

    # 8. 非对称矩阵
    def test_asymmetric_matrix(self):

        H = [[1, 2], [3, 4]]

        with self.assertRaises(ValueError):
            classify_matrix(H)

    # 9. 非方阵
    def test_non_square_matrix(self):

        H = [[1, 2, 3], [4, 5, 6]]

        with self.assertRaises(ValueError):
            classify_matrix(H)

    # 10. 非法数值
    def test_invalid_values(self):

        H = [[np.nan, 0], [0, 2]]

        with self.assertRaises(ValueError):
            classify_matrix(H)

    # 11. 非法容差
    def test_invalid_tolerance(self):

        H = np.eye(2)

        with self.assertRaises(ValueError):
            classify_matrix(H, tol=-1)

    # 12. 特征值计算精度
    def test_eigenvalues(self):

        H = [[6, 2], [2, 8]]

        _, eigenvalues = classify_matrix(H)

        expected = np.array([
            7 - np.sqrt(5),
            7 + np.sqrt(5)
        ])

        np.testing.assert_allclose(
            eigenvalues,
            expected,
            rtol=1e-10,
            atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()