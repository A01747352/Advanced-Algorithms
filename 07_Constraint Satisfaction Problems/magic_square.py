from typing import NamedTuple, cast
from csp import Constraint, CSP
from itertools import permutations, batched # itertools, una libreria (Python standard) muy util para combinatoria

type Grid = list[list[int]]

# clase para (coordenadas en cuadricula)
class GridLocation(NamedTuple):
    row: int
    columt: int

# funcion para probas si es magic square
# magic square: suma de todas las filas, columnas y diagonales es la misma (= 15)
def is_magic_square(square: Grid) -> bool:
    ((a, b, c),
     (d, e, f),
     (g, h, i)) = square
    # compare rows, columns, and diagonals
    return (   (a + b + c) # Rows
            == (d + e + f)
            == (g + h + i)
            == (a + d + g) # Columns
            == (b + e + h)
            == (c + f + i)
            == (a + e + i) # Diagonals
            == (c + e + g))

# funcion para covertir a cuadricula (cuadrado)
def convert_to_grid(assignment: dict[int, GridLocation]) -> Grid:
    square: Grid = [[0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0]]
    for var, (row, column) in assignment.items():
        square[row][column] = var
    return square

# Clase para la restriccion de magic square
class MagicSquareConstraint(Constraint[int, GridLocation]):

    def _init_(self, variables: list[int]) -> None:
        super()._init_(variables)
        self.variables: list[int] = variables
    
    def satisfied(self, assignment: dict[int, GridLocation]) -> bool:
        if len(assignment) != len(set(assignment.values())):
            return False
        if len(assignment) < 9:
            return True
        return is_magic_square(convert_to_grid(assignment))

# Funcion para resolver el magic square
def solve_magic_square() -> None:
    # Variables son los números del 1 al 9
    variables: list[int] = list(range(1, 10))
    # Ubicaciones posibles en la cuadrícula 3x3
    all_grid_locations: list[GridLocation] = [GridLocation(r, c)
                                              for r in range(3)
                                              for c in range(3)]
    # Dominios: cada número del 1 al 9 puede ir en cualquiera de las 9 ubicaciones
    domains: dict[int, list[GridLocation]] = {
        var: all_grid_locations for var in variables
    }
    # Crea la instancia del CSP con variables y dominios
    csp: CSP[int, GridLocation] = CSP(variables, domains) # Corregido: inicializa CSP
    # Agrega la restricción específica del cuadrado mágico
    csp.add_constraint(MagicSquareConstraint(variables))
    # Realiza la búsqueda de la solución
    solution: dict[int, GridLocation] | None = csp.backtracking_search()
    if solution:
        print(convert_to_grid(solution))
    else:
        print("No solution found :( ...")

# funcion fuerza bruta
def brute_force_magic_square() -> None:
    for perm in permutations(range(1, 10)):
        grid: Grid = cast(Grid, list(batched(perm, 3)))
        if is_magic_square(grid):
            print(grid)

# flujo principal
if __name__ == "_main_":
    # a: GridLocation = GridLocation(1, 1)
    # b: GridLocation = GridLocation(0, 1)
    # print(a, b)
    # print(a == b)
    # print(a.row)
    # print(a[0])
    # r, c = a
    # print(r, c)
    # print(hash(a))
    print(is_magic_square([[4, 3, 8],[9, 5, 1],[2, 7, 6]])) # Ejemplo real
    print(is_magic_square([[1, 2, 3],[4, 5, 6],[7, 8, 9]])) # ejemplo falso
    print(solve_magic_square())
