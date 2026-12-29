
import curses
import random

REAL = [
    {
        "tail": "1",
        "color": 1,
        "size": "normal",
        "bits": [
            "01000011",
            "01000011"
        ]
    },
    {
        "tail": "2",
        "color": 2,
        "size": "normal",
        "bits": [
            "01111011",
            "01100110"
        ]
    },
    {
        "tail": "3",
        "color": 1,
        "size": "normal",
        "bits": [
            "01101001",
            "01110011"
        ]
    },
    {
        "tail": "4",
        "color": 2,
        "size": "normal",
        "bits": [
            "01101000",
            "01011111"
        ]
    },
    {
        "tail": "5",
        "color": 1,
        "size": "normal",
        "bits": [
            "01101011",
            "00110111"
        ]
    },
    {
        "tail": "6",
        "color": 2,
        "size": "normal",
        "bits": [
            "01110001",
            "00110010"
        ]
    },
    {
        "tail": "7",
        "color": 1,
        "size": "large",
        "bits": [
            "01111101"
        ]
    }
]

HINT = "Follow the numbered fish 1, 2, 3... in order. The giant one is last. q quits"

def make_art(f):
    left = f["dx"] < 0

    if f["size"] == "large":
        b = f["bits"][0]
        tail = f["tail"]
        return [
            "  ________ ",
            f" /{b}\\",
            "<" + tail.center(9) + ">",
            " \\________/",
        ]
    text = " ".join(f["bits"])
    if not text:
        return ["<><" if left else "><>"]

    tail = f["tail"]
    if left:
        return [f"<{text}>{tail}"]
    return [f"{tail}<{text}>"]

def make_decoys(n):
    decoys = []
    for _ in range(n):
        decoys.append({
            "tail": None,
            "color": random.choice([3, 4]), # 3 = green, 4 = yellow
            "size": "small",
            "bits": [],
            "dx": random.choice([-1, 1]),
        })
    return decoys

def main(s):
    curses.curs_set(0)
    curses.start_color()
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_BLUE, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    s.timeout(150)

    h, w = s.getmaxyx()
    fish = []
    for f in REAL + make_decoys(3):
        fish.append({
            **f,
            "dx": f.get("dx", -1),
            "x": random.randrange(max(1, w - 20)),
            "y": random.randrange(2, max(3, h - 6)),
        })

    while True:
        key = s.getch()
        if key == ord("q"):
            break
        h, w = s.getmaxyx()
        s.erase()
        s.addstr(0, 0, HINT[:w - 1])

        for f in fish: 
            lines = make_art(f)
            width = max(len(line) for line in lines)
            f["x"] = (f["x"] + f["dx"]) % max(1, w - width)
            for i, line in enumerate(lines):
                y = f["y"] + i
                if 1 <= y < h - 1 and f["x"] + len(line) < w: 
                    try:
                        s.addstr(y, f["x"], line, curses.color_pair(f["color"]))
                    except curses.error:
                        pass
        s.refresh()

curses.wrapper(main)