import os
import struct
import zlib

W = 1024
H = 1024

INK = (20, 33, 61)
PAPER = (247, 243, 234)
WHITE = (255, 255, 255)
RED = (193, 39, 45)
TEAL = (15, 118, 110)
GOLD = (217, 119, 6)
BLUE = (37, 99, 235)
SKY = (191, 219, 254)
SKY2 = (224, 242, 254)
GREEN = (22, 163, 74)
SAND = (245, 197, 66)
GREY = (100, 116, 139)
LIGHT = (226, 232, 240)
DARK = (15, 23, 42)
PINK = (244, 114, 182)
PURPLE = (124, 58, 237)
BROWN = (146, 64, 14)

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "01010", "00100", "00100", "00100", "01010", "10001"],
    "Y": ["10001", "01010", "00100", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    ";": ["00000", "01100", "01100", "00000", "01100", "00100", "01000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "+": ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "=": ["00000", "00000", "11111", "00000", "11111", "00000", "00000"],
}


class Canvas:
    def __init__(self):
        self.px = bytearray(W * H * 3)
        self.clip = None

    def set(self, x, y, color):
        if self.clip is not None:
            x0, y0, x1, y1 = self.clip
            if not (x0 <= x < x1 and y0 <= y < y1):
                return
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def frame(self, x, y, w, h, color, t=2):
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, t=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        x, y = x0, y0
        while True:
            for oy in range(t):
                for ox in range(t):
                    self.set(x + ox, y + oy, color)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, color, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy)
                if fill and d <= r * r:
                    self.set(xx, yy, color)
                if not fill and r * r - 2 * r <= d <= r * r:
                    self.set(xx, yy, color)

    def poly(self, pts, color):
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys) + 1):
            nodes = []
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % len(pts)]
                if y0 == y1:
                    continue
                if min(y0, y1) <= yy < max(y0, y1):
                    nodes.append(x0 + (yy - y0) * (x1 - x0) / (y1 - y0))
            nodes.sort()
            for i in range(0, len(nodes) - 1, 2):
                for xx in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                    self.set(xx, yy, color)

    def text(self, x, y, s, scale=1, color=INK, bold=False, tracking=0):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT["?"])
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        for oy in range(scale):
                            for ox in range(scale):
                                self.set(cx + gx * scale + ox, y + gy * scale + oy, color)
                                if bold:
                                    self.set(cx + gx * scale + ox + 1, y + gy * scale + oy, color)
            cx += 6 * scale + tracking
        return cx

    def text_w(self, s, scale=1, tracking=0):
        return len(s) * (6 * scale + tracking)

    def text_c(self, cx, y, s, scale=1, color=INK, bold=False, tracking=0):
        self.text(cx - self.text_w(s, scale, tracking) // 2, y, s, scale, color, bold, tracking)


def wrap(s, n):
    words = s.upper().split()
    lines = []
    cur = ""
    for w in words:
        if len(cur) + (1 if cur else 0) + len(w) <= n:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrap(c, x, y, s, n, scale=1, color=INK, bold=False, leading=None, max_lines=None):
    lines = wrap(s, n)
    if max_lines:
        lines = lines[:max_lines]
    step = leading or (7 * scale + 2)
    for i, line in enumerate(lines):
        c.text(x, y + i * step, line, scale, color, bold)
    return y + len(lines) * step


def sky(c, x, y, w, h, top=SKY, bottom=SKY2):
    for yy in range(h):
        t = yy / max(1, h - 1)
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        c.rect(x, y + yy, w, 1, col)


def building(c, x, y, w, h, color, roof=INK):
    c.rect(x, y, w, h, color)
    c.poly([(x - 2, y), (x + w // 2, y - 8), (x + w + 2, y)], roof)
    for wy in range(y + 6, y + h - 4, 9):
        for wx in range(x + 4, x + w - 4, 8):
            c.rect(wx, wy, 3, 4, SAND)


def person(c, x, y, color, s=1):
    c.circle(x, y, 3 * s, (251, 191, 36))
    c.rect(x - 2 * s, y + 3 * s, 4 * s, 7 * s, color)
    c.line(x - 2 * s, y + 10 * s, x - 3 * s, y + 15 * s, color, s)
    c.line(x + 2 * s, y + 10 * s, x + 3 * s, y + 15 * s, color, s)


def tree(c, x, y, s=1):
    c.rect(x - 1, y, 3, 10 * s, BROWN)
    c.circle(x, y - 4 * s, 6 * s, GREEN)
    c.circle(x - 5 * s, y - 1 * s, 4 * s, GREEN)
    c.circle(x + 5 * s, y - 1 * s, 4 * s, GREEN)


def mountain(c, x, y, w, h, color=(148, 163, 184)):
    c.poly([(x, y), (x + w // 2, y - h), (x + w, y)], color)
    c.poly([(x + w // 2 - 5, y - h + 7), (x + w // 2, y - h), (x + w // 2 + 5, y - h + 7)], WHITE)


def burst(c, x, y, r, color=GOLD):
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]:
        c.line(x, y, x + dx * r, y + dy * r, color, 2)
    c.circle(x, y, max(3, r // 3), RED)
    c.circle(x, y, max(2, r // 5), SAND)


def boat(c, x, y, w, color=WHITE):
    c.poly([(x, y), (x + w, y), (x + w - 8, y + 10), (x + 8, y + 10)], color)
    c.rect(x + w // 3, y - 10, w // 3, 10, RED)
    c.line(x + w // 2, y - 10, x + w // 2, y - 22, INK, 2)


def plane(c, x, y, color=INK):
    c.poly([(x, y), (x + 26, y + 4), (x + 8, y + 8), (x + 4, y + 14), (x, y + 8)], color)
    c.poly([(x + 10, y + 4), (x + 18, y - 6), (x + 22, y + 4)], color)


def scene(c, kind, x, y, w, h, num):
    c.clip = (x, y, x + w, y + h)
    sky(c, x, y, w, h)
    gy = y + h - 16
    c.rect(x, gy, w, 16, (187, 247, 208))
    c.circle(x + w - 24, y + 16, 9, SAND)
    if kind == "kunar":
        mountain(c, x + 8, gy, 70, 42)
        mountain(c, x + 58, gy, 84, 54)
        building(c, x + 96, gy - 34, 58, 34, WHITE, RED)
        c.rect(x + 162, gy - 22, 34, 22, (254, 215, 170))
        burst(c, x + 176, gy - 34, 20)
        for i, px in enumerate([112, 126, 140, 154]):
            person(c, x + px, gy - 14, BLUE if i % 2 else RED, 1)
        c.text(x + 8, y + 8, "10 DEAD", 1, RED, True)
    elif kind == "myanmar":
        c.rect(x + 24, gy - 30, 92, 30, WHITE)
        c.poly([(x + 18, gy - 30), (x + 70, gy - 50), (x + 122, gy - 30)], PINK)
        for px in [38, 56, 74, 92]:
            person(c, x + px, gy - 12, PURPLE, 1)
        plane(c, x + w - 76, y + 18, DARK)
        burst(c, x + 104, gy - 42, 16)
        c.text(x + 8, y + 8, "21 DEAD", 1, RED, True)
    elif kind == "drones":
        c.rect(x, y, w, h, (15, 23, 42))
        for bx in range(x + 10, x + w - 20, 28):
            bh = 24 + (bx * 7) % 34
            c.rect(bx, gy - bh, 18, bh, (30, 41, 59))
            for wy in range(gy - bh + 5, gy - 4, 8):
                c.rect(bx + 4, wy, 3, 3, SAND)
        for i in range(9):
            dx = x + 18 + i * 24
            dy = y + 16 + (i % 3) * 10
            c.circle(dx, dy, 3, SAND)
            c.line(dx - 7, dy, dx + 7, dy, SAND, 1)
        c.circle(x + w // 2, y + 34, 28, TEAL, False)
        c.text(x + 8, y + 8, "1,246", 1, SAND, True)
    elif kind == "taiwan":
        building(c, x + 40, gy - 46, 24, 46, BLUE, INK)
        c.rect(x + 88, gy - 58, 14, 58, TEAL)
        c.poly([(x + 82, gy - 58), (x + 95, gy - 72), (x + 108, gy - 58)], TEAL)
        c.rect(x + 112, gy - 26, 48, 26, WHITE)
        c.frame(x + 112, gy - 26, 48, 26, INK, 2)
        c.rect(x + 128, gy - 38, 16, 12, WHITE)
        c.line(x + 124, gy - 16, x + 134, gy - 8, GREEN, 3)
        c.line(x + 134, gy - 8, x + 150, gy - 22, GREEN, 3)
        c.text(x + 8, y + 8, "9/22", 1, BLUE, True)
    elif kind == "victoria":
        c.rect(x + 28, gy - 34, 92, 34, (254, 243, 199))
        for px in range(x + 36, x + 112, 12):
            c.rect(px, gy - 28, 5, 24, WHITE)
        c.poly([(x + 22, gy - 34), (x + 74, gy - 52), (x + 126, gy - 34)], GOLD)
        c.rect(x + 132, gy - 24, 38, 24, WHITE)
        c.line(x + 140, gy - 14, x + 150, gy - 6, GREEN, 3)
        c.line(x + 150, gy - 6, x + 164, gy - 20, GREEN, 3)
        c.text(x + 8, y + 8, "12", 1, GOLD, True)
    elif kind == "gaza":
        building(c, x + 58, gy - 34, 58, 34, WHITE, TEAL)
        c.rect(x + 81, gy - 28, 12, 20, RED)
        c.rect(x + 75, gy - 22, 24, 8, RED)
        for i, px in enumerate([98, 116, 134, 152]):
            person(c, x + px, gy - 14, DARK if i % 2 else GREY, 1)
        c.rect(x + 96, gy - 4, 58, 5, BROWN)
        c.text(x + 8, y + 8, "MSF", 1, RED, True)
    elif kind == "riyadh":
        for bx, bh in [(20, 34), (48, 52), (80, 42), (112, 60), (146, 38)]:
            c.rect(x + bx, gy - bh, 20, bh, (254, 215, 170))
        c.line(x + 18, y + 14, x + 92, y + 34, RED, 2)
        c.line(x + 150, gy - 58, x + 96, y + 34, TEAL, 2)
        burst(c, x + 96, y + 34, 12, TEAL)
        c.text(x + 8, y + 8, "STOPPED", 1, TEAL, True)
    elif kind == "falklands":
        c.rect(x, gy - 8, w, 24, (125, 211, 252))
        c.poly([(x + 22, gy - 8), (x + 70, gy - 22), (x + 112, gy - 8)], GREEN)
        c.poly([(x + 116, gy - 8), (x + 146, gy - 18), (x + 176, gy - 8)], GREEN)
        c.rect(x + 126, gy - 46, 8, 34, DARK)
        c.line(x + 104, gy - 46, x + 156, gy - 46, DARK, 2)
        c.line(x + 104, gy - 46, x + 130, gy - 12, DARK, 1)
        c.line(x + 156, gy - 46, x + 130, gy - 12, DARK, 1)
        c.text(x + 8, y + 8, "18-3", 1, BLUE, True)
    elif kind == "crete":
        c.rect(x, gy - 10, w, 26, (56, 189, 248))
        for i in range(5):
            c.line(x + 8 + i * 36, gy + 2, x + 24 + i * 36, gy + 2, WHITE, 2)
        boat(c, x + 34, gy - 18, 74, WHITE)
        boat(c, x + 126, gy - 12, 52, (254, 215, 170))
        c.circle(x + 104, gy - 18, 7, RED, False)
        c.circle(x + 104, gy - 18, 3, WHITE)
        c.text(x + 8, y + 8, "1,000", 1, BLUE, True)
    elif kind == "parade":
        for bx, bh in [(14, 44), (44, 62), (78, 38), (150, 56)]:
            c.rect(x + bx, gy - bh, 22, bh, (203, 213, 225))
        c.circle(x + 112, y + 24, 16, PINK)
        c.circle(x + 140, y + 32, 12, GOLD)
        c.line(x + 112, y + 40, x + 112, gy - 18, INK, 1)
        c.line(x + 140, y + 44, x + 140, gy - 18, INK, 1)
        for px in [30, 52, 74, 96, 122, 148]:
            person(c, x + px, gy - 12, RED if px % 3 else BLUE, 1)
        c.text(x + 8, y + 8, "100TH", 1, RED, True)
    elif kind == "shopping":
        c.rect(x + 28, gy - 52, 42, 58, DARK)
        c.rect(x + 33, gy - 47, 32, 42, WHITE)
        c.line(x + 38, gy - 16, x + 48, gy - 28, GREEN, 2)
        c.line(x + 48, gy - 28, x + 58, gy - 22, GREEN, 2)
        c.line(x + 58, gy - 22, x + 64, gy - 36, GREEN, 2)
        c.rect(x + 92, gy - 24, 34, 24, BROWN)
        c.rect(x + 132, gy - 34, 34, 34, GOLD)
        c.text(x + 8, y + 8, "$13.1BN", 1, GREEN, True)
    elif kind == "eu":
        c.rect(x + 28, gy - 22, 104, 18, BLUE)
        c.poly([(x + 48, gy - 22), (x + 66, gy - 36), (x + 104, gy - 36), (x + 122, gy - 22)], SKY)
        c.circle(x + 52, gy - 2, 8, DARK)
        c.circle(x + 112, gy - 2, 8, DARK)
        c.line(x + 132, gy - 30, x + 152, gy - 30, GOLD, 3)
        c.rect(x + 150, gy - 38, 8, 16, GOLD)
        c.text(x + 8, y + 8, "2030", 1, BLUE, True)
    elif kind == "tirana":
        building(c, x + 36, gy - 38, 44, 38, (254, 215, 170), RED)
        building(c, x + 126, gy - 42, 44, 42, (203, 213, 225), INK)
        for i, px in enumerate([70, 86, 102, 118]):
            person(c, x + px, gy - 14, RED if i % 2 else DARK, 1)
            c.line(x + px, gy - 24, x + px + 12, gy - 30, GOLD, 2)
        c.text(x + 8, y + 8, "30", 1, RED, True)
    c.rect(x + w - 30, y + h - 22, 24, 16, INK)
    c.text_c(x + w - 18, y + h - 18, str(num), 1, WHITE, True)
    c.clip = None


LEADS = [
    ("kunar", "KUNAR AFGHANISTAN", "DISASTER", "CONFIRMED", "AP/BBC",
     "SCHOOL BLAST KILLS 10",
     "Mining-explosives depot exploded in Asadabad; 110 wounded, most children.",
     "WHY IT MATTERS: explosives sat beside classrooms."),
    ("myanmar", "MOE BYE MYANMAR", "CONFLICT", "REPORTED", "AFP",
     "WEDDING STRIKE KILLS 21",
     "Saturday afternoon airstrike hit a wedding venue; five children among dead, 40+ wounded.",
     "WHY IT MATTERS: air war reached a celebration."),
    ("drones", "UKRAINE RUSSIA", "WAR", "CLAIM", "MOSCOW/KYIV",
     "1,246 DRONES CLAIMED",
     "Moscow claim; Kyiv reports 10 civilians killed Sat; Nizhyn deaths from Fri strike.",
     "WHY IT MATTERS: scale claim vs civilian toll."),
]

MEDIUM = [
    ("taiwan", "TAIWAN", "POLITICS", "REPORTED", "REUTERS/AP",
     "KMT KEEPS TAIPEI", "DPP rises to 9 of 22 local seats."),
    ("victoria", "VICTORIA", "POLITICS", "CONFIRMED", "AAP/REUTERS",
     "LABOR ERA ENDS", "Coalition wins; Jess Wilson to lead."),
    ("gaza", "GAZA CITY", "WAR HEALTH", "REPORTED", "AP/MSF",
     "2 GUARDS MOURNED", "Sat mourning after late-Fri strike."),
    ("riyadh", "RIYADH", "CONFLICT", "OFFICIAL", "COALITION/AP",
     "MISSILE STOPPED", "Cruise missile intercepted; Sanaa 15+ hurt."),
    ("falklands", "FALKLANDS", "LAW ENERGY", "OFFICIAL", "UN NEWS",
     "DRILLING BID REJECTED", "Argentina bid rejected 18-3."),
    ("crete", "CRETE", "MIGRATION", "OFFICIAL", "COAST GUARD",
     "1,000 RESCUED", "Two bodies found; 41 saved at Gavdos."),
    ("parade", "NEW YORK", "CULTURE", "CONFIRMED", "AP",
     "100TH PARADE MARCHES", "Returns Sat after weather delay."),
    ("shopping", "USA", "BUSINESS", "REPORTED", "ADOBE/REUTERS",
     "$13.1BN", "Web spend up 11.1%, Adobe says."),
    ("eu", "BRUSSELS EU", "POLICY", "OFFICIAL", "REUTERS",
     "DELAY TO 2030", "Hybrid rating update postponed."),
    ("tirana", "TIRANA", "PROTEST", "REPORTED", "REUTERS",
     "PROTEST VIOLENCE", "Student march clashes; 30 hurt."),
]

ALSO = [
    "LOS ANGELES M5.0 QUAKE - USGS",
    "ALL BLACKS 26-8 ENGLAND - REUTERS",
    "NETANYAHU OFFERS EISENKOT FIRST TURN",
    "FRANCE MARCHES 44,500 - REUTERS",
    "8 COUNTRIES URGE PA VOTE BY 2027",
    "UK DWP CONFIRMS CYBERATTACK - REUTERS",
    "KAMCHATKA M6.7 13:15 UTC - USGS",
    "MALININ WINS NHK 305.31 - REUTERS",
    "SIMA FIVE GOALS IN 38 MIN - REPORTS",
    "WALES BEAT JAPAN 40-10 - REUTERS",
    "PALMEIRAS 4TH LIBERTADORES - REUTERS",
    "BRENTFORD 4-0 MAN UNITED - REUTERS",
    "PSG BEAT LORIENT 2-0 - REPORTS",
    "AKASH DEEP 5/99, NZ 356 - REPORTS",
    "RANGERS BEAT FALKIRK 2-1 - REPORTS",
    "GUKESH-SINDAROV GAME 4 DRAWN",
    "ALBANESE ARRIVES MEXICO CITY - REUTERS",
    "IRAN URGES IRAQ: REJECT US ROLE",
    "IRAN RIAL NEAR 3M PER DOLLAR",
    "KABAYEL KEEPS WBC BELT - REUTERS",
    "BEZZECCHI VALENCIA POLE RECORD",
    "ALCARAZ PUTS SPAIN IN DAVIS FINAL",
    "ANTONELLI SWEEPS QATAR PRACTICE",
    "TAIWAN NUCLEAR VOTE: 62% YES - CEC",
    "TAIWAN: 33 AIRCRAFT, 8 WARSHIPS",
    "SPRINGBOKS RESHUFFLE FOR FINAL",
    "LEEDS BEAT COVENTRY 3-0 - PA/SKY",
    "INTER 4-0 GENOA, THURAM TWICE",
    "ALAVES STUN REAL MADRID 2-1",
]

DATE_CHECK = [
    "KENYA VERDICT FRI 27", "PERU HELICOPTER THU 26",
    "CANADA BILL 21 FRI 27", "CANARY BOAT FRI 27",
    "DRC EBOLA DATA 24-26", "ECUADOR REPORT FRI 27",
    "AIR FORCE CLOUD FRI 27", "GERMANY BUDGET FRI 27",
    "SPAIN ELECTION SUN 29", "MYANMAR SCHOOL THU",
    "INDIA U20 CHESS FRI 27", "SOFIA PROTEST FRI 27",
    "S&P FRANCE FRI 27", "NZ FINAL COUNT FRI 27",
    "BLACK SEA OFFER FRI 27", "UGANDA LUBERO FRI 27",
]

PINS = [
    (1, 0.655, 0.30, "KUNAR"), (2, 0.725, 0.42, "MYANMAR"), (3, 0.585, 0.18, "UKRAINE"),
    (4, 0.795, 0.36, "TAIWAN"), (5, 0.885, 0.72, "VICTORIA"), (6, 0.595, 0.325, "GAZA"),
    (7, 0.625, 0.41, "RIYADH"), (8, 0.325, 0.86, "FALKLANDS"), (9, 0.56, 0.35, "CRETE"),
    (10, 0.265, 0.30, "NEW YORK"), (11, 0.20, 0.34, "USA"), (12, 0.485, 0.22, "EU"),
    (13, 0.525, 0.30, "TIRANA"),
]


def badge(c, x, y, text):
    colors = {"CONFIRMED": TEAL, "OFFICIAL": BLUE, "REPORTED": GOLD, "CLAIM": RED}
    col = colors.get(text, GREY)
    w = c.text_w(text, 1) + 8
    c.rect(x - w, y, w, 11, col)
    c.text(x - w + 4, y + 2, text, 1, WHITE, True)


def panel_head(c, x, y, w, num, place, field, cert):
    c.circle(x + 10, y + 7, 8, RED)
    c.text_c(x + 10, y + 4, str(num), 1, WHITE, True)
    c.text(x + 22, y + 1, place, 1, INK, True)
    c.text(x + 22, y + 9, field, 1, GREY, False)
    badge(c, x + w - 4, y + 1, cert)


def draw_lead(c, story, num, x, y, w, h):
    kind, place, field, cert, source, head, sub, why = story
    c.rect(x, y, w, h, WHITE)
    c.frame(x, y, w, h, INK, 2)
    panel_head(c, x + 6, y + 5, w - 12, num, place, field, cert)
    scene(c, kind, x + 6, y + 24, w - 12, 86, num)
    yy = draw_wrap(c, x + 8, y + 116, head, 25, 2, INK, True, 17, 2)
    yy = draw_wrap(c, x + 8, yy + 3, sub, 50, 1, DARK, False, 9, 3)
    yy = draw_wrap(c, x + 8, yy + 3, why, 50, 1, TEAL, True, 9, 2)
    c.text(x + 8, y + h - 12, "SOURCE " + source, 1, GREY, True)


def draw_medium(c, story, num, x, y, w, h):
    kind, place, field, cert, source, head, sub = story
    c.rect(x, y, w, h, WHITE)
    c.frame(x, y, w, h, INK, 2)
    panel_head(c, x + 5, y + 4, w - 10, num, place, field, cert)
    scene(c, kind, x + 5, y + 21, w - 10, 50, num)
    draw_wrap(c, x + 7, y + 74, head, 15, 2, INK, True, 16, 2)
    draw_wrap(c, x + 7, y + 109, sub, 30, 1, DARK, False, 9, 2)
    c.text(x + 7, y + h - 11, source, 1, GREY, True)


def draw_map(c, x, y, w, h):
    c.rect(x, y, w, h, WHITE)
    c.frame(x, y, w, h, INK, 2)
    c.text(x + 8, y + 6, "WHERE THE DRAWN STORIES HAPPENED", 1, INK, True)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 58
    c.rect(mx, my, mw, mh, (219, 234, 254))
    lands = [
        # North America
        [(0.03, 0.30), (0.08, 0.16), (0.16, 0.10), (0.25, 0.12), (0.31, 0.20),
         (0.30, 0.30), (0.26, 0.36), (0.22, 0.42), (0.18, 0.40), (0.14, 0.44),
         (0.11, 0.36), (0.06, 0.36)],
        # South America
        [(0.20, 0.48), (0.27, 0.46), (0.33, 0.54), (0.34, 0.64), (0.30, 0.78),
         (0.27, 0.92), (0.24, 0.80), (0.21, 0.62)],
        # Europe
        [(0.46, 0.24), (0.50, 0.14), (0.55, 0.12), (0.58, 0.20), (0.56, 0.28),
         (0.52, 0.32), (0.49, 0.30), (0.47, 0.28)],
        # Africa
        [(0.465, 0.40), (0.50, 0.36), (0.55, 0.37), (0.595, 0.43), (0.575, 0.52),
         (0.555, 0.66), (0.53, 0.76), (0.505, 0.68), (0.48, 0.56), (0.46, 0.48)],
        # Asia mainland
        [(0.56, 0.16), (0.66, 0.08), (0.80, 0.10), (0.90, 0.20), (0.86, 0.32),
         (0.79, 0.34), (0.76, 0.44), (0.72, 0.38), (0.68, 0.46), (0.64, 0.36),
         (0.60, 0.30), (0.57, 0.24)],
        # India and Southeast Asia
        [(0.64, 0.34), (0.69, 0.34), (0.665, 0.50)],
        [(0.72, 0.38), (0.76, 0.40), (0.74, 0.54), (0.71, 0.48)],
        # Australia and New Zealand
        [(0.78, 0.58), (0.86, 0.54), (0.91, 0.62), (0.89, 0.74), (0.81, 0.76),
         (0.77, 0.68)],
        [(0.92, 0.78), (0.94, 0.82), (0.92, 0.86)],
    ]
    for land in lands:
        pts = [(mx + int(px * mw), my + int(py * mh)) for px, py in land]
        c.poly(pts, (134, 239, 172))
        for i in range(len(pts)):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % len(pts)]
            c.line(x0, y0, x1, y1, (22, 101, 52), 1)
    for num, px, py, name in PINS:
        cx = mx + int(px * mw)
        cy = my + int(py * mh)
        c.circle(cx, cy, 7, WHITE)
        c.circle(cx, cy, 6, RED)
        c.text_c(cx, cy - 3, str(num), 1, WHITE, True)
    ly = y + h - 32
    for i, (num, px, py, name) in enumerate(PINS):
        col = i % 5
        row = i // 5
        c.text(x + 10 + col * 80, ly + row * 10, str(num) + " " + name, 1, DARK, True)


def render():
    c = Canvas()
    c.rect(0, 0, W, H, PAPER)
    c.frame(10, 10, W - 20, H - 20, INK, 3)
    c.text(24, 22, "THE WORLD IN ONE DAY", 2, RED, True)
    c.text(24, 44, "SATURDAY 28 NOVEMBER 2026", 4, INK, True)
    c.text(24, 76, "ALL STORIES HAPPENED OR WERE FIRST REPORTED THIS UTC DAY", 1, GREY, True)
    c.rect(790, 22, 210, 58, INK)
    c.text_c(895, 28, "42 STORIES", 2, WHITE, True)
    c.text_c(895, 48, "13 DRAWN 12 REGIONS", 1, SAND, True)
    c.text_c(895, 60, "ONE UTC DAY", 1, WHITE, True)
    chips = ["CENTRAL ASIA", "SE ASIA", "EAST ASIA", "OCEANIA", "EUROPE", "MIDDLE EAST",
             "N AMERICA", "S AMERICA", "AFRICA", "EURASIA", "S ATLANTIC", "GLOBAL"]
    cx = 24
    for chip in chips:
        w = c.text_w(chip, 1) + 10
        c.rect(cx, 94, w, 14, WHITE)
        c.frame(cx, 94, w, 14, TEAL, 1)
        c.text(cx + 5, 97, chip, 1, TEAL, True)
        cx += w + 6
    c.text(24, 116, "UTC TIMELINE", 1, RED, True)
    c.line(110, 136, 1000, 136, INK, 2)
    timeline = [("00-06", "DRONES"), ("AM", "KUNAR"), ("DAY", "TAIWAN VOTE"),
                ("13:15", "KAMCHATKA"), ("PM", "MYANMAR"), ("16:30", "MEXICO CITY"),
                ("20:00", "LIBERTADORES"), ("LATE", "NETANYAHU")]
    for i, (t, label) in enumerate(timeline):
        tx = 128 + i * 118
        c.circle(tx, 136, 5, RED)
        c.text_c(tx, 122, t, 1, INK, True)
        c.text_c(tx, 146, label, 1, DARK, True)
    lead_y = 166
    lead_w = 322
    for i, story in enumerate(LEADS):
        draw_lead(c, story, i + 1, 18 + i * (lead_w + 10), lead_y, lead_w, 210)
    med_y = 382
    med_w = 194
    for i, story in enumerate(MEDIUM):
        col = i % 5
        row = i // 5
        draw_medium(c, story, i + 4, 18 + col * (med_w + 5), med_y + row * 145, med_w, 140)
    ny = 674
    c.rect(18, ny, 988, 34, INK)
    c.text(28, ny + 5, "DAY IN NUMBERS", 1, SAND, True)
    nums = ["10 KUNAR DEAD", "21 MYANMAR DEAD", "1,246 DRONES", "1,000 RESCUED",
            "$13.1BN", "44,500 MARCHED", "M6.7 KAMCHATKA"]
    nx = 28
    for n in nums:
        c.text(nx, ny + 18, n, 1, WHITE, True)
        nx += c.text_w(n, 1) + 18
    by = 716
    c.rect(18, by, 566, 282, WHITE)
    c.frame(18, by, 566, 282, INK, 2)
    c.text(28, by + 7, "ALSO ON SATURDAY 14-42", 2, RED, True)
    for i, item in enumerate(ALSO):
        col = i // 15
        row = i % 15
        x = 28 + col * 282
        y = by + 30 + row * 17
        c.text(x, y, str(i + 14), 1, RED, True)
        draw_wrap(c, x + 22, y, item, 42, 1, DARK, False, 8, 2)
    draw_map(c, 594, by, 412, 158)
    dy = by + 166
    c.rect(594, dy, 412, 116, (255, 247, 237))
    c.frame(594, dy, 412, 116, GOLD, 2)
    c.text(604, dy + 7, "DATE CHECK: LEFT OUT ON PURPOSE", 1, INK, True)
    for i, item in enumerate(DATE_CHECK):
        col = i % 2
        row = i // 2
        c.text(604 + col * 204, dy + 22 + row * 11, item, 1, DARK, False)
    c.text(24, 1004, "BADGES: CONFIRMED VERIFIED FACT. OFFICIAL OFFICIAL SOURCE. REPORTED NEWS REPORT. CLAIM UNVERIFIED CLAIM. SCENES ARE DRAWN, NOT PHOTOGRAPHS.", 1, INK, True, 1)
    return c


def png_bytes(canvas):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(canvas.px[y * W * 3:(y + 1) * W * 3])

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
            chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(render())
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
