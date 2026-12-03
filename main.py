"""THE THURSDAY LEDGER - 3 December 2026 broadsheet (top half: bands B1-B5)."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if "MAKEFUN_BOT_DIR" in os.environ:
    sys.path.insert(0, os.environ["MAKEFUN_BOT_DIR"])

import draw
import font
import map
import stories

W, H = 1024, 1024
COL_X, COL_R = 28, 996
COL_W = COL_R - COL_X  # 968

# Timeline geometry: 24 h mapped onto 896 px starting at x=64.
AXIS_X0, AXIS_X1, AXIS_Y = 64, 960, 148
PX_PER_HOUR = (AXIS_X1 - AXIS_X0) / 24.0

# Stories pinned on the timeline. The seven also-on football stories
# (16-22) all share hour 22 and would stack into an unreadable clump,
# so they are deliberately left unpinned; only leads, cards and story 15
# get pins.
PINNED = {1, 2, 3, 4, 5, 6, 9, 10, 12, 15}


def _hour_x(hour):
    return AXIS_X0 + hour * PX_PER_HOUR


def draw_top(cv):
    """Draw bands B1-B5: masthead, dateline+timeline, leads A/B/C, numbers."""

    # ---- B1: masthead (y 20-102) ----
    font.draw_text_center(cv, W // 2, 22, "THE THURSDAY LEDGER", 7, draw.INK)

    n_stories = len(stories.STORIES)
    n_regions = len({s["region"] for s in stories.STORIES})
    n_fields = len({s["field"] for s in stories.STORIES})
    stats = ("%d STORIES · %d CONTINENTS · %d FIELDS · "
             "EVERY STORY DATED + SOURCED" % (n_stories, n_regions, n_fields))
    cv.rect(COL_X, 76, COL_W, 26, draw.INK)
    font.draw_text_center(cv, W // 2, 82, stats, 2, draw.PAPER)

    # ---- B2: dateline + timeline (y 108-172) ----
    font.draw_text(cv, COL_X, 108, "NO. 3", 2, draw.GREY)
    font.draw_text_center(cv, W // 2, 108, "THURSDAY, 3 DECEMBER 2026", 2, draw.INK)
    font.draw_text_right(cv, COL_R, 108, "ALL TIMES UTC", 2, draw.GREY)
    cv.rect(COL_X, 128, COL_W, 2, draw.INK)

    # Timeline axis: 896 px = 24 h.
    cv.rect(AXIS_X0, AXIS_Y, AXIS_X1 - AXIS_X0, 1, draw.INK)
    for h in range(0, 25, 2):
        tx = int(round(_hour_x(h)))
        cv.rect(tx, AXIS_Y - 2, 1, 4, draw.INK)
    for h, label in ((0, "00"), (6, "06"), (12, "12"), (18, "18"), (24, "24")):
        font.draw_text_center(cv, int(round(_hour_x(h))), 158, label, 2, draw.GREY)

    # Pins. Stories sharing an hour are split +-10 px vertically so the
    # ACCENT dots do not overlap.
    by_hour = {}
    for s in stories.STORIES:
        if s["n"] in PINNED and s["hour_utc"] is not None:
            by_hour.setdefault(s["hour_utc"], []).append(s)
    for hour in sorted(by_hour):
        group = sorted(by_hour[hour], key=lambda s: s["n"])
        for i, s in enumerate(group):
            dy = (-10 if i % 2 == 0 else 10) if len(group) > 1 else 0
            px = int(round(_hour_x(hour)))
            py = AXIS_Y + dy
            cv.circle(px, py, 8, draw.ACCENT, fill=True)
            font.draw_text_center(cv, px, py - 4, str(s["n"]), 1, draw.PAPER)

    # ---- B3: lead A - story 1 (y 180-384) ----
    a = stories.STORIES[0]
    kx = f"{a['region']} / {a['field']}"
    font.draw_text(cv, COL_X, 180, kx, 2, draw.ACCENT)
    # Full tag with status in the kicker row (authorised deviation: the
    # spec's literal y-positions overrun the 204 px art band). Drawn as
    # two calls - outlet in GREY, " . STATUS" in ACCENT.
    outlet, _, status = a["tag"].partition(" · ")
    status_part = " · " + status if status else ""
    tag_w = (font.text_width(outlet, 2)
             + font.text_width(status_part, 2))
    tx = COL_R - tag_w
    font.draw_text(cv, tx, 180, outlet, 2, draw.GREY)
    font.draw_text(cv, tx + font.text_width(outlet, 2), 180,
                   status_part, 2, draw.ACCENT)

    for i, line in enumerate(a["headline"]):
        font.draw_text(cv, COL_X, 196 + i * 57, line, 7, draw.INK)
    cv.rect(COL_X, 304, 608, 2, draw.ACCENT)
    for i, line in enumerate(a["body"]):
        font.draw_text(cv, COL_X, 310 + i * 26, line, 3, draw.INK)

    # Art panel: flat night scene over Riyadh.
    px, py, pw, ph = 652, 180, 344, 204
    cv.frame(px, py, pw, ph, draw.INK, 1)
    # Blue night sky (interior, above the 16 px caption strip).
    cv.rect(px + 1, py + 1, pw - 2, ph - 17, draw.BLUE)
    # GOLD stars.
    for sx, sy in ((690, 215), (735, 250), (775, 210), (815, 265),
                   (860, 225), (905, 255), (945, 215), (700, 320),
                   (790, 330), (930, 330)):
        cv.rect(sx, sy, 2, 2, draw.GOLD)
    # Interception burst high in the sky: radiating GOLD/ACCENT rays.
    bx, by = 852, 262
    for k in range(8):
        ang = k * 3.14159265 / 4.0
        col = draw.GOLD if k % 2 == 0 else draw.ACCENT
        cv.line(bx, by, bx + int(round(16 * math.cos(ang))),
                by + int(round(16 * math.sin(ang))), col, 1)
    cv.circle(bx, by, 2, draw.GOLD, fill=True)
    # INK Riyadh skyline silhouette along the bottom of the scene.
    ground = py + ph - 17  # y = 367
    buildings = [
        (660, 26, 34), (692, 40, 50), (738, 22, 30), (766, 34, 44),
        (806, 20, 60), (832, 46, 40), (884, 24, 36), (914, 30, 28),
        (950, 22, 38),
    ]
    for bx0, bw, bh in buildings:
        cv.rect(bx0, ground - bh, bw, bh, draw.INK)
    # Kingdom Centre: tall tower with a triangular crown and a small
    # triangular opening near the top.
    tx0, tw, th = 852, 14, 118
    cv.rect(tx0, ground - th, tw, th, draw.INK)
    cv.triangle([(tx0 - 3, ground - th), (tx0 + tw + 3, ground - th),
                 (tx0 + tw // 2, ground - th - 16)], draw.INK)
    cv.triangle([(tx0 + 4, ground - th + 12), (tx0 + 10, ground - th + 12),
                 (tx0 + 7, ground - th + 6)], draw.PAPER)
    # Thin GREY smoke plume rising from behind the skyline.
    plume = [(700, ground - 44), (694, ground - 60), (700, ground - 76),
             (692, ground - 92), (698, ground - 108)]
    for (x0, y0), (x1, y1) in zip(plume, plume[1:]):
        cv.line(x0, y0, x1, y1, draw.GREY, 1)
    # Caption strip inside the bottom 16 px of the panel.
    cv.rect(px + 1, py + ph - 16, pw - 2, 16, draw.INK)
    font.draw_text_center(cv, px + pw // 2, py + ph - 14,
                          "RIYADH - SMOKE OVER OLAYA", 2, draw.PAPER)

    # ---- B4: leads B/C - stories 2-3 (y 392-496) ----
    cv.rect(512, 392, 1, 104, draw.INK)  # vertical hairline between columns
    for col_x in (COL_X, 524):
        col_w = 472
        s = stories.STORIES[1] if col_x == COL_X else stories.STORIES[2]
        draw.chip(cv, col_x, 392, s["n"])
        font.draw_text(cv, col_x + 30, 393, f"{s['region']} / {s['field']}",
                       2, draw.ACCENT)
        # Outlet-only tag: the full tag with status would overlap the
        # kicker inside the 472 px column (verified by measurement).
        font.draw_text_right(cv, col_x + col_w, 393, s["outlet"], 2, draw.GREY)
        font.draw_text(cv, col_x, 412, s["headline"][0], 5, draw.INK)
        for i, line in enumerate(s["body"]):
            font.draw_text(cv, col_x, 449 + i * 26, line, 3, draw.INK)

    # ---- B5: numbers band (y 504-556) ----
    cv.rect(COL_X, 504, COL_W, 52, draw.INK)
    for i, cell_x in enumerate((28, 221, 414, 607, 800)):
        if i:
            cv.rect(cell_x, 504, 1, 52, draw.PAPER)
        d = stories.NUMBERS[i]
        cx = cell_x + 96
        font.draw_text_center(cv, cx, 508, d["value"], 4, draw.PAPER)
        font.draw_text_center(cv, cx, 540, d["label"], 2, draw.PAPER)


def _card_tag(s):
    return s["tag"]


def draw_bottom(cv):
    """Draw bands B6-B10: cards, date-check, map, also-on, footer."""

    # ---- B6: story cards 4-13 (y 564-732) ----
    card_xs = (28, 223, 418, 613, 808)
    card_ys = (564, 652)
    for i, s in enumerate(stories.CARDS):
        cx0 = card_xs[i % 5]
        cy0 = card_ys[i // 5]
        cv.rect(cx0, cy0, 186, 80, draw.LIGHT)
        draw.chip(cv, cx0, cy0, s["n"])
        tag = _card_tag(s)
        font.draw_text_right(cv, cx0 + 186, cy0, tag, 2, draw.GREY)
        for j, line in enumerate(s["headline"][:2]):
            font.draw_text(cv, cx0, cy0 + 20 + j * 23, line, 3, draw.INK)
        font.draw_text(cv, cx0, cy0 + 66, s["summary"][:15], 2, draw.INK)

    # ---- B7: date-check strip (y 740-776) ----
    cv.frame(28, 740, 968, 36, draw.INK, 1)
    for i, line in enumerate(stories.DATE_CHECK_LINES[:2]):
        font.draw_text(cv, 40, 744 + i * 16, line[:78], 2, draw.INK)

    # ---- B8: map band (y 784-884) ----
    font.draw_text(cv, COL_X, 784, "WHERE IT HAPPENED", 2, draw.INK)

    # Pin offsets per block, consumed in story-number order.
    pin_specs = {
        "ASIA": [(18, 12), (43, 24), (68, 12), (93, 24), (118, 12), (138, 24)],
        "N AMERICA": [(20, 12), (60, 20), (100, 12)],
        "EUROPE": [(12, 11), (32, 11), (51, 11)],
        "AFRICA": [(35, 19)],
    }
    pins = []
    for s in stories.STORIES[:13]:
        block = map.REGION_TO_BLOCK.get(s["pin"], s["pin"])
        dx, dy = pin_specs[block].pop(0)
        pins.append({"block": s["pin"], "dx": dx, "dy": dy, "n": s["n"]})
    map.draw_map(cv, 28, 802, pins)

    font.draw_text(cv, 572, 784, "BY REGION", 2, draw.INK)
    counts = map.region_counts(stories.STORIES)
    lines = map.format_region_lines(counts, max_chars=35, max_lines=5)
    for i, line in enumerate(lines):
        font.draw_text(cv, 572, 802 + i * 16, line, 2, draw.INK)

    # ---- B9: also-on list (y 892-988) ----
    font.draw_text(cv, COL_X, 892, "ALSO ON THURSDAY", 2, draw.INK)
    font.draw_text_right(cv, COL_R, 892,
                         "%d MORE STORIES" % len(stories.ALSO_ON), 2, draw.GREY)
    col_xs = (28, 268, 508, 748)
    for i, s in enumerate(stories.ALSO_ON):
        col = i // 5
        row = i % 5
        x0 = col_xs[col]
        y0 = 910 + row * 16
        num = "%02d" % s["n"]
        font.draw_text(cv, x0, y0, num, 2, draw.ACCENT)
        font.draw_text(cv, x0 + font.text_width(num, 2) + 6,
                       y0, s["headline"], 2, draw.INK)

    # ---- B10: footer (y 994-1008) ----
    cv.rect(COL_X, 992, COL_W, 1, draw.INK)
    outlets = set()
    for s in stories.STORIES:
        outlets.update(s["outlet"].split(" + "))
    colophon = ("COMPILED FROM %d SOURCES · ALL DATED 3 DECEMBER 2026 · "
                "THE THURSDAY LEDGER" % len(outlets))
    font.draw_text_center(cv, W // 2, 994, colophon, 2, draw.GREY)


def main():
    cv = draw.Canvas(W, H)
    cv.frame(10, 10, 1004, 1004, draw.INK, 3)
    draw_top(cv)
    draw_bottom(cv)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    cv.save_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
