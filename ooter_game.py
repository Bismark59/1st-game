#Создай собственный Шутер!
import pygame
from pygame import mixer
from random import randint
pygame.init()
mixer.init()

window = pygame.display.set_mode((700, 500))
pygame.display.set_caption('Шутер')
background = pygame.transform.scale(pygame.image.load('galaxy.jpg'), (700, 500))

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, speed, width, height):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d] and self.rect.right < 700:
            self.rect.x += self.speed
        if keys[pygame.K_a] and self.rect.left > 0:
            self.rect.x -= self.speed

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > 500:
            global lost
            lost += 1
            self.rect.y = -self.rect.height
            self.rect.x = randint(0, 700 - self.rect.width)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.kill()

player = Player('rocket.png', 300, 400, 5, 70, 70)
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()
for i in range(5):
    enemy = Enemy('ufo.png', randint(0, 640), randint(-200, 60), randint(1, 2), 70, 70)
    enemies.add(enemy)
mixer.music.load('space.ogg')
mixer.music.set_volume(0.1)
mixer.music.play(-1)
fire = mixer.Sound('fire.ogg')
font1 = pygame.font.Font(None, 36)
score = 0
lost = 0
clock = pygame.time.Clock()
FPS = 60
game = True


def game_over(text):
    window.fill((10, 10, 30))
    text_img = font1.render(text, True, (255, 255, 255))
    window.blit(text_img, (280, 220))
    pygame.display.update()

while game:
    clock.tick(FPS)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                bullet = Bullet('bullet.png', player.rect.centerx - 7, player.rect.top, 10, 15, 30)
                bullets.add(bullet)
                fire.play()
    keys = pygame.key.get_pressed()
        
    window.blit(background, (0, 0))
    player.update()
    player.draw()
    enemies.update()
    enemies.draw(window)
    bullets.update()
    bullets.draw(window)
    
    hits = pygame.sprite.groupcollide(bullets, enemies, True, True)
    for enemy in hits:
        score += 1
        new_enemy = Enemy('ufo.png', randint(0, 640), randint(-200, 60), randint(1, 4), 50, 50)
        enemies.add(new_enemy)
    if pygame.sprite.spritecollide(player, enemies, False):
        game_over('Вы проиграли')
        
    elif lost >= 3:
        game_over('Вы проиграли')
        
    elif score >= 10:
        game_over('Вы победили')
        
    score_text = font1.render('Счёт: ' + str(score), True, (255, 255, 255))
    lost_text = font1.render('Пропущено: ' + str(lost), True, (255, 255, 255))
    window.blit(score_text, (10, 10))
    window.blit(lost_text, (10, 40))

    pygame.display.update()

pygame.quit()
