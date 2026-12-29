"""Manim clips for the Stage 5 Biology pages (videos live in docs/videos/).

Render:  manim -qh --fps 30 biology_clips.py PunnettSquare
"""
from manim import *
import numpy as np

from chemistry_clips import GREEN_, GREY, INK, PURPLE_, Clip, words

config.background_color = WHITE
MathTex.set_default(color=INK)

# One colour per parent, so each letter can be followed back to where it came from
TOP, SIDE = "#1565c0", "#b45309"


def letter(s, col, size=80):
    return words(s, int(size * 0.62), col, BOLD)


def flower(at, white, r=0.2):
    fill = WHITE if white else "#8e44ad"
    petals = VGroup(*[Circle(r * 0.62, color="#5b2c6f", stroke_width=2, fill_color=fill, fill_opacity=1)
                      .shift(r * np.array([np.cos(a), np.sin(a), 0])) for a in np.arange(5) * TAU / 5 + PI / 2])
    return VGroup(petals, Dot(radius=r * 0.45, color="#f1c40f")).move_to([*at, 0])


class PunnettSquare(Clip):
    """Pp x Pp: letters slide into the boxes, then the boxes are counted."""

    XS, YS = (-3.0, -1.0), (-0.95, -2.65)           # box centres

    def construct(self):
        self.ask("Two purple pea plants, both Pp, are crossed.", "What fraction will be white?")

        def parent(x, col, name):
            p = VGroup(letter("P", col, 100), letter("p", col, 100)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
            p.move_to([x, -0.5, 0])
            return flower((x, 0.85), False, 0.45), p, words(name, 30, col).move_to([x, -1.7, 0])
        f1, p1, n1 = parent(-3.0, TOP, "parent 1")
        f2, p2, n2 = parent(3.0, SIDE, "parent 2")
        self.say("Each parent has two alleles: P is purple, p is white", 0, FadeIn(VGroup(f1, p1, n1, f2, p2, n2)))
        self.wait(2.4)
        self.say("A seed gets just ONE from each parent, like a coin flip")
        for p in (p1, p2):
            self.play(p[0].animate.shift(0.3 * LEFT), p[1].animate.shift(0.3 * RIGHT), run_time=0.8)
        self.wait(1.4)

        # The grid
        grid = VGroup(*[Rectangle(width=2.0, height=1.7, color=INK, stroke_width=4).move_to([x, y, 0])
                        for y in self.YS for x in self.XS])
        tops = [letter("P", TOP), letter("p", TOP)]
        sides = [letter("P", SIDE), letter("p", SIDE)]
        for m, x in zip(tops, self.XS):
            m.move_to([x, 0.35, 0])
        for m, y in zip(sides, self.YS):
            m.move_to([-4.6, y, 0])
        self.say("Parent 1's two choices go along the top", 0, FadeOut(VGroup(f1, f2, n2)), n1.animate.move_to([-2.0, 1.25, 0]).scale(0.9),
                 *[Transform(a, b) for a, b in zip(p1, tops)], FadeIn(grid), run_time=1.4)
        self.wait(0.8)
        side_name = words("parent 2", 27, SIDE).move_to([-5.8, (self.YS[0] + self.YS[1]) / 2, 0])
        self.say("Parent 2's two choices go down the side", 0, FadeIn(side_name),
                 *[Transform(a, b) for a, b in zip(p2, sides)], run_time=1.4)
        self.wait(1.4)

        # Fill the boxes
        boxes = []
        captions = ("Fill each box: one letter from the top, one from the side", "Write the capital letter first", "", "")
        for i, (row, col) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
            x, y = self.XS[col], self.YS[row]
            pairs = [(p1[col], "Pp"[col], TOP), (p2[row], "Pp"[row], SIDE)]
            pairs.sort(key=lambda q: q[1].islower())              # capital first; the top letter first on a tie
            ends = [letter(s, c, 90) for _, s, c in pairs]
            VGroup(*ends).arrange(RIGHT, buff=0.12, aligned_edge=DOWN).move_to([x, y + 0.3, 0])
            movers = [src.copy() for src, _, _ in pairs]
            if captions[i]:
                self.say(captions[i])
            self.play(*[Transform(m, e) for m, e in zip(movers, ends)], run_time=1.5 if i < 2 else 1.1)
            boxes.append((VGroup(*movers), "".join(s for _, s, _ in pairs), grid[i]))
            self.wait(1.2 if i < 2 else 0.5)
        self.wait(1)

        # Genotype to phenotype
        self.say("One P is enough to make the flower purple")
        for pair, g, box in boxes:
            white = g == "pp"
            fl = flower((box.get_x(), box.get_y() - 0.45), white, 0.26)
            self.play(FadeIn(fl, scale=1.6), box.animate.set_fill("#fef3c7" if white else "#e8daef", opacity=0.6), run_time=0.6)
            self.bring_to_front(pair, fl)
            self.wait(0.3)
        self.wait(1.4)

        # Count
        x = 3.6
        head = words("Count the boxes", 34, INK, BOLD).move_to([x, 0.6, 0])
        rows = [("1 PP: purple", INK), ("2 Pp: purple", INK), ("1 pp: white", INK)]
        lines = [words(s, 34, c).move_to([x, -0.2 - 0.6 * i, 0]) for i, (s, c) in enumerate(rows)]
        self.say("Now count what's in the four boxes", 0, FadeIn(head))
        for line, which in zip(lines, ((0,), (1, 2), (3,))):
            self.play(FadeIn(line), *[Indicate(boxes[k][0], color=None, scale_factor=1.25) for k in which], run_time=1)
            self.wait(0.8)
        ratio = words("3 purple : 1 white", 38, PURPLE_, BOLD).move_to([x, -2.25, 0])
        self.say("Three boxes are purple for every one that is white", 0, FadeIn(ratio))
        self.wait(2)
        ans = MathTex(r"\frac{1}{4} = 25\%\ \text{white}", font_size=56, color=GREEN_).move_to([x, -3.3, 0])
        self.say("1 box in 4 is white", 0, FadeIn(ans, scale=1.3), Circumscribe(boxes[3][2], color=GREEN_, buff=0.05))
        self.wait(2.6)
        self.say("It's the chance for each seed, not a promise about four", 4)
