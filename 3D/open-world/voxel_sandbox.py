# Game: Voxel Sandbox (3D Open-World Starter)
# Category: 3D / Open-World
# Author: Anvil Duo (Emmanuel Mabheure & Hazel Njanje)
# Controls: WASD to move, Space to jump, Left-Click break block, Right-Click place block, 1-4 change material

from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()

window.title = "Voxel Sandbox 3D — Open Pygames"
window.borderless = False
window.exit_button.visible = False

MATERIALS = {
    1: color.rgb(56, 189, 248),   # Sky Crystal
    2: color.rgb(16, 185, 129),   # Emerald Grass
    3: color.rgb(245, 158, 11),   # Amber Stone
    4: color.rgb(139, 92, 246),   # Violet Obsidian
}
current_mat = 1

class Voxel(Button):
    def __init__(self, position=(0, 0, 0), block_color=MATERIALS[2]):
        super().__init__(
            parent=scene,
            position=position,
            model="cube",
            origin_y=0.5,
            texture="white_cube",
            color=block_color,
            highlight_color=color.white,
        )

    def input(self, key):
        if self.hovered:
            if key == "right mouse down":
                Voxel(position=self.position + mouse.normal, block_color=MATERIALS[current_mat])
            elif key == "left mouse down":
                destroy(self)

# Generate a 16x16 3D open terrain with gentle hills
for z in range(16):
    for x in range(16):
        height = 1 if (x in (6, 7, 8) and z in (6, 7, 8)) else 0
        for y in range(height + 1):
            c = MATERIALS[2] if y == height else MATERIALS[3]
            Voxel(position=(x - 8, y, z - 8), block_color=c)

Sky(color=color.rgb(224, 242, 254))
player = FirstPersonController(position=(0, 3, 0))

hud = Text(
    text="1: Sky | 2: Grass | 3: Amber | 4: Violet  •  Left-Click: Break | Right-Click: Place",
    position=(-0.85, 0.45),
    scale=1.1,
    color=color.black,
)

def update():
    global current_mat
    if held_keys["1"]:
        current_mat = 1
    elif held_keys["2"]:
        current_mat = 2
    elif held_keys["3"]:
        current_mat = 3
    elif held_keys["4"]:
        current_mat = 4

    # Respawn if player falls off world edge
    if player.y < -15:
        player.position = (0, 4, 0)

app.run()
