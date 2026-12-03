"""Schematic world map and region-count helpers."""

import draw

FIELD_W = 528
FIELD_H = 82
PIN_RADIUS = 9

BLOCKS = {
    "N AMERICA": ((8, 6, 118, 32), (26, 38, 58, 12)),
    "S AMERICA": ((102, 46, 42, 28),),
    "EUROPE": ((236, 4, 62, 22),),
    "AFRICA": ((244, 30, 70, 38),),
    "ASIA": ((308, 2, 148, 34), (398, 36, 48, 14)),
    "OCEANIA": ((450, 56, 54, 16),),
}

REGION_TO_BLOCK = {
    "ASIA-PACIFIC": "ASIA",
    "MIDDLE EAST": "ASIA",
}


def _block_name(block):
    return REGION_TO_BLOCK.get(block, block)


def _block_rects(block):
    return BLOCKS[_block_name(block)]


def _origin(rects):
    return min(rect[0] for rect in rects), min(rect[1] for rect in rects)


def _safe_bounds(rect):
    x, y, w, h = rect
    return (
        x + PIN_RADIUS + 1,
        y + PIN_RADIUS + 1,
        x + w - PIN_RADIUS - 2,
        y + h - PIN_RADIUS - 2,
    )


def _contains(rect, px, py):
    x, y, w, h = rect
    return x <= px < x + w and y <= py < y + h


def _bounds_distance(px, py, bounds):
    min_x, min_y, max_x, max_y = bounds
    dx = max(min_x - px, 0, px - max_x)
    dy = max(min_y - py, 0, py - max_y)
    return dx * dx + dy * dy


def _clamp_to_bounds(px, py, bounds):
    min_x, min_y, max_x, max_y = bounds
    if min_x > max_x:
        min_x = max_x = (min_x + max_x) / 2
    if min_y > max_y:
        min_y = max_y = (min_y + max_y) / 2
    return min(max(px, min_x), max_x), min(max(py, min_y), max_y)


def _pin_center(px, py, rects):
    safe = [(rect, _safe_bounds(rect)) for rect in rects]
    valid = [(rect, bounds) for rect, bounds in safe
             if bounds[0] <= bounds[2] and bounds[1] <= bounds[3]]
    pool = valid or safe

    containing = [item for item in pool if _contains(item[0], px, py)]
    if containing:
        rect, bounds = containing[0]
    else:
        rect, bounds = min(pool, key=lambda item: _bounds_distance(px, py, item[1]))

    cx, cy = _clamp_to_bounds(px, py, bounds)
    return int(round(cx)), int(round(cy))


def draw_map(cv, x, y, pins):
    for rects in BLOCKS.values():
        for rx, ry, rw, rh in rects:
            cv.rect(x + rx, y + ry, rw, rh, draw.LIGHT)
            cv.frame(x + rx, y + ry, rw, rh, draw.INK, 1)

    for pin in pins or []:
        rects = _block_rects(pin["block"])
        ox, oy = _origin(rects)
        cx, cy = _pin_center(ox + pin["dx"], oy + pin["dy"], rects)
        draw.pin(cv, x + cx, y + cy, pin["n"])


def region_counts(stories):
    counts = {}
    for story in stories:
        region = story.get("region")
        if region is not None:
            counts[region] = counts.get(region, 0) + 1
    return sorted(counts.items(), key=lambda item: -item[1])


def format_region_lines(counts, max_chars=35, max_lines=5):
    if hasattr(counts, "items"):
        counts = counts.items()
    entries = [f"{region} {count}" for region, count in counts]
    if not entries or max_chars <= 0 or max_lines <= 0:
        return []

    lines = []
    current = []
    current_len = 0
    last_index = len(entries) - 1
    for index, entry in enumerate(entries):
        addition = len(entry) + (3 if current else 0)
        trailing = 0 if index == last_index else 2
        if current and current_len + addition + trailing > max_chars:
            lines.append(" · ".join(current) + " ·")
            current = [entry]
            current_len = len(entry)
        else:
            current.append(entry)
            current_len += addition
    if current:
        lines.append(" · ".join(current))

    return lines[:max_lines]
