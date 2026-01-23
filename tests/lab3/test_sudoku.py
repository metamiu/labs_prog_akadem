# tests/lab3/test_sudoku.py

import unittest

from src.lab3.sudoku import (
    check_solution,
    group,
    find_empty_positions,
    find_possible_values,
    generate_sudoku,
    get_block,
    get_col,
    get_row,
    solve,
)


class SudokuTestCase(unittest.TestCase):
    def test_group(self):
        self.assertEqual(group([1, 2, 3, 4], 2), [[1, 2], [3, 4]])
        self.assertEqual(
            group([1, 2, 3, 4, 5, 6, 7, 8, 9], 3),
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        )
        self.assertEqual(group([], 3), [])
        self.assertEqual(group([1, 2, 3], 1), [[1], [2], [3]])
        self.assertEqual(group([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_get_row(self):
        grid = [
            ["1", "2", ".", "4", "5", "6", "7", "8", "9"],
            ["4", "5", "6", "7", "8", "9", "1", "2", "3"],
            ["7", "8", "9", "1", "2", "3", "4", "5", "6"],
            ["2", "3", "4", "5", "6", "7", "8", "9", "1"],
            ["5", "6", "7", "8", "9", "1", "2", "3", "4"],
            ["8", "9", "1", "2", "3", "4", "5", "6", "7"],
            ["3", "4", "5", "6", "7", "8", "9", "1", "2"],
            ["6", "7", "8", "9", "1", "2", "3", "4", "5"],
            ["9", "1", "2", "3", "4", "5", "6", "7", "8"],
        ]
        self.assertEqual(get_row(grid, (0, 0)), ["1", "2", ".", "4", "5", "6", "7", "8", "9"])
        self.assertEqual(get_row(grid, (4, 4)), ["5", "6", "7", "8", "9", "1", "2", "3", "4"])
        self.assertEqual(get_row(grid, (8, 8)), ["9", "1", "2", "3", "4", "5", "6", "7", "8"])

    def test_get_col(self):
        grid = [
            ["1", "2", ".", "4", "5", "6", "7", "8", "9"],
            ["4", "5", "6", "7", "8", "9", "1", "2", "3"],
            ["7", "8", "9", "1", "2", "3", "4", "5", "6"],
            ["2", "3", "4", "5", "6", "7", "8", "9", "1"],
            ["5", "6", "7", "8", "9", "1", "2", "3", "4"],
            ["8", "9", "1", "2", "3", "4", "5", "6", "7"],
            ["3", "4", "5", "6", "7", "8", "9", "1", "2"],
            ["6", "7", "8", "9", "1", "2", "3", "4", "5"],
            ["9", "1", "2", "3", "4", "5", "6", "7", "8"],
        ]
        self.assertEqual(get_col(grid, (0, 0)), ["1", "4", "7", "2", "5", "8", "3", "6", "9"])
        self.assertEqual(get_col(grid, (0, 4)), ["5", "8", "2", "6", "9", "3", "7", "1", "4"])
        self.assertEqual(get_col(grid, (8, 8)), ["9", "3", "6", "1", "4", "7", "2", "5", "8"])

    def test_get_block(self):
        grid = [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertEqual(get_block(grid, (0, 1)), ["5", "3", ".", "6", ".", ".", ".", "9", "8"])
        self.assertEqual(get_block(grid, (4, 7)), [".", ".", "3", ".", ".", "1", ".", ".", "6"])
        self.assertEqual(get_block(grid, (8, 8)), ["2", "8", ".", ".", ".", "5", ".", "7", "9"])
        self.assertEqual(get_block(grid, (2, 2)), ["5", "3", ".", "6", ".", ".", ".", "9", "8"])
        self.assertEqual(get_block(grid, (6, 0)), [".", "6", ".", ".", ".", ".", ".", ".", "."])

    def test_find_empty_positions(self):
        grid = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
        self.assertIsNone(find_empty_positions(grid))

        grid = [["1", "2", "."], ["4", "5", "6"], ["7", "8", "9"]]
        self.assertEqual(find_empty_positions(grid), (0, 2))

        grid = [["1", ".", "3"], ["4", ".", "6"], ["7", "8", "9"]]
        self.assertEqual(find_empty_positions(grid), (0, 1))

        grid = [[".", ".", "."], [".", ".", "."], [".", ".", "."]]
        self.assertEqual(find_empty_positions(grid), (0, 0))

    def test_find_possible_values(self):
        grid = [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertEqual(find_possible_values(grid, (0, 2)), {"1", "2", "4"})
        self.assertEqual(find_possible_values(grid, (4, 7)), {"2", "5", "9"})
        self.assertEqual(find_possible_values(grid, (8, 0)), {"1", "2", "3"})

    def test_solve_and_check_solution(self):
        grid = [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        expected_solution = [
            ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
            ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
            ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
            ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
            ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
            ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
            ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
            ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
            ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
        ]
        solution = solve(grid)
        self.assertIsNotNone(solution)
        self.assertEqual(solution, expected_solution)
        self.assertTrue(check_solution(solution))

    def test_check_solution_bad(self):
        correct_solution = [
            ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
            ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
            ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
            ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
            ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
            ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
            ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
            ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
            ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
        ]
        self.assertTrue(check_solution(correct_solution))

        incorrect_solution_row = [row[:] for row in correct_solution]
        incorrect_solution_row[8][8] = "5"
        self.assertFalse(check_solution(incorrect_solution_row))

        incorrect_solution_col = [row[:] for row in correct_solution]
        incorrect_solution_col[8][0] = "9"
        self.assertFalse(check_solution(incorrect_solution_col))

        incorrect_solution_block = [row[:] for row in correct_solution]
        incorrect_solution_block[7][0] = "5"
        self.assertFalse(check_solution(incorrect_solution_block))

    def test_generate_sudoku(self):
        grid = generate_sudoku(40)
        num_filled = sum(1 for row in grid for e in row if e != ".")
        self.assertEqual(num_filled, 40)
        solution = solve(grid)
        self.assertIsNotNone(solution)
        self.assertTrue(check_solution(solution))

        grid = generate_sudoku(0)
        num_filled = sum(1 for row in grid for e in row if e != ".")
        self.assertEqual(num_filled, 0)
        grid = generate_sudoku(81)
        num_filled = sum(1 for row in grid for e in row if e != ".")
        self.assertEqual(num_filled, 81)
        self.assertTrue(check_solution(grid))

        grid = generate_sudoku(1000)
        num_filled = sum(1 for row in grid for e in row if e != ".")
        self.assertEqual(num_filled, 81)
        self.assertTrue(check_solution(grid))


if __name__ == "__main__":
    unittest.main()
