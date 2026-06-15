import os
import random
import pygame


WIDTH = 500
HEIGHT = 700
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 215, 0)
GREEN = (34, 177, 76)
SKY_TOP = (30, 144, 255)
SKY_BOTTOM = (5, 20, 60)
ROAD_DARK = (40, 40, 40)

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Beautiful Racing Adventure")
clock = pygame.time.Clock()

asset_path = os.path.join(os.path.dirname(__file__), "ferrari.png")

try:
    if os.path.exists(asset_path):
        car_image_original = pygame.image.load(asset_path)
        car_image_player = pygame.transform.rotate(car_image_original, 90)
        car_image_player = pygame.transform.scale(car_image_player, (50, 90))
        car_image_enemy = pygame.transform.rotate(car_image_player, 180)
        HAS_IMAGE = True
    else:
        raise FileNotFoundError
except (pygame.error, FileNotFoundError):
    print("Image not found. Falling back to simple shapes.")
    HAS_IMAGE = False


def draw_racing_car(surface, x, y, width, height, color):
    body_y = y + 18
    body_height = height - 28
    roof_y = y + 10
    roof_height = 24

    pygame.draw.rect(surface, color, (x + 8, body_y, width - 16, body_height))
    pygame.draw.rect(surface, (220, 220, 220), (x + 12, roof_y, width - 24, roof_height))
    pygame.draw.rect(surface, (200, 200, 200), (x + 15, y + 34, width - 30, 16))
    pygame.draw.polygon(surface, color, [(x + 8, body_y + 8), (x + 18, y + 8), (x + 36, y + 18)])
    pygame.draw.polygon(surface, color, [(x + width - 8, body_y + 8), (x + width - 18, y + 8), (x + width - 36, y + 18)])
    pygame.draw.rect(surface, (30, 30, 30), (x + 18, y + 26, width - 36, 10))
    pygame.draw.rect(surface, (60, 60, 60), (x + 16, y + 24, width - 32, 4))
    pygame.draw.polygon(surface, (40, 40, 40), [(x + width // 2 - 8, y + 10), (x + width // 2 + 8, y + 10), (x + width // 2, y + 2)])
    pygame.draw.circle(surface, BLACK, (x + 16, y + height - 16), 10)
    pygame.draw.circle(surface, BLACK, (x + width - 16, y + height - 16), 10)
    pygame.draw.circle(surface, (120, 120, 120), (x + 16, y + height - 16), 4)
    pygame.draw.circle(surface, (120, 120, 120), (x + width - 16, y + height - 16), 4)
    pygame.draw.rect(surface, WHITE, (x + 18, y + 24, 8, 16))
    pygame.draw.rect(surface, WHITE, (x + width - 26, y + 24, 8, 16))
    pygame.draw.rect(surface, (255, 0, 0), (x + 20, y + 10, 8, 6))
    pygame.draw.rect(surface, (255, 0, 0), (x + width - 28, y + 10, 8, 6))


class Car:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.speed = 5

    def draw(self, surface):
        if HAS_IMAGE:
            surface.blit(car_image_player, (self.x, self.y))
        else:
            draw_racing_car(surface, self.x, self.y, self.width, self.height, self.color)

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.x > 50:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width - 50:
            self.x += self.speed


class EnemyCar:
    def __init__(self):
        self.width = 50
        self.height = 90
        self.reset()
        self.speed = random.randint(5, 8)

    def draw(self, surface):
        if HAS_IMAGE:
            surface.blit(car_image_enemy, (self.x, self.y))
        else:
            draw_racing_car(surface, self.x, self.y, self.width, self.height, RED)

    def move(self):
        self.y += self.speed

    def reset(self):
        self.x = random.randint(60, WIDTH - 110)
        self.y = -random.randint(180, 350)
        self.speed = random.randint(5, 8)


class Coin:
    def __init__(self):
        self.radius = 14
        self.reset()
        self.speed = 4

    def draw(self, surface):
        pygame.draw.circle(surface, YELLOW, (self.x, self.y), self.radius)
        pygame.draw.circle(surface, WHITE, (self.x, self.y), self.radius - 6)

    def move(self):
        self.y += self.speed

    def reset(self):
        self.x = random.randint(70, WIDTH - 80)
        self.y = -random.randint(160, 320)
        self.speed = 4


class Game:
    def __init__(self):
        self.player = Car(225, 580, 50, 90, BLUE)
        self.enemy = EnemyCar()
        self.coin = Coin()
        self.score = 0
        self.level = 1
        self.font = pygame.font.SysFont(None, 36)
        self.running = True
        self.game_over = False

    def draw_background(self):
        for y in range(HEIGHT):
            r = SKY_TOP[0] + (SKY_BOTTOM[0] - SKY_TOP[0]) * y // HEIGHT
            g = SKY_TOP[1] + (SKY_BOTTOM[1] - SKY_TOP[1]) * y // HEIGHT
            b = SKY_TOP[2] + (SKY_BOTTOM[2] - SKY_TOP[2]) * y // HEIGHT
            pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

        pygame.draw.circle(screen, YELLOW, (380, 120), 45)
        pygame.draw.ellipse(screen, (240, 240, 255), (70, 120, 120, 60))
        pygame.draw.ellipse(screen, (240, 240, 255), (330, 90, 140, 70))

        for i in range(0, HEIGHT, 90):
            pygame.draw.rect(screen, GREEN, (0, HEIGHT - 120 + i, WIDTH, 60))

    def draw_road(self):
        if self.level == 1:
            road_color = ROAD_DARK
            line_color = WHITE
        else:
            road_color = (25, 35, 70)
            line_color = YELLOW

        pygame.draw.rect(screen, road_color, (40, 0, WIDTH - 80, HEIGHT))
        pygame.draw.rect(screen, (20, 20, 20), (45, 0, 10, HEIGHT))
        pygame.draw.rect(screen, (20, 20, 20), (445, 0, 10, HEIGHT))

        for i in range(0, HEIGHT, 50):
            pygame.draw.rect(screen, line_color, (245, i, 10, 25))

    def check_collision(self):
        player_rect = pygame.Rect(self.player.x, self.player.y, self.player.width, self.player.height)
        enemy_rect = pygame.Rect(self.enemy.x, self.enemy.y, self.enemy.width, self.enemy.height)
        coin_rect = pygame.Rect(self.coin.x - self.coin.radius, self.coin.y - self.coin.radius,
                                self.coin.radius * 2, self.coin.radius * 2)
        return player_rect.colliderect(enemy_rect), player_rect.colliderect(coin_rect)

    def display_info(self):
        text = self.font.render(f"Score: {self.score}   Level: {self.level}", True, WHITE)
        screen.blit(text, (10, 10))

        if self.level == 2:
            msg = self.font.render("Level 2 - Faster traffic!", True, YELLOW)
            screen.blit(msg, (120, 40))

    def show_game_over(self):
        font = pygame.font.SysFont(None, 60)
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (120, HEIGHT // 2))
        pygame.display.update()

    def reset(self):
        self.player = Car(225, 580, 50, 90, BLUE)
        self.enemy = EnemyCar()
        self.coin = Coin()
        self.score = 0
        self.level = 1
        self.game_over = False

    def run(self):
        while self.running:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and self.game_over:
                    self.reset()

            if not self.game_over:
                self.player.move()
                self.enemy.move()
                self.coin.move()

                if self.enemy.y > HEIGHT:
                    self.enemy.reset()
                    self.score += 1

                if self.coin.y > HEIGHT:
                    self.coin.reset()

                collision, coin_hit = self.check_collision()
                if collision:
                    self.game_over = True
                elif coin_hit:
                    self.score += 2
                    self.coin.reset()

                if self.score >= 5 and self.level == 1:
                    self.level = 2
                    self.enemy.speed = random.randint(7, 10)
                    self.coin.speed = 5

            self.draw_background()
            self.draw_road()
            self.player.draw(screen)
            self.enemy.draw(screen)
            self.coin.draw(screen)
            self.display_info()

            if self.game_over:
                self.show_game_over()

            pygame.display.update()

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()