import random
import typing as tp
from pprint import pprint as pp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
    ) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size

        # Устанавливаем размер окна
        self.screen_size = width, height
        # Создание нового окна
        self.screen = pygame.display.set_mode(self.screen_size)

        # Вычисляем количество ячеек по вертикали и горизонтали
        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        # Скорость протекания игры
        self.speed = speed

        self.grid

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        self.grid = self.create_grid(True)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_lines()

            self.draw_grid(self.grid)
            self.grid = self.get_next_generation()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        a = [0]
        if randomize:
            a = [0, 1]
        n = [[random.choice(a) for _ in range(self.cell_width)] for _ in range(self.cell_height)]
        return n

    def draw_grid(self, rects) -> None:
        """
        Отрисовка списка клеток с закрашиванием их в соответствующе цвета.
        """
        for x in range(0, self.width, self.cell_size):
            for y in range(0, self.height, self.cell_size):
                tx = x // self.cell_size
                ty = y // self.cell_size
                if rects[ty][tx] == 1:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("green"),
                        pygame.Rect(x, y, self.cell_size, self.cell_size),
                    )
                else:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("white"),
                        pygame.Rect(x, y, self.cell_size, self.cell_size),
                    )
        pass

    def get_neighbours(self, cell: Cell) -> Cells:
        [x, y] = cell
        rects = self.grid

        cells = []
        for m in range(max(x - 1, 0), min(x + 2, self.cell_height)):
            for n in range(max(y - 1, 0), min(y + 2, self.cell_width)):
                if [m, n] != [x, y] and rects[m][n] == 1:
                    cells.append(1)
                elif [m, n] != [x, y]:
                    cells.append(0)
        return cells

    def get_next_generation(self) -> Grid:
        rects = self.grid
        ngrid = self.create_grid()
        for x in range(self.cell_height):
            for y in range(self.cell_width):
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
