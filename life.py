import pathlib
import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self,
        size: tp.Tuple[int, int],
        randomize: bool = True,
        max_generations: tp.Optional[float] = float("inf"),
    ) -> None:
        # Размер клеточного поля
        self.rows, self.cols = size
        # Предыдущее поколение клеток
        self.prev_generation = self.create_grid()
        # Текущее поколение клеток
        self.curr_generation = self.create_grid(randomize=randomize)
        # Максимальное число поколений
        self.max_generations = max_generations
        # Текущее число поколений
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:

        a = [0]
        if randomize:
            a = [0, 1]
        n = [[random.choice(a) for _ in range(self.cols)] for _ in range(self.rows)]
        return n

    def get_neighbours(self, cell: Cell) -> Cells:

        [x, y] = cell
        rects = self.curr_generation

        cells = []
        for m in range(max(x - 1, 0), min(x + 2, self.rows)):
            for n in range(max(y - 1, 0), min(y + 2, self.cols)):
                if [m, n] != [x, y] and rects[m][n] == 1:
                    cells.append(1)
                elif [m, n] != [x, y]:
                    cells.append(0)
        return cells

    def get_next_generation(self) -> Grid:
        rects = self.curr_generation
        ngrid = self.create_grid()

        for x in range(self.rows):
            for y in range(self.cols):
                if (
                    sum(self.get_neighbours([x, y])) < 2 or sum(self.get_neighbours([x, y])) > 3
                ) and rects[x][y] == 1:
                    ngrid[x][y] = 0
                elif rects[x][y] == 1 and (
                    sum(self.get_neighbours([x, y])) == 2 or sum(self.get_neighbours([x, y])) == 3
                ):
                    ngrid[x][y] = 1
                elif rects[x][y] == 0 and sum(self.get_neighbours([x, y])) == 3:
                    ngrid[x][y] = 1
                else:
                    ngrid[x][y] = rects[x][y]

        return ngrid

    def step(self) -> None:
        grid = self.curr_generation
        self.prev_generation = grid
        self.curr_generation = self.get_next_generation()
        self.generations += 1
        pass

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.max_generations >= self.generations

    @property
    def is_changing(self) -> bool:
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        grid = []
        for i in filename:
            grid.append([int(c) for c in i.strip()])
        return GameOfLife((len(filename), len(filename[0])), curr_generation=grid)

    def save(self, filename: pathlib.Path) -> None:
        s = ""
        grid = self.curr_generation
        for i in grid:
            for j in grid:
                s += str(grid[i][j])
            s += "\n"

        filename.write(s)

        pass
