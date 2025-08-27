import pygame
import random

pygame.init()

width, height = 300,600
block_size = 30
cols,rows = width//block_size, height//block_size
fps = 10

black=(0,0,0)
white = (255,255,255)
colors = [
    (0, 255, 255),
    (0, 0, 255), 
    (255, 165, 0),
    (255, 255, 0),
    (0, 255, 0),
    (128, 0, 128),
    (255, 0, 0)]

blocks = [
    [[1, 1, 1, 1]],                
    [[1, 0, 0], [1, 1, 1]],        
    [[0, 0, 1], [1, 1, 1]],        
    [[1, 1], [1, 1]],              
    [[0, 1, 1], [1, 1, 0]],        
    [[0, 1, 0], [1, 1, 1]],        
    [[1, 1, 0], [0, 1, 1]]         
]

class Tetromino:
    def __init__(self,x,y,shape):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = random.choice(colors)

    def image(self):
        return self.shape
        
    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

def create(fixed={}):
    grid = [[black for _ in range(cols)]for _ in range(rows)]
    for (x,y), color in fixed.items():
        grid[y][x] = color
    return grid

def collision(tetromino, grid):
    for i, line in enumerate(tetromino.shape):
        for j, val in enumerate(line):
            if val:
                if(tetromino.x + j<0 or tetromino.x + j >= cols or tetromino.y + i >= rows or grid[tetromino.y + i][tetromino.x +j]!= black):
                    return True
    return False

def fix(tetromino,fixed):
    for i, line in enumerate(tetromino.shape):
        for j,val in enumerate(line):
            if val:
                fixed[(tetromino.x+j,tetromino.y+i)] = tetromino.color

def rem(fixed):
    rem_lines = 0
    for y in range(rows-1, -1,-1):
        if all((x,y)in fixed for x in range(cols)):
            rem_lines+=1
            for x in range(cols):
                del fixed[(x,y)]
            for(x2,y2) in sorted(list(fixed.keys()),key=lambda k:k[1]):
                if y2<y:
                    fixed[(x2,y2+1)] = fixed.pop((x2,y2))
    return rem_lines

def draw_window(win,grid):
    win.fill(black)
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(win,grid[y][x],(x*block_size,y*block_size, block_size,block_size),0)
            pygame.draw.rect(win,white,(x*block_size,y*block_size,block_size,block_size),1)
    pygame.display.update()

def main():
    win = pygame.display.set_mode((width,height))
    pygame.display.set_caption("Tetris")
    fixed={}
    grid = create(fixed)
    switch = False
    running = True
    clock = pygame.time.Clock()
    current = Tetromino(cols//2-2,0,random.choice(blocks))
    while running:
        grid = create(fixed)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current.x-=1
                    if collision(current,grid):
                        current.x+=1
                elif event.key == pygame.K_RIGHT:
                    current.x+=1
                    if collision(current,grid):
                        current.x-=1
                elif event.key == pygame.K_DOWN:
                    current.y+=1
                    if collision(current,grid):
                        current.y-=1
                        switch = True
                elif event.key == pygame.K_UP:
                    current.rotate()
                    if collision(current,grid):
                        for _ in range(3):
                            current.rotate()

        current.y+=1
        if collision(current,grid):
            current.y -=1
            switch = True

        for i,line in enumerate(current.shape):
            for j, val in enumerate(line):
                if val and 0 <= current.y+i < rows:
                    grid[current.y+i][current.x+j] = current.color
        if switch:
            fix(current,fixed)
            rem(fixed)
            current = Tetromino(cols//2-2,0,random.choice(blocks))
            if collision(current,grid):
                print("Game Over")
                running = False
            switch = False

        draw_window(win,grid)
        clock.tick(fps)
    pygame.quit()
if __name__ == '__main__':
    main()