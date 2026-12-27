"""Unlabelled diagrams for the workbooks: the same pictures as the site, with numbers in place of the labels.

FIGURES maps a name to (function that returns the SVG, list of answers in number order).
Most take a picture from docs/images/ and swap its label text for numbers. The rest are drawn here.
"""
import html
import math
import re
from pathlib import Path

IMAGES = Path(__file__).resolve().parent.parent / 'docs' / 'images'
FONT = 'font-family="Arial, Helvetica, sans-serif"'

def marker(n, x, y, r):
    return (f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="#fff" stroke="#1a1a1a" stroke-width="{r / 8:g}"/>'
            f'<text x="{x:g}" y="{y + r * .38:g}" text-anchor="middle" style="text-anchor:middle" {FONT} font-size="{r * 1.1:g}" '
            f'font-weight="700" fill="#1a1a1a">{n}</text>')


def swap(path, labels=None, r=15, drop=(), height=0):
    """The site's SVG with label text swapped for numbers.

    labels: {number: [(text, dx, dy), ...]}. The number is drawn at the text's own position, moved by dx, dy.
    drop: text to remove (a picture's title, hints that give the answer away). 'text@x' picks out one of several.
    height: crop the bottom of the picture to this height.
    """
    def run():
        svg = (IMAGES / path).read_text(encoding='utf-8')
        svg = re.sub(r'<title.*?</title>|<desc.*?</desc>|<\?xml.*?\?>', '', svg, flags=re.S)
        find = {t[0]: (n, t[1], t[2]) for n, ts in (labels or {}).items() for t in ts}
        used = set()

        def one(m):
            tag, inner = m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
            x, y = (float(re.search(rf'\b{a}="([-\d.]+)"', tag).group(1)) for a in 'xy')
            for key in (inner, f'{inner}@{x:g}'):
                if key in find:
                    used.add(key)
                    n, dx, dy = find[key]
                    return marker(n, x + dx, y - r * .4 + dy, r)
                if key in drop:
                    used.add(key)
                    return ''
            return m.group(0)
        svg = re.sub(r'(<text[^>]*>)(.*?)</text>', one, svg, flags=re.S)
        missing = (set(find) | set(drop)) - used
        if missing:
            raise SystemExit(f'{path}: label text not found: {sorted(missing)}')
        if height:
            svg = re.sub(r'viewBox="0 0 (\d+) \d+" width="\d+" height="\d+"', rf'viewBox="0 0 \1 {height}"', svg, count=1)
        return svg
    return run


def line(pts, col, w, cap='round'):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'


# ------------------------------------------------------------------ scales to read and graphs to use
def text(x, y, t, size=14, anchor='middle', weight=400, col='#1a1a1a', extra=''):
    return f'<text x="{x:g}" y="{y:g}" {FONT} font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{col}"{extra}>{html.escape(str(t))}</text>'


def rule(x1, y1, x2, y2, w=1.6, col='#1a1a1a', dash=''):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{col}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'


def canvas(w, h, parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">' + ''.join(parts) + '</svg>'


def scale_marks(x, low, high, small, big, y_of, side, unit=1):
    """Marks up a vertical scale: every `small`, longer and numbered every `big`."""
    out = []
    # Numbers go beside a cylinder (marks inside the glass), but past the end of a thermometer's marks (outside it).
    number_x = x - 8 if side > 0 else x - 28
    for i in range(round((high - low) / small) + 1):
        v = low + i * small
        numbered = abs(v / big - round(v / big)) < 1e-6
        out.append(rule(x, y_of(v), x + side * (22 if numbered else 12), y_of(v)))
        if numbered:
            out.append(text(number_x, y_of(v) + 5, f'{v:g}', 15, 'end'))
    return ''.join(out)


def cylinders(items):
    """Close-up measuring cylinders side by side. items: (letter, low, high, small, big, reading) in mL."""
    def run():
        out = []
        for i, (letter, low, high, small, big, reading) in enumerate(items):
            x, top, foot = 80 + i * 230, 60, 330
            def y_of(v, low=low, high=high):
                return foot - 15 - (v - low) / (high - low) * (foot - top - 45)
            y = y_of(reading)
            out += [f'<path d="M{x} {y - 9:g} Q{x + 45} {y + 9:g} {x + 90} {y - 9:g} V{foot} H{x} Z" fill="#cfe8f7"/>',
                    f'<path d="M{x} {y - 9:g} Q{x + 45} {y + 9:g} {x + 90} {y - 9:g}" fill="none" stroke="#1565c0" stroke-width="2"/>',
                    rule(x, top, x, foot, 2.5), rule(x + 90, top, x + 90, foot, 2.5),
                    scale_marks(x, low, high, small, big, y_of, 1), text(x + 45, 34, letter, 20, weight=700), text(x - 8, 52, 'mL', 13, 'end')]
        return canvas(230 * len(items), 345, out)
    return run


def thermometers(items):
    """Close-up thermometers side by side, in degrees Celsius. items as for cylinders()."""
    def run():
        out = []
        for i, (letter, low, high, small, big, reading) in enumerate(items):
            x, top, foot = 95 + i * 230, 60, 320
            def y_of(v, low=low, high=high):
                return foot - 12 - (v - low) / (high - low) * (foot - top - 30)
            out += [f'<rect x="{x + 28}" y="{top}" width="22" height="{foot - top}" fill="#fff" stroke="#1a1a1a" stroke-width="2"/>',
                    f'<rect x="{x + 34}" y="{y_of(reading):g}" width="10" height="{foot - y_of(reading):g}" fill="#d32f2f"/>',
                    scale_marks(x + 28, low, high, small, big, y_of, -1),
                    text(x + 39, 34, letter, 20, weight=700), text(x + 62, 52, '°C', 13, 'start')]
        return canvas(230 * len(items), 335, out)
    return run


def rulers(items):
    """Bars on rulers. items: (letter, start, end) in cm."""
    def run():
        out, cm = [], 72
        for i, (letter, start, end) in enumerate(items):
            y = 40 + i * 115
            out += [text(18, y + 24, letter, 20, weight=700),
                    f'<rect x="{60 + start * cm:g}" y="{y}" width="{(end - start) * cm:g}" height="26" rx="4" fill="#ffcc80" stroke="#1a1a1a" stroke-width="1.5"/>',
                    f'<rect x="42" y="{y + 28}" width="{10 * cm + 36}" height="54" fill="#fffdf0" stroke="#1a1a1a" stroke-width="1.5"/>']
            for k in range(101):
                x = 60 + k * cm / 10
                out.append(rule(x, y + 28, x, y + 28 + (22 if k % 10 == 0 else 16 if k % 5 == 0 else 10), 1.2))
                if k % 10 == 0:
                    out.append(text(x, y + 70, k // 10, 14))
            out.append(text(44 + 10 * cm + 30, y + 98, 'cm', 13, 'end'))
        return canvas(820, 40 + 115 * len(items), out)
    return run


def dials(items):
    """Needle meters side by side. items: (letter, top of the scale, small, big, reading, unit)."""
    def run():
        out = []
        for i, (letter, high, small, big, reading, unit) in enumerate(items):
            cx, cy, r = 160 + i * 320, 190, 125
            def at(v, radius, high=high, cx=cx):
                a = math.radians(160 - 140 * v / high)
                return cx + radius * math.cos(a), cy - radius * math.sin(a)
            out.append(f'<rect x="{cx - 148}" y="34" width="296" height="196" rx="10" fill="#fff" stroke="#1a1a1a" stroke-width="2"/>')
            for k in range(round(high / small) + 1):
                v = k * small
                numbered = abs(v / big - round(v / big)) < 1e-6
                out.append(rule(*at(v, r - (16 if numbered else 9)), *at(v, r)))
                if numbered:
                    x, y = at(v, r - 30)
                    out.append(text(x, y + 5, f'{v:g}', 14))
            out += [rule(cx, cy, *at(reading, r - 6), 2.5, '#c62828'), f'<circle cx="{cx}" cy="{cy}" r="6" fill="#1a1a1a"/>',
                    text(cx, cy + 28, unit, 18, weight=700), text(cx, 22, letter, 20, weight=700)]
        return canvas(320 * len(items), 236, out)
    return run


def axes(title, x_label, y_label, y_low, y_high, y_step, w=640, h=360):
    """The frame of a graph. Returns (svg parts, function from a y value to its height on the page)."""
    left, foot, top = 75, h - 62, 48
    def y_of(v):
        return foot - (v - y_low) / (y_high - y_low) * (foot - top)
    out = [text((left + w) / 2, 24, title, 16, weight=700), text((left + w) / 2, h - 10, x_label, 14, weight=700),
           text(20, (top + foot) / 2, y_label, 14, weight=700, extra=f' transform="rotate(-90 20 {(top + foot) / 2:g})"')]
    for k in range(round((y_high - y_low) / y_step) + 1):
        v = y_low + k * y_step
        out += [rule(left, y_of(v), w - 15, y_of(v), 1, '#d5d5d5'), text(left - 8, y_of(v) + 5, f'{v:g}', 13, 'end')]
    return out + [rule(left, top, left, foot, 2), rule(left, foot, w - 15, foot, 2)], y_of


def points(title, x_label, y_label, data, x_high, x_step, y_high, y_step, joined=False, fit=None):
    """A scatter or line graph from zero. fit: (x1, y1, x2, y2) of a line of best fit."""
    def run():
        out, y_of = axes(title, x_label, y_label, 0, y_high, y_step)
        def x_of(v):
            return 75 + v / x_high * 530
        for k in range(round(x_high / x_step) + 1):
            out += [rule(x_of(k * x_step), 48, x_of(k * x_step), 298, 1, '#d5d5d5'), text(x_of(k * x_step), 318, f'{k * x_step:g}', 13)]
        if joined:
            out.append(line([(x_of(x), y_of(y)) for x, y in data], '#2d6a4f', 2.5))
        if fit:
            out.append(rule(x_of(fit[0]), y_of(fit[1]), x_of(fit[2]), y_of(fit[3]), 2.5, '#c62828'))
        for x, y in data:
            a, b = x_of(x), y_of(y)
            out.append(f'<path d="M{a - 5:g} {b - 5:g}l10 10m0 -10l-10 10" stroke="#1a1a1a" stroke-width="2.4"/>')
        return canvas(640, 360, out)
    return run


def columns(title, x_label, y_label, data, y_low, y_high, y_step):
    def run():
        out, y_of = axes(title, x_label, y_label, y_low, y_high, y_step)
        gap = 530 / len(data)
        for i, (name, v) in enumerate(data):
            x = 75 + gap * (i + .5)
            out += [f'<rect x="{x - gap * .28:g}" y="{y_of(v):g}" width="{gap * .56:g}" height="{298 - y_of(v):g}" fill="#b7d7c6" stroke="#1a1a1a" stroke-width="1.5"/>',
                    text(x, 318, name, 13)]
        return canvas(640, 360, out)
    return run


def lab_setup():
    """The bottom half of the site's equipment picture: one set-up, numbered."""
    svg = swap('skills/planning/lab-equipment-symbols.svg', {
        1: [('Thermometer', 10, 0)], 2: [('Water', 10, 0)], 3: [('Beaker', 10, 0)], 4: [('Gauze mat', 10, 0)], 5: [('Tripod', 10, 0)], 6: [('Bunsen burner@596', 10, 0)]},
        r=11, drop=('A labelled set-up: heating water in a beaker', 'Label lines are ruled, touch the item, never cross, and have no arrowheads.'))()
    return re.sub(r'viewBox="[^"]*"( width="\d+" height="\d+")?', 'viewBox="250 400 400 265"', svg, count=1)


def dot_plots(items, low, high, step, label):
    """Pairs of dot plots on one number line. items: (letter, [(group, values), (group, values)])."""
    def run():
        out, left, right = [], 150, 690
        def x_of(v):
            return left + (v - low) / (high - low) * (right - left)
        y = 20
        for letter, groups in items:
            if letter:
                out.append(text(20, y + 30 * len(groups), letter, 20, weight=700))
            for name, values in groups:
                y += 48
                out += [rule(left, y, right, y, 1.2, '#777'), text(left - 12, y + 4, name, 14, 'end')]
                for v in sorted(set(values)):
                    for k in range(values.count(v)):  # results that are the same are stacked
                        out.append(f'<circle cx="{x_of(v):g}" cy="{y - 9 - 15 * k:g}" r="7" fill="#74c69d" stroke="#1a1a1a" stroke-width="1.4"/>')
            for k in range(round((high - low) / step) + 1):
                v = low + k * step
                out += [rule(x_of(v), y, x_of(v), y + 7), text(x_of(v), y + 23, f'{v:g}', 13)]
            y += 34
        out.append(text((left + right) / 2, y + 12, label, 14, weight=700))
        return canvas(720, y + 24, out)
    return run


def scatters(items):
    """Small scatter graphs side by side, with no numbers on the axes. items: (letter, [(x, y), ...]) from 0 to 10."""
    def run():
        out = []
        for i, (letter, data) in enumerate(items):
            x0 = 30 + i * 235
            out += [text(x0 + 95, 24, letter, 20, weight=700), rule(x0, 40, x0, 220, 2), rule(x0, 220, x0 + 190, 220, 2)]
            out += [f'<circle cx="{x0 + 8 + x * 17.5:g}" cy="{212 - y * 16.5:g}" r="5.5" fill="#2d6a4f"/>' for x, y in data]
        return canvas(235 * len(items) + 10, 235, out)
    return run


def error_bars(items, y_label, y_high, y_step):
    """Column graphs side by side with error bars. items: (letter, [(name, mean, half length of the bar), ...])."""
    def run():
        out, foot, top = [], 250, 45
        def y_of(v):
            return foot - v / y_high * (foot - top)
        for i, (letter, data) in enumerate(items):
            x0 = 70 + i * 340
            out += [text(x0 + 125, 28, letter, 20, weight=700), rule(x0, top, x0, foot, 2), rule(x0, foot, x0 + 250, foot, 2)]
            for k in range(round(y_high / y_step) + 1):
                out += [rule(x0 - 5, y_of(k * y_step), x0, y_of(k * y_step)), text(x0 - 9, y_of(k * y_step) + 5, f'{k * y_step:g}', 13, 'end')]
            out.append(text(x0 - 46, (top + foot) / 2, y_label, 13, weight=700, extra=f' transform="rotate(-90 {x0 - 46} {(top + foot) / 2:g})"'))
            for j, (name, v, e) in enumerate(data):
                x = x0 + 70 + j * 110
                out += [f'<rect x="{x - 32}" y="{y_of(v):g}" width="64" height="{foot - y_of(v):g}" fill="#b7d7c6" stroke="#1a1a1a" stroke-width="1.5"/>',
                        rule(x, y_of(v - e), x, y_of(v + e), 2.4), rule(x - 9, y_of(v - e), x + 9, y_of(v - e), 2.4),
                        rule(x - 9, y_of(v + e), x + 9, y_of(v + e), 2.4), text(x, foot + 20, name, 13)]
        return canvas(340 * len(items), 280, out)
    return run


def bell():
    """A bell curve with lines at 1 and 2 standard deviations, to label."""
    def x_of(z):
        return 330 + z * 90
    def y_of(z):
        return 230 - 180 * math.exp(-z * z / 2)
    curve = ' '.join(f'{x_of(k / 10):g},{y_of(k / 10):g}' for k in range(-34, 35))
    out = [f'<polyline points="{curve}" fill="none" stroke="#2d6a4f" stroke-width="3"/>', rule(15, 230, 645, 230, 2)]
    for z in range(-2, 3):
        out += [rule(x_of(z), 230, x_of(z), y_of(z), 1.6, dash='' if z == 0 else '5 4'),
                f'<rect x="{x_of(z) - 28:g}" y="238" width="56" height="30" rx="4" fill="#fff" stroke="#777" stroke-width="1.4"/>']
    return canvas(660, 280, out)


FIGURES = {
    'bunsen': (swap('skills/using-equipment/bunsen-burner.svg', {
        1: [('Flame', 12, 0)], 2: [('Barrel (chimney)', -12, 0)], 3: [('Air hole', 12, 0)], 4: [('Collar', 12, 4)], 5: [('Base', -12, 0)], 6: [('Gas hose', 12, 0)]},
        r=15, drop=('Parts of a Bunsen burner', 'open it for a blue flame', 'turn it to open or close the hole', 'hold it here',
                    'yellow SAFETY flame', 'easy to see; use it when not heating', 'blue', 'hot, for heating')),
        ['flame', 'barrel', 'air hole', 'collar', 'base', 'gas hose']),
    'lab-setup': (lab_setup, ['thermometer', 'water', 'beaker', 'gauze mat', 'tripod', 'Bunsen burner']),
    'darts': (swap('skills/processing/accuracy-reliability-darts.svg', {
        1: [('Accurate AND reliable', 0, 0)], 2: [('Reliable, NOT accurate', 0, 0)], 3: [('Accurate, NOT reliable', 0, 0)], 4: [('Neither', 0, 0)]},
        drop=('Accuracy and reliability: think darts',), height=305),
        ['accurate and reliable', 'reliable, not accurate', 'accurate, not reliable', 'neither']),
    # Scales to read. The answers are in the workbooks that use them.
    'cylinders': (cylinders([('A', 66, 80, 1, 10, 73), ('B', 96, 124, 2, 10, 118), ('C', 5.8, 8.2, .2, 1, 6.6)]), []),
    'thermometers': (thermometers([('A', -8, 6, 1, 5, -3), ('B', 64, 92, 2, 10, 78), ('C', 18.5, 25.5, .5, 1, 21.5)]), []),
    'rulers': (rulers([('A', 0, 6.8), ('B', 1.5, 8.2)]), []),
    'dials': (dials([('A', 5, .1, 1, 3.4, 'V'), ('B', 3, .1, .5, 1.7, 'A')]), []),
    'one-dial': (dials([('', 10, .2, 1, 6.4, 'mA')]), []),
    # Graphs. The data is made up for practice, and the workbooks say so on the cover.
    'graph-spring': (points('How far does a spring stretch?', 'Mass (g)', 'Stretch (cm)',
                            [(100, 4.1), (200, 7.9), (300, 12.1), (400, 15.9), (500, 20)], 800, 100, 32, 4, fit=(0, 0, 500, 20)), []),
    'graph-tablet': (points('How does temperature affect fizzing time?', 'Water temperature (°C)', 'Time to stop fizzing (s)',
                            [(10, 95), (20, 62), (30, 41), (40, 28), (50, 20)], 60, 10, 120, 20), []),
    'graph-bounce-outlier': (points('How high does a ball bounce?', 'Drop height (cm)', 'Bounce height (cm)',
                                    [(20, 13), (40, 25), (60, 37), (80, 30), (100, 62)], 120, 20, 80, 20), []),
    'graph-drink': (columns('EnerG drinkers win by miles!', 'Drink', 'Sprint speed (km/h)', [('EnerG', 24.3), ('Water', 24.1), ('No drink', 24.0)], 23.9, 24.4, .1), []),
    # Statistics
    'dots-three': (dot_plots([('A', [('Group 1', [4, 5, 5, 6, 7]), ('Group 2', [10, 11, 12, 12, 13])]),
                              ('B', [('Group 1', [4, 6, 7, 8, 9]), ('Group 2', [8, 10, 11, 12, 13])]),
                              ('C', [('Group 1', [4, 6, 8, 9, 11]), ('Group 2', [5, 7, 8, 10, 12])])], 3, 14, 1, 'Result'), []),
    'dots-one': (dot_plots([('', [('', [11, 12, 12, 13, 13, 13, 14, 19])])], 10, 20, 1, 'Time (s)'), []),
    'scatters': (scatters([('A', [(1, 1.4), (2, 1.8), (3, 3.6), (4, 3.7), (5, 5.4), (6, 5.7), (7, 7.5), (8, 7.6), (9, 9.4)]),
                           ('B', [(1, 6), (2, 2), (3, 8), (4, 4), (5, 5), (6, 8), (7, 2), (8, 7), (9, 4)]),
                           ('C', [(1, 9.2), (2, 7.4), (3, 7.9), (4, 5.8), (5, 5.9), (6, 3.6), (7, 3.9), (8, 1.9), (9, 1.6)])]), []),
    'error-bars': (error_bars([('Graph 1', [('No lid', 42, 3), ('Lid', 58, 3)]), ('Graph 2', [('Brand X', 48, 7), ('Brand Y', 52, 6)])],
                              'Temperature (°C)', 80, 20), []),
    'bell': (bell, []),
}
