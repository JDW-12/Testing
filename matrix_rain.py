#!/usr/bin/env python3
"""Matrix digital rain animation in the terminal."""

import curses
import random
import time


CHARS = "ｦｧｨｩｪｫｬｭｮｯｰｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789"


class Drop:
    def __init__(self, col, height):
        self.col = col
        self.height = height
        self.head = random.randint(0, height)
        self.length = random.randint(5, 20)
        self.speed = random.uniform(0.05, 0.2)
        self.last_move = time.time()

    def tick(self):
        now = time.time()
        if now - self.last_move >= self.speed:
            self.head += 1
            self.last_move = now
            return True
        return False

    def is_done(self):
        return self.head - self.length > self.height

    def reset(self, height):
        self.height = height
        self.head = 0
        self.length = random.randint(5, 20)
        self.speed = random.uniform(0.05, 0.2)


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    curses.start_color()
    curses.use_default_colors()

    # Colors: bright green head, green body, dim green tail
    curses.init_pair(1, curses.COLOR_GREEN, -1)
    curses.init_pair(2, curses.COLOR_WHITE, -1)

    height, width = stdscr.getmaxyx()
    drops = [Drop(col, height) for col in range(0, width, 2)]
    chars = [[random.choice(CHARS) for _ in range(height)] for _ in range(width)]

    while True:
        key = stdscr.getch()
        if key == ord('q') or key == 27:
            break

        h, w = stdscr.getmaxyx()

        # Adjust drops if terminal resized
        if h != height or w != width:
            height, width = h, w
            drops = [Drop(col, height) for col in range(0, width, 2)]
            chars = [[random.choice(CHARS) for _ in range(height)] for _ in range(width)]

        for drop in drops:
            if drop.tick():
                # Occasionally scramble chars in this column
                if random.random() < 0.3:
                    r = random.randint(0, height - 1)
                    chars[drop.col][r] = random.choice(CHARS)

                # Draw the drop
                for row in range(height):
                    if drop.col >= width:
                        continue
                    dist = drop.head - row
                    if dist == 0:
                        # Bright white head
                        try:
                            stdscr.addstr(row, drop.col, chars[drop.col][row],
                                          curses.color_pair(2) | curses.A_BOLD)
                        except curses.error:
                            pass
                    elif 0 < dist <= drop.length:
                        # Green body — fade with distance
                        attr = curses.color_pair(1)
                        if dist > drop.length * 0.6:
                            attr |= curses.A_DIM
                        elif dist <= 2:
                            attr |= curses.A_BOLD
                        try:
                            stdscr.addstr(row, drop.col, chars[drop.col][row], attr)
                        except curses.error:
                            pass
                    elif dist > drop.length:
                        # Erase trail
                        try:
                            stdscr.addstr(row, drop.col, ' ')
                        except curses.error:
                            pass

            if drop.is_done():
                drop.reset(height)

        # Draw instructions
        msg = " [q] quit "
        try:
            stdscr.addstr(0, width - len(msg) - 1, msg,
                          curses.color_pair(1) | curses.A_DIM)
        except curses.error:
            pass

        stdscr.refresh()
        time.sleep(0.016)  # ~60 fps ceiling


if __name__ == "__main__":
    curses.wrapper(main)
