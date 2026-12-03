"""Pixel-canvas drawing library with a minimal PNG writer (stdlib only)."""

import math
import struct
import zlib

INK = (24, 24, 28)
PAPER = (246, 242, 233)
ACCENT = (164, 32, 40)
GREY = (110, 108, 100)
LIGHT = (226, 220, 205)
BLUE = (36, 64, 120)
GOLD = (176, 132, 40)
GREEN = (44, 96, 60)
SKY = (168, 196, 224)


class Canvas:
    def __init__(self, width, height, background=PAPER):
        self.w = width
        self.h = height
        self.pixels = bytearray(background * (width * height))

    def _index(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return (y * self.w + x) * 3

    def set_pixel(self, x, y, color):
        i = self._index(x, y)
        if i is not None:
            self.pixels[i:i + 3] = bytes(color)

    def get_pixel(self, x, y):
        i = self._index(x, y)
        if i is None:
            return (0, 0, 0)
        return (self.pixels[i], self.pixels[i + 1], self.pixels[i + 2])

    def rect(self, x, y, w, h, color):
        x0 = max(0, int(x))
        y0 = max(0, int(y))
        x1 = min(self.w, int(x + w))
        y1 = min(self.h, int(y + h))
        row = bytes(color)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.pixels[i:i + (x1 - x0) * 3] = row * (x1 - x0)

    def frame(self, x, y, w, h, color, thickness=1):
        t = max(1, int(thickness))
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, thickness=1):
        t = max(1, int(thickness))
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        x, y = int(x0), int(y0)
        while True:
            self.rect(x - t // 2, y - t // 2, t, t, color)
            if x == int(x1) and y == int(y1):
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, color, fill=False):
        cx, cy, r = float(cx), float(cy), float(r)
        x0 = max(0, int(cx - r - 1))
        x1 = min(self.w - 1, int(cx + r + 1))
        y0 = max(0, int(cy - r - 1))
        y1 = min(self.h - 1, int(cy + r + 1))
        if fill:
            rr = r * r
            for y in range(y0, y1 + 1):
                dy = y - cy
                span = max(0.0, rr - dy * dy) ** 0.5
                self.rect(int(cx - span), y, int(2 * span) + 1, 1, color)
        else:
            steps = max(64, int(8 * r) + 1)
            for i in range(steps + 1):
                ang = 2 * math.pi * i / steps
                px = int(round(cx + r * math.cos(ang)))
                py = int(round(cy + r * math.sin(ang)))
                self.set_pixel(px, py, color)

    def triangle(self, points, color):
        (x0, y0), (x1, y1), (x2, y2) = points
        min_y = int(min(y0, y1, y2))
        max_y = int(max(y0, y1, y2))
        for y in range(min_y, max_y + 1):
            yc = y + 0.5
            xs = []
            edges = ((x0, y0, x1, y1), (x1, y1, x2, y2), (x2, y2, x0, y0))
            for xa, ya, xb, yb in edges:
                if ya == yb:
                    continue
                if (ya <= yc < yb) or (yb <= yc < ya):
                    t = (yc - ya) / (yb - ya)
                    xs.append(xa + t * (xb - xa))
            if len(xs) >= 2:
                xs.sort()
                self.rect(xs[0], y, xs[-1] - xs[0] + 1, 1, color)

    def save_png(self, path):
        def chunk(tag, data):
            return (struct.pack(">I", len(data)) + tag + data
                    + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))

        sig = b"\x89PNG\r\n\x1a\n"
        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        raw = bytearray()
        stride = self.w * 3
        for y in range(self.h):
            raw.append(0)
            raw += self.pixels[y * stride:(y + 1) * stride]
        out = [sig, chunk(b"IHDR", ihdr),
               chunk(b"IDAT", zlib.compress(bytes(raw), 6)),
               chunk(b"IEND", b"")]
        with open(path, "wb") as f:
            f.write(b"".join(out))


def chip(cv, x, y, n):
    import font
    cv.rect(x, y, 26, 16, ACCENT)
    text = str(n)
    w = font.text_width(text, 2)
    font.text(cv, x + (26 - w) // 2, y + 3, text, PAPER, 2)


def pin(cv, cx, cy, n):
    import font
    cv.circle(cx, cy, 9, ACCENT, fill=True)
    text = str(n)
    w = font.text_width(text, 1)
    font.text(cv, cx - w // 2, cy - 4, text, PAPER, 1)


def band(cv, y, h):
    cv.rect(28, y, 968, h, INK)
