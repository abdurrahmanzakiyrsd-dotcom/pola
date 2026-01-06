import pygame,sys,random
from pygame.math import Vector2

class PLAYER:
    def __init__(self):
        self.body = [Vector2(7,7)]
        self.direction = Vector2(0,0)
        self.is_moving = False

        self.animations = {
            "atas": [],
            "bawah": [],
            "kiri": [],
            "kanan": []
        }

        for arah in self.animations:
            for i in range(4):
                img = pygame.image.load(f"graphics/{arah}/{i}.png").convert_alpha()
                img = pygame.transform.scale(img, (cell_size, cell_size))
                self.animations[arah].append(img)

        self.frame_index = 0
        self.animation_speed = 0.2
        self.direction_name = "kanan"
        self.cihuyy_sound = pygame.mixer.Sound("sound/cihuyy.MP3")
        self.sound_channel = pygame.mixer.Channel(1)

    def animate(self):
        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.animations[self.direction_name]):
            self.frame_index = 0


    def gambar_player(self):
        if self.is_moving:
            self.animate()
        else:
            self.frame_index = 0

        image = self.animations[self.direction_name][int(self.frame_index)]

        x = self.body[0].x * cell_size
        y = self.body[0].y * cell_size

        screen.blit(image, (x, y))


    def move_player(self):
        if self.direction != Vector2(0,0):
            self.is_moving = True
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            body_copy.pop()
            self.body = body_copy
        else:
            self.is_moving = False

    def play_cihuyy_sound(self):
        self.sound_channel.play(self.cihuyy_sound)

    def reset(self):
        self.body = [Vector2(7,7)]
        self.direction = Vector2(0,0)

class POLA:
    def __init__(self):
        self.randomize()
        self.shape = random.choice(["Square","Circle","Triangle"])

    def randomize(self):
        self.pos = Vector2(
            random.randint(0,cell_number-1),
            random.randint(2,cell_number-1)
        )

    def gambar_pola(self):
        
        x = int(self.pos.x * cell_size + 5)
        y = int(self.pos.y * cell_size + 5)
        b = 30

        if self.shape == "Square":
            pygame.draw.rect(screen,(0,0,255),(x,y,b,b))
            pygame.draw.rect(screen,(0,0,0),(x,y,b,b),2)
        elif self.shape == "Circle":
            pygame.draw.circle(
                screen,(0,0,255),
                (x+b//2, y+b//2),
                b//2
            )
            pygame.draw.circle(
                screen,(0,0,0),
                (x+b//2, y+b//2),
                b//2,2
            )
        elif self.shape == "Triangle":
            pygame.draw.polygon(
                screen,(0,0,255),
                [(x+b//2,y),
                 (x,y+b),
                 (x+b,y+b)]
            )
            pygame.draw.polygon(
                screen,(0,0,0),
                [(x+b//2,y),
                 (x,y+b),
                 (x+b,y+b)],2
            )

class MAIN:
    def __init__(self):
        self.player = PLAYER()
        self.pola = POLA()
        self.font = game_font
        self.spawn_pola()
        self.score = 0


    def spawn_pola(self):
        self.pola_list = [POLA() for _ in range(3)]
        self.target_pola = random.choice(self.pola_list)

    def draw_element(self):
        self.lantai()

        for pola in self.pola_list:
            pola.gambar_pola()

        self.player.gambar_player()
        self.draw_text()
        self.draw_score()
        

    def draw_text(self):
        text = f"Cari bentuk : {self.target_pola.shape.upper()} !!!"
        text_surface = self.font.render(text, True, (0,0,0))
        text_x = 180
        text_y = 20
        text_rect = text_surface.get_rect(center = (text_x,text_y))

        kt_rect = text_rect.copy()
        kt_rect.inflate_ip(30,12)

        pygame.draw.rect(screen,'white',kt_rect)
        screen.blit(text_surface,text_rect)
        pygame.draw.rect(screen,(0,0,0),kt_rect,2)

    def lantai(self):
        lantai_color = ('white')
        for row in range(cell_number):
            if row % 2 == 0:
                for col in range(cell_number):
                    if col % 2 == 0:
                        lantai_rect = pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                        pygame.draw.rect(screen,lantai_color,lantai_rect)
            else:
                for col in range(cell_number):
                    if col % 2 != 0:
                        lantai_rect = pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                        pygame.draw.rect(screen,lantai_color,lantai_rect)

    def update(self):
        self.player.move_player()
        self.check_collision()
        self.check_fail()

    def check_collision(self):
        for pola in self.pola_list:
            if pola.pos == self.player.body[0]:
                if pola.shape == self.target_pola.shape:
                    self.score += 1
                    self.player.play_cihuyy_sound()
                    self.spawn_pola()
                else:
                    self.game_over()

    def check_fail(self):
        head = self.player.body[0]
        if not 0 <= head.x < cell_number or not 0 <= head.y < cell_number:
            self.game_over()

    def game_over(self):
        self.player.reset()
        self.score = 0
        self.spawn_pola()

    def draw_score(self):
        score_text = f"Score : {self.score}"
        score_surface = self.font.render(score_text, True,(0,0,0))
        score_x = int(cell_size * cell_number - 140)
        score_y = int(20)
        score_rect = score_surface.get_rect(center = (score_x,score_y))
        
        k2_rect = score_rect.copy()
        k2_rect.inflate_ip(30,12)

        # inflate_ip = untuk membesarkan ukuran gambar (x = lebar,y = tinggi)

        pygame.draw.rect(screen,'white',k2_rect)
        screen.blit(score_surface,score_rect)
        pygame.draw.rect(screen,(0,0,0),k2_rect,2)

pygame.mixer.pre_init(44100, -16, 2, 100)
pygame.init()
cell_size = 40
cell_number = 15
screen = pygame.display.set_mode((cell_number*cell_size,cell_number*cell_size))
pygame.display.set_caption('Mencari Pola')
icon = pygame.image.load("graphics/Icon/icon.png").convert_alpha()
pygame.display.set_icon(icon)
clock = pygame.time.Clock()
game_font = pygame.font.Font('Font/PoetsenOne-Regular.ttf', 25)

main_game = MAIN()

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == SCREEN_UPDATE:
            main_game.update()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                main_game.player.direction = Vector2(0,-1)
                main_game.player.direction_name = "atas"

            if event.key == pygame.K_DOWN:
                main_game.player.direction = Vector2(0,1)
                main_game.player.direction_name = "bawah"

            if event.key == pygame.K_LEFT:
                main_game.player.direction = Vector2(-1,0)
                main_game.player.direction_name = "kiri"

            if event.key == pygame.K_RIGHT:
                main_game.player.direction = Vector2(1,0)
                main_game.player.direction_name = "kanan"


    screen.fill((200,200,200))
    main_game.draw_element()
    pygame.display.update()
    clock.tick(60)
