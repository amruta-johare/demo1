class Robot:
    def __init__(self, grid, start):
        self.grid = grid
        self.pos = start
        self.carry = None

    def move(self, direction):
        x, y = self.pos
        if direction == 'up':    x -= 1
        if direction == 'down':  x += 1
        if direction == 'left':  y -= 1
        if direction == 'right': y += 1
        
        if 0 <= x < len(self.grid) and 0 <= y < len(self.grid[0]):
            if self.grid[x][y] != '#':      # '#' = obstacle
                self.pos = (x,y)

    def pick(self):
        if self.grid[self.pos[0]][self.pos[1]] == 'P':
            self.carry = 'item'

    def drop(self):
        if self.grid[self.pos[0]][self.pos[1]] == 'D':
            self.carry = None
