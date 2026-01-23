import pathlib
import typing as tp
import random

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """ Прочитать Судоку из указанного файла """
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in "123456789."]
    grid = group(digits, 9)
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывод Судоку """
    width = 2
    line = "+".join(["-" * (width * 3)] * 3)
    for row in range(9):
        print(
            "".join(
                grid[row][col].center(width) + ("|" if str(col) in "25" else "") for col in range(9)
            )
        )
        if str(row) in "25":
            print(line)
    print()


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """
    Сгруппировать значения values в список, состоящий из списков по n элементов"""
    matrix = []
    i = 0
    while i < len(values):
        matrix.append(values[i:i + n])
        i += n
    return matrix


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера строки, указанной в pos """
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера столбца, указанного в pos """
    col = []
    r = 0
    while r < len(grid):
        col.append(grid[r][pos[1]])
        r += 1
    return col


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения из квадрата, в который попадает позиция pos """
    size = len(grid)
    block_size = int(size ** 0.5)

    row, col = pos
    start_row = (row // block_size) * block_size
    start_col = (col // block_size) * block_size

    block = []
    for r in range(start_row, start_row + block_size):
        for c in range(start_col, start_col + block_size):
            block.append(grid[r][c])
    return block

def find_empty_positions(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле """
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == ".":
                return (i, j)
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    """Вернуть множество возможных значения для указанной позиции """
    size = len(grid)
    possible = set(str(i) for i in range(1, size + 1))

    used = set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    if "." in used:
        used.remove(".")
    return possible - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """ Решение пазла, заданного в grid """
    pos = find_empty_positions(grid)
    if not pos:
        return grid  #пустых клеток нет значит решено

    row, col = pos
    values = find_possible_values(grid, pos)

    for value in values:
        grid[row][col] = value
        result = solve(grid)
        if result:
            return result
        grid[row][col] = "."  

    return None



def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """ Если решение solution верно, то вернуть True, в противном случае False """
    size = len(solution)
    if size != 9:
        return False

    for row in solution:
        if len(row) != 9:
            return False
        if "." in row:
            return False

    must = set(str(i) for i in range(1, 10))

    #строки
    for i in range(9):
        if set(get_row(solution, (i, 0))) != must:
            return False

    #столбцы
    for j in range(9):
        if set(get_col(solution, (0, j))) != must:
            return False

    #блоки
    for br in (0, 3, 6):
        for bc in (0, 3, 6):
            if set(get_block(solution, (br, bc))) != must:
                return False
            
    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """Генерация судоку заполненного на N элементов """
    if N < 0:
        N = 0
    if N > 81:
        N = 81

    if N == 0:
        return [["."] * 9 for _ in range(9)]

    full = []
    for r in range(9):
        row = []
        for c in range(9):
            val = (r * 3 + r // 3 + c) % 9 + 1
            row.append(str(val))
        full.append(row)

    holes = 81 - N
    while holes > 0:
        i = random.randint(0, 8)
        j = random.randint(0, 8)
        if full[i][j] != ".":
            full[i][j] = "."
            holes -= 1

    return full
    


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        grid = read_sudoku(fname)
        display(grid)
        solution = solve(grid)
        if not solution:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(solution)