#Создай собственный Шутер!
from random import *
from pygame import *
font.init
mixer.init()
window = display.set_mode((700,500))
display.set_caption('Шутер')
background = image.load('galaxy.jpg')
class GameSprite(sprite.Sprite):
    def __init__(self,self_image,x,y,speed,wight,height):
        super().__init__()
        self.image = transform.scale(image.load(self_image),(wight,height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
        self.wight = wight
        self.height = height

    def draw(self):
        window.blit(self.image,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def running(self):
        key_pressed = key.get_pressed()
        #if key_pressed[K_w] and self.rect.y > 0:
            #self.rect.y -= self.speed
        #if key_pressed[K_s] and self.rect.y < 500:
        if key_pressed[K_d] and self.rect.x < 650:
            self.rect.x += self.speed
        if key_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom > 500:
            self.rect.y = -self.rect.height
            self.rect.x = random.randint(0,700 - self.rect.wigth)

class Bullet():
    def __init__(self,image,x,y):
        pass
    def update(self):
        self.y -= self.dpeed
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()
def game_over(screen,text):
    screen.fill((10,10,30))
    text = font.renser(text,True,(255,255,255))
    
player = Player('rocket.png',300,400,70,70,5)
enemies = sprite.Group()
for i in range(5):
    enemy = Enemy('ufo.png',randint(0,640),randint(-200, 60),50,50,randint(1,4))
    enemies.add(enemy)
font = font.Font()
score = 0
lost = 0
clock.time
FPS = 60
game = True
while game:
    for event in event.get():
        if event.type == QUIT:
            game = False
    window.blit(background,(0,0))
    player.update()
    player.draw()
    enemies.update()
    enemies.draw()
    if sorite.spritecollid(player,enemies):
        game_over(screen,'Вы проиграли')
        game = False
    elif lost_ >= 3:
        game_over(screen,'Вы проиграли')
        game = False
    elif score_ >= 10:
        game_over(screen,'Вы победили')
        game = False 
    if k_pressed[K_Spase]:
        bullet = Bullet("bullet.png",player.rect.bottom)
        bullets. add(bullet)
        fire.play
    for enemy in hits:
        score += 1
        enemy.update()
    score_ = font.render('C,bnj')
    loxt_ = font.render('Ghjgeotyyj')
    clock.tick(60)
