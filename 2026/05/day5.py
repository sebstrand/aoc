from aocl import *
import math
from PIL import Image, ImageShow
import os, sys


def solve(input_file, p1=True):
    buttons = list(b[1:-1] for b in splits(read_lines(input_file)[0]))
    return sum(try_buttons(buttons, 3 if p1 else math.inf))


def try_buttons(buttons, max_presses, visualize=False):
    img = Image.new('RGBA', (100, 100), (0, 0, 0, 255)) if visualize else None
    out_dir = os.path.join(os.path.dirname(sys.argv[0]), 'out/')
    os.makedirs(out_dir, exist_ok=True)
    counter = 0

    seen = {0}
    starting_points = [(0, 0)]
    last_frame = 0
    if img:
        img.save(os.path.join(out_dir, f'{counter}.png'))

    while True:
        try:
            display, presses = starting_points.pop(0)
        except IndexError: break

        for button in buttons:
            counter += 1
            new_display = press_btn(button, display)
            if new_display not in seen:
                seen.add(new_display)
                if img:
                    img.putpixel((new_display % 100, new_display // 100), (0, 255, 0, 255))
                    img.save(os.path.join(out_dir, f'{counter}.png'))
                    last_frame = counter
                if presses + 1 < max_presses:
                    starting_points.append((new_display, presses + 1))
            elif img:
                os.symlink(f'{last_frame}.png', os.path.join(out_dir, f'{counter}.png'))
    return seen


def press_btn(btn: str, display: int):
    if btn[0] == '*':  # *n
        new_display = display * int(btn[1:])
    elif btn[0] == '/':  # /n
        new_display = display // int(btn[1:])
    elif btn[0] == 'b':  # bksp
        new_display = display // 10
    elif btn[0] == 'o':  # oct
        new_display = int(oct(display)[2:])
    elif len(btn) == 1:  # n
        new_display = display * 10 + int(btn)
    else:  # a->b
        new_display = int(str(display).replace(btn[0], btn[3]))
    return new_display if new_display < 10000 else display


def main():
    _input_file = 'input'
    expected = {
        'input': (23141, 40354128),
        'example': (4268, 35332647),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
