#!/bin/env python3

import sys

from os import environ

import pygame
import pygame._sdl2 as sdl2

from glm import vec2

if environ.get('XDG_SESSION_TYPE', '') == 'wayland':
    environ['SDL_VIDEODRIVER'] = 'wayland'

TITLE = 'pygame minimal template'
FPS = 60
DT_MAX = 3 / FPS

pygame.init()

clock = pygame.time.Clock()
window = pygame.Window(title=TITLE, fullscreen_desktop=True)
screen = pygame.Rect(0, 0, *window.size)
renderer = sdl2.Renderer(window)
font = pygame.font.SysFont(None, 16)

try:
    fname = sys.argv[1]
    size = int(sys.argv[2])
    space = int(sys.argv[3])
except IndexError:
    raise SystemExit('Usage: fname cell-size cell-spacing')

image = pygame.image.load(fname)
texture = sdl2.Texture.from_surface(renderer, image)
rect = texture.get_rect()

# Kenney sheets sometimes come with a sprite size of 16 on a grid of 17, but
# leave that last spacing pixel away.
d, m = divmod(rect.width, size + space)
if m:
    d += 1
    rect.width = (size + space) * d
cells_x = d

d, m = divmod(rect.height, size + space)
if m:
    d += 1
    rect.height = (size + space) * d
cells_y = d

# - width / height >= 1  --> landscape
# - width / height < 1 --> portrait

def get_scale(r1, r2):
    return min(r1.width / r2.width, r1.height / r2.height)


scale = get_scale(screen, rect)

rect.width *= scale
rect.height *= scale

step_x = rect.width / cells_x
step_y = rect.height / cells_y


numbers = []
for i in range(cells_x * cells_y):
    # img = font.render(str(i), True, 'yellow', 'black')
    img = font.render(str(i), True, 'black', 'yellow')
    t = sdl2.Texture.from_surface(renderer, img)
    numbers.append(t)


def screen_to_cell(pos):
    x = int(pos[0] // step_x)
    y = int(pos[1] // step_y)
    cell = y * cells_x + x

    return int(cell)


def cell_to_rect(cell):
    y, x = divmod(cell, cells_x)
    x *= step_x
    y *= step_y
    return pygame.Rect(x, y, step_x, step_y)


def highlight_cell(r, color='yellow'):
    bkp_color = renderer.draw_color
    renderer.draw_color = color
    renderer.draw_rect(r)
    renderer.draw_color = bkp_color


selection = set()

running = True
while running:
    dt = min(clock.tick(FPS) / 1000.0, DT_MAX)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.KEYDOWN:
            if e.key in {pygame.K_ESCAPE, pygame.K_RETURN}:
                running = False
                output = sorted(selection)
                for i in range(0, len(output), 16):
                    print(', '.join(f"'{cell}'" for cell in output[i:i + 16]))

    renderer.draw_color = 'darkslategrey'
    renderer.clear()
    texture.draw(dstrect=rect)

    mb = pygame.mouse.get_pressed()
    mp = pygame.mouse.get_pos()
    if mb[0]:
        cell = screen_to_cell(mp)
        selection.add(cell)
    elif mb[2]:
        cell = screen_to_cell(mp)
        selection.discard(cell)

    cell = screen_to_cell(mp)
    r = cell_to_rect(cell)
    highlight_cell(r, 'red')

    for cell in selection:
        r = cell_to_rect(cell)

        highlight_cell(r)
        num_r = numbers[cell].get_rect(midbottom=r.midbottom)
        numbers[cell].draw(dstrect=num_r)

    renderer.present()

    window.title = f'{TITLE} - time={pygame.time.get_ticks() / 1000:.2f}  fps={clock.get_fps():.2f}'
