import pygame

pygame.init()

screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill("green")
        self.rect = self.image.get_rect()
        self.rect.topleft = (100, 100)
        self.bg_color = "black"

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
        if keys[pygame.K_UP]:
            self.rect.y -= 5
        if keys[pygame.K_DOWN]:
            self.rect.y += 5

        if self.rect.left <= 0:
            self.bg_color = (204, 119, 34)
        elif self.rect.top <= 0:
            self.bg_color = (255, 0, 0)
        elif self.rect.right >= 400:
            self.bg_color = (0, 100, 0)
        elif self.rect.bottom >= 300:
            self.bg_color = (64, 224, 208)
        else:
            self.bg_color = (0, 0, 0)

player = Player()
all_sprites = pygame.sprite.Group(player)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update()

    screen.fill(player.bg_color)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()