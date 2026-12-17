#!/bin/env python3

import argparse
import sys

from os import environ
from pprint import pprint

import pygame
import pygame._sdl2 as sdl2

if environ.get('XDG_SESSION_TYPE', '') == 'wayland':
    environ['SDL_VIDEODRIVER'] = 'wayland'

TITLE = 'pygame minimal template'
FPS = 60
DT_MAX = 3 / FPS


def cell_to_rect(cell, cells_x, cell_size):
    y, x = divmod(cell, cells_x)
    x *= cell_size
    y *= cell_size
    return pygame.Rect(x, y, cell_size, cell_size)


def generate_numbers(renderer, font, n):
    numbers = []
    for i in range(n):
        img = font.render(str(i), True, 'black', 'yellow')
        t = sdl2.Texture.from_surface(renderer, img)
        numbers.append(t)

    return numbers


def highlight_cell(renderer, r, color='yellow'):
    bkp_color = renderer.draw_color
    renderer.draw_color = color
    renderer.draw_rect(r)
    renderer.draw_color = bkp_color


def get_scale(r1, r2):
    return min(r1.width / r2.width, r1.height / r2.height)


def screen_to_cell(pos, cell_size, cells_x):
    x = int(pos[0] // cell_size)
    y = int(pos[1] // cell_size)
    cell = y * cells_x + x

    return int(cell)


def main():
    pygame.init()

    pygame.mouse.set_visible(False)

    clock = pygame.time.Clock()
    window = pygame.Window(title=TITLE, fullscreen_desktop=True)
    screen = pygame.Rect(0, 0, *window.size)
    renderer = sdl2.Renderer(window)
    font = pygame.font.SysFont(None, 16)

    cmdline = argparse.ArgumentParser(description='Find sequential sprite numbers on a sprite sheet')
    cmdline.add_argument('-c', '--cell-size', type=int, default=16, help='The size of an individual sprte cell')
    cmdline.add_argument('-s', '--spacing', type=int, default=0, help='Optional spacing between sprites on the grid')
    cmdline.add_argument('fname', type=str, help='Filename of the sprite sheet')
    opts = cmdline.parse_args(sys.argv[1:])

    image = pygame.image.load(opts.fname)
    texture = sdl2.Texture.from_surface(renderer, image)
    rect = texture.get_rect()

    # Kenney sheets sometimes come with a sprite size of 16 on a grid of 17, but
    # leave that last spacing pixel away.
    d, m = divmod(rect.width, opts.cell_size + opts.spacing)
    if m:
        d += 1
        rect.width = (opts.cell_size + opts.spacing) * d
    cells_x = d

    d, m = divmod(rect.height, opts.cell_size + opts.spacing)
    if m:
        d += 1
        rect.height = (opts.cell_size + opts.spacing) * d
    cells_y = d

    scale = get_scale(screen, rect)

    rect.width *= scale
    rect.height *= scale
    cell_size = rect.width / cells_x

    numbers = generate_numbers(renderer, font, cells_x * cells_y)

    selection = set()

    running = True
    while running:
        dt = min(clock.tick(FPS) / 1000.0, DT_MAX)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key in {pygame.K_ESCAPE, pygame.K_RETURN} or e.key == pygame.K_q and e.mod & pygame.KMOD_CTRL:
                    running = False
                    pprint(list(map(str, sorted(selection))), compact=True)
                elif e.key == pygame.K_DELETE:
                    selection.clear()

        renderer.draw_color = 'darkslategrey'
        renderer.clear()
        texture.draw(dstrect=rect)

        mb = pygame.mouse.get_pressed()
        mp = pygame.mouse.get_pos()
        if mb[0] and rect.collidepoint(mp):
            cell = screen_to_cell(mp, cell_size, cells_x)
            selection.add(cell)
        elif mb[2] and rect.collidepoint(mp):
            cell = screen_to_cell(mp, cell_size, cells_x)
            selection.discard(cell)

        cell = screen_to_cell(mp, cell_size, cells_x)
        r = cell_to_rect(cell, cells_x, cell_size)

        if rect.collidepoint(mp):
            highlight_cell(renderer, r, 'red')
            num_r = numbers[cell].get_rect(midbottom=r.midbottom)
            numbers[cell].draw(dstrect=num_r)

        for cell in selection:
            r = cell_to_rect(cell, cells_x, cell_size)

            highlight_cell(renderer, r)
            num_r = numbers[cell].get_rect(midbottom=r.midbottom)
            numbers[cell].draw(dstrect=num_r)

        renderer.present()

        window.title = f'{TITLE} - time={pygame.time.get_ticks() / 1000:.2f}  fps={clock.get_fps():.2f}'


if __name__ == "__main__":
    main()
