import pygame

class Gamespite(pygame.sprite.Sprite):
    def __init__(self,image,x,y,speed):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image),(65,65))
        self.x = x 
        self.y = y
        self.direction = "left"
        self.speed = speed

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
speed = 10

class Player(Gamespite):
    def update(self):
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_LEFT] and self.rect.x > 5:
            self.rect.x -= speed
        if keys_pressed[pygame.K_RIGHT] and self.rect.x < 595:
            self.rect.x += speed
        if keys_pressed[pygame.K_UP] and self.rect.y > 5:
            self.rect.y -= speed
        if keys_pressed[pygame.K_DOWN] and self.rect.y < 395:
            self.rect.y += speed

class Enemy(Gamespite):
    def update(self):
        if self.rect.x <= 470:
            self.direction = "right"
        if self.rect.x >= 700-80:
            self.direction = "left"

        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall (pygame.sprite.Sprite):
    def __init__(self, color,wall_x,wall_y,wall_w,wall_h):
        self.color = color
        self.width = wall_w
        self.height = wall_h
        self.image = pygame.Surface((self.width,self.height))
        self.image.fill(color)

        self.rect =self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    
    def draw_wall(self):
        window.blit(self.image,(self.rect.x, self.rect.y))

p1 = Player("hero.png",5,420,4)
musuh = Enemy("cyborg.png",600,420,4)
treasure = Gamespite("treasure.png",550,50,0)

blue = (0,0,255)
w1 = Wall(blue,100,20,550,10)
w2 = Wall(blue,100,480,450,10)
w3 = Wall(blue,100,20,10,380)
w4 = Wall(blue,250,130,10,350)
w5 = Wall(blue,250,200,150,10)
w6 = Wall(blue,650,20,10,470)
w7 = Wall(blue,300,200,100,10)
w8 = Wall(blue,500,20,10,350)
w9 = Wall(blue,400,370,150,10)

pygame.font.init()
font = pygame.font.Font(None,70)
lose = font.render("YOU LOSE", True, (255,0,0))
win = font.render("YOU WIN", True,(255, 255, 0))

window = pygame.display.set_mode((700,500))
bg = pygame.transform.scale(pygame.image.load("background.jpg"), (700,500))

pygame.display.set_caption("Labytinth")
fps = pygame.time.Clock()

#pygame.mixer.init()
#pygame.mixer.music.load("jungles.ogg")
#pygame.mixer.music.play()

game = True
finish = False

while game is True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game=False
    
    window.blit(bg,(0,0))

    if finish != True :
        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()
        w6.draw_wall()
        w8.draw_wall()
        w9.draw_wall()
        treasure.reset()
        p1.reset()
        p1.update()
        musuh.reset()
        musuh.update()

    if pygame.sprite.collide_rect(p1,musuh) or pygame.sprite.collide_rect(p1,w1) or pygame.sprite.collide_rect(p1,w2)or pygame.sprite.collide_rect(p1,w3)or pygame.sprite.collide_rect(p1,w4)or pygame.sprite.collide_rect(p1,w5)or pygame.sprite.collide_rect(p1,w6)or pygame.sprite.collide_rect(p1,w7)or pygame.sprite.collide_rect(p1,w8)or pygame.sprite.collide_rect(p1,w9):
        finish = True
        window.blit(lose,(200,200))
        #pygame.mixer.Sound("kick.ogg").play()

    if pygame.sprite.collide_rect(p1,treasure):
        finish = True
        window.blit(win,(200,200))
        #pygame.mixer.Sound("money.ogg").play()

    pygame.display.update()
    fps.tick(60)    