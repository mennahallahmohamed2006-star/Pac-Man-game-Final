'''
            < PAC-MAN AI PROJECT >              

  team/                                               
    1 - منة الله محمد صالح                            
    2 - رحمه محمود                                    
    3 - فرحة ابراهيم                                  
    4 - الاء محمد                                     
    5 - علا احمد                                      
'''

#  المكتبات
import pygame   # بنادي علي المكتبه الاعاب
import sys      # مكتبه النظام علشان اقدر اقفل اللعبه
import math
import random
import os
from collections import deque

#  تحميل الصوت
pygame.mixer.init()
base_dir = os.path.dirname(os.path.abspath(__file__))

try:
    start_sound     = pygame.mixer.Sound(os.path.join(base_dir, "start.wav"))
    collision_sound = pygame.mixer.Sound(os.path.join(base_dir, "collision.wav"))
    win_sound       = pygame.mixer.Sound(os.path.join(base_dir, "win.wav"))
    gameover_sound  = pygame.mixer.Sound(os.path.join(base_dir, "gameover.wav"))
    bg_sound        = pygame.mixer.Sound(os.path.join(base_dir, "bg.wav"))
except:
    print("تحذير: بعض ملفات الصوت غير موجودة، سيتم تجاهل تشغيلها.")
    class DummySound:
        def play(self, **kwargs): pass
        def stop(self): pass
    start_sound = collision_sound = win_sound = gameover_sound = bg_sound = DummySound()

#  خوارزمية BFS 
directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
def bfs(maze, start, target):
    queue   = deque([(start, [start])])
    visited = set()
    while queue:
        current_pos, path = queue.popleft()
        if current_pos == target:
            return path
        if current_pos in visited:
            continue
        visited.add(current_pos)
        r, c = current_pos
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= col < len(maze[0]) and maze[nr][nc] == 0:
                queue.append(((nr, nc), path + [(nr, nc)]))
    return None

# كلاس المتاهة
class Maze:
    def __init__(self):
        self.data = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
            [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
            [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
            [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        self.tile_size   = 40            
        self.wall_color  = (0, 0, 150)   
        self.point_color = (255, 255, 0) 

        self.pellets = []
        for r in range(len(self.data)):
            for c in range(len(self.data[r])):
                if self.data[r][c] == 0:
                    self.pellets.append([
                        c * self.tile_size + self.tile_size // 2,
                        r * self.tile_size + self.tile_size // 2
                    ])

    def draw(self, screen):
        for row_index, row in enumerate(self.data):
            for col_index, cell in enumerate(row):
                x = col_index * self.tile_size
                y = row_index * self.tile_size
                if cell == 1:
                    pygame.draw.rect(screen, self.wall_color, (x, y, self.tile_size, self.tile_size))
                elif cell == 0:
                    center_x = x + self.tile_size // 2
                    center_y = y + self.tile_size // 2
                    pygame.draw.circle(screen, self.point_color, (center_x, center_y), 4)

#  إعداد الشاشة والمتغيرات
my_maze = Maze()
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man AI Project")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# الألوان
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# متغيرات اللعبة 
player_x, player_y = 60, 60
speed  = 4
score  = 0
lives  = 3
game_state = "start" 

ghosts = [ 
     [740, 540, 1.5],
    [740,  60, 1.8],
]

mouth_angle = 0
mouth_speed = 3
angle_offset = 0

def can_move(x, y, maze_data, tile_size):
    col = int(x // tile_size)
    row = int(y // tile_size)
    if 0 <= row < len(maze_data) and 0 <= col < len(maze_data[0]):
        return maze_data[row][col] == 0 or maze_data[row][col] == -1
    return False

def draw_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def reset_game():
    global score, lives, player_x, player_y, game_state, ghosts
    score = 0
    lives = 3
    player_x, player_y = 60, 60
    ghosts = [[740, 540, 2.2], [740, 60, 2.5]]
    # إعادة النقاط للمتاهة
    my_maze.pellets = []
    for r in range(len(my_maze.data)):
        for c in range(len(my_maze.data[r])):
            if my_maze.data[r][c] == -1: my_maze.data[r][c] = 0
            if my_maze.data[r][c] == 0:
                my_maze.pellets.append([c * 40 + 20, r * 40 + 20])
    game_state = "playing"
    start_sound.play()
    bg_sound.play(loops=-1)

#  حلقة اللعبة الرئيسية 
running = True
while running:
    #  معالجة الأحداث 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # التحكم في التنقل بين الشاشات 
        if game_state == "start":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                reset_game()
        elif game_state == "game_over":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                reset_game()

    if game_state == "start":
        screen.fill((50, 50, 50))
        draw_text("Press SPACE to Start", WIDTH//2 - 120, HEIGHT//2)
        pygame.display.update()

    elif game_state == "game_over":
        screen.fill(BLACK)
        draw_text("GAME OVER", WIDTH//2 - 60, HEIGHT//2 - 50)
        draw_text("Press R to Restart", WIDTH//2 - 90, HEIGHT//2)
        pygame.display.update()

    elif game_state == "playing":
        screen.fill(BLACK)

        #  حركة اللاعب 
        keys = pygame.key.get_pressed()
        new_x, new_y = player_x, player_y

        if keys[pygame.K_RIGHT]:
            new_x += speed
            angle_offset = 0
        elif keys[pygame.K_LEFT]:
            new_x -= speed
            angle_offset = 180
        elif keys[pygame.K_UP]:
            new_y -= speed
            angle_offset = 90
        elif keys[pygame.K_DOWN]:
            new_y += speed
            angle_offset = 270

        if can_move(new_x, new_y, my_maze.data, my_maze.tile_size):
            player_x, player_y = new_x, new_y

         # حركه الاشباح
        for g in ghosts:
            new_gx, new_gy = g[0], g[1]
            ghost_speed = g[2]

            # الاشباح تتحرك بشكل مستمر
            if player_x > g[0]: 
                test_gx = g[0] + ghost_speed
                if can_move(test_gx, g[1], my_maze.data, my_maze.tile_size):
                    g[0] = test_gx
            elif player_x < g[0]:
                test_gx = g[0] - ghost_speed
                if can_move(test_gx, g[1], my_maze.data, my_maze.tile_size):
                    g[0] = test_gx

            if player_y > g[1]:
                test_gy = g[1] + ghost_speed
                if can_move(g[0], test_gy, my_maze.data, my_maze.tile_size):
                    g[1] = test_gy
            elif player_y < g[1]:
                test_gy = g[1] - ghost_speed
                if can_move(g[0], test_gy, my_maze.data, my_maze.tile_size):
                    g[1] = test_gy

            # التصادم مع الأشباح 
            if math.hypot(player_x - g[0], player_y - g[1]) < 10:
                collision_sound.play()
                lives -= 1
                player_x, player_y = 60, 60  
                if lives <= 0:
                    bg_sound.stop()
                    gameover_sound.play()
                    game_state = "game_over"

        #  جمع النقاط 
        for p in my_maze.pellets[:]:
            if math.hypot(player_x - p[0], player_y - p[1]) < 15:
                my_maze.pellets.remove(p)
                score += 10
                grid_col = int(player_x // my_maze.tile_size)
                grid_row = int(player_y // my_maze.tile_size)
                my_maze.data[grid_row][grid_col] = -1  

        #  الرسم على الشاشة 
        my_maze.draw(screen)

        mouth_angle += mouth_speed
        if mouth_angle > 30 or mouth_angle < 0:
            mouth_speed *= -1

        start_angle = math.radians(angle_offset + mouth_angle)
        end_angle   = math.radians(angle_offset + 360 - mouth_angle)

        pygame.draw.arc(
            screen, (255, 255, 0),
            (int(player_x) - 15, int(player_y) - 15, 30, 30),
            start_angle, end_angle, 15
        )

        for g in ghosts:
            pygame.draw.circle(screen, (255, 0, 0), (int(g[0]), int(g[1])), 15)

        # Score & Lives
        draw_text(f"Score: {score}", 10, 10)
        draw_text(f"Lives: {lives}", 10, 40)

        pygame.display.flip()

        # فحص الفوز
        remaining_pellets = any(0 in row for row in my_maze.data)
        if not remaining_pellets:
            bg_sound.stop()
            win_sound.play()
            screen.fill(BLACK)
            draw_text("YOU WIN!", WIDTH//2 - 50, HEIGHT//2)
            pygame.display.flip()
            pygame.time.delay(3000)
            game_state = "game_over"

    clock.tick(60)

pygame.quit()
sys.exit()