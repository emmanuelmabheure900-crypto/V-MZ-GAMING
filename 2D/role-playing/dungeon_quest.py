# Game: Dungeon Quest (2D Role-Playing Starter)
# Category: 2D / Role-Playing
# Author: Anvil Duo (Emmanuel Mabheure & Hazel Njanje)
# Controls: WASD / Arrows to move, SPACE to attack/interact, H to heal, R to restart

import pygame
import random
import sys

pygame.init()
TILE = 48
COLS, ROWS = 15, 11
WIDTH, HEIGHT = COLS * TILE, ROWS * TILE + 90
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dungeon Quest 2D RPG — Open Pygames")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 18, bold=True)
big_font = pygame.font.SysFont("Arial", 32, bold=True)

LEVEL_MAP = [
    "###############",
    "#P....#.......#",
    "#.##..#..E..C.#",
    "#.#.........###",
    "#.#..###......#",
    "#....#C#..E...#",
    "###..###......#",
    "#......#..###.#",
    "#..E...#..#C..#",
    "#.............#",
    "###############",
]

class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.walls = []
        self.enemies = []
        self.chests = []
        self.player = pygame.Rect(TILE, TILE, TILE - 10, TILE - 10)
        self.hp = 100
        self.max_hp = 100
        self.atk = 18
        self.xp = 0
        self.level = 1
        self.potions = 2
        self.log = "Explore the dungeon. Find chests (gold) & defeat enemies (red)."
        self.game_over = False
        self.victory = False

        for r, row in enumerate(LEVEL_MAP):
            for c, ch in enumerate(row):
                rect = pygame.Rect(c * TILE + 5, r * TILE + 5, TILE - 10, TILE - 10)
                if ch == "#":
                    self.walls.append(pygame.Rect(c * TILE, r * TILE, TILE, TILE))
                elif ch == "P":
                    self.player = rect
                elif ch == "E":
                    self.enemies.append({"rect": rect, "hp": 45, "max_hp": 45})
                elif ch == "C":
                    self.chests.append(rect)

    def move_player(self, dx, dy):
        if self.game_over or self.victory:
            return
        next_rect = self.player.move(dx, dy)
        if any(next_rect.colliderect(w) for w in self.walls):
            return

        # Check chest pickup
        for chest in self.chests[:]:
            if next_rect.colliderect(chest):
                self.chests.remove(chest)
                self.potions += 1
                self.atk += 4
                self.log = "Opened chest! +1 Potion & +4 Attack!"

        # Check enemy combat
        for enemy in self.enemies[:]:
            if next_rect.colliderect(enemy["rect"]):
                dmg = random.randint(self.atk - 3, self.atk + 5)
                enemy["hp"] -= dmg
                if enemy["hp"] <= 0:
                    self.enemies.remove(enemy)
                    self.xp += 35
                    self.log = f"Defeated enemy for {dmg} dmg! (+35 XP)"
                    if self.xp >= self.level * 50:
                        self.level += 1
                        self.max_hp += 20
                        self.hp = self.max_hp
                        self.atk += 5
                        self.log = f"LEVEL UP! Now Level {self.level}!"
                else:
                    retaliate = random.randint(8, 15)
                    self.hp -= retaliate
                    self.log = f"Hit enemy ({dmg} dmg)! Enemy struck back (-{retaliate} HP)."
                    if self.hp <= 0:
                        self.hp = 0
                        self.game_over = True
                if not self.enemies:
                    self.victory = True
                return

        self.player = next_rect

    def use_potion(self):
        if self.potions > 0 and self.hp < self.max_hp and not self.game_over:
            self.potions -= 1
            self.hp = min(self.max_hp, self.hp + 40)
            self.log = "Drank potion! Restored +40 HP."

game = Game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_w, pygame.K_UP):
                game.move_player(0, -TILE)
            elif event.key in (pygame.K_s, pygame.K_DOWN):
                game.move_player(0, TILE)
            elif event.key in (pygame.K_a, pygame.K_LEFT):
                game.move_player(-TILE, 0)
            elif event.key in (pygame.K_d, pygame.K_RIGHT):
                game.move_player(TILE, 0)
            elif event.key == pygame.K_h:
                game.use_potion()
            elif event.key == pygame.K_r:
                game.reset()

    screen.fill((15, 23, 42))

    for w in game.walls:
        pygame.draw.rect(screen, (51, 65, 85), w)
    for c in game.chests:
        pygame.draw.rect(screen, (245, 158, 11), c, border_radius=8)
    for e in game.enemies:
        pygame.draw.rect(screen, (239, 68, 68), e["rect"], border_radius=8)

    pygame.draw.rect(screen, (56, 189, 248), game.player, border_radius=10)

    # Bottom RPG HUD
    hud_y = ROWS * TILE + 12
    pygame.draw.rect(screen, (30, 41, 59), (0, ROWS * TILE, WIDTH, 90))
    stats = f"LVL {game.level}  |  HP: {game.hp}/{game.max_hp}  |  ATK: {game.atk}  |  Potions (H): {game.potions}"
    screen.blit(font.render(stats, True, (248, 250, 252)), (18, hud_y))
    screen.blit(font.render(game.log, True, (148, 163, 184)), (18, hud_y + 34))

    if game.game_over or game.victory:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 23, 42, 200))
        screen.blit(overlay, (0, 0))
        msg = "DUNGEON CLEARED! Press R" if game.victory else "YOU FELL! Press R to Restart"
        txt = big_font.render(msg, True, (56, 189, 248) if game.victory else (248, 113, 113))
        screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, HEIGHT // 2 - 20))

    pygame.display.flip()
    clock.tick(60)
