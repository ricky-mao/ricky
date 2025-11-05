import random
import os

class Game2048CLI:
    def __init__(self, size=4):
        self.size = size
        self.grid = [[0]*size for _ in range(size)]
        self.start_game()

    def start_game(self):
        self.add_new_tile()
        self.add_new_tile()
        self.print_grid()

    def add_new_tile(self):
        empty = [(i,j) for i in range(self.size) for j in range(self.size) if self.grid[i][j]==0]
        if empty:
            i,j = random.choice(empty)
            self.grid[i][j] = random.choice([2,4])

    def stack(self):
        new_grid = [[0]*self.size for _ in range(self.size)]
        for i in range(self.size):
            pos = 0
            for j in range(self.size):
                if self.grid[i][j] != 0:
                    new_grid[i][pos] = self.grid[i][j]
                    pos += 1
        self.grid = new_grid

    def combine(self):
        for i in range(self.size):
            for j in range(self.size-1):
                if self.grid[i][j] != 0 and self.grid[i][j] == self.grid[i][j+1]:
                    self.grid[i][j] *= 2
                    self.grid[i][j+1] = 0

    def reverse(self):
        for i in range(self.size):
            self.grid[i].reverse()

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]

    def move(self, direction):
        if direction == 'w':
            self.transpose()
            self.stack()
            self.combine()
            self.stack()
            self.transpose()
        elif direction == 's':
            self.transpose()
            self.reverse()
            self.stack()
            self.combine()
            self.stack()
            self.reverse()
            self.transpose()
        elif direction == 'a':
            self.stack()
            self.combine()
            self.stack()
        elif direction == 'd':
            self.reverse()
            self.stack()
            self.combine()
            self.stack()
            self.reverse()
        else:
            return
        self.add_new_tile()
        self.print_grid()
        if self.check_game_over():
            print("Game Over!")
            exit()

    def print_grid(self):
        os.system('clear' if os.name=='posix' else 'cls')
        print("\n".join(["\t".join([str(cell) if cell !=0 else '.' for cell in row]) for row in self.grid]))

    def check_game_over(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j]==0:
                    return False
        for i in range(self.size):
            for j in range(self.size-1):
                if self.grid[i][j]==self.grid[i][j+1]:
                    return False
        for j in range(self.size):
            for i in range(self.size-1):
                if self.grid[i][j]==self.grid[i+1][j]:
                    return False
        return True

if __name__ == '__main__':
    game = Game2048CLI()
    while True:
        move = input("Enter move (w/a/s/d): ").lower()
        game.move(move)