"""Manim clips for the Stage 5 Chemistry pages (videos live in docs/videos/).

Render:  manim -qh chemistry_clips.py CrissCross AlphaDecay BetaDecay BalanceWater BalancePropane

The look matches the Stage 6 clips (animations/physics_clips.py in senior_science_website).
"""
from manim import *
import numpy as np

config.background_color = WHITE
INK, GREY = "#1f2937", "#6b7280"
BLUE_, RED_, PURPLE_, GREEN_ = "#1565c0", "#c62828", "#7b1fa2", "#2e7d32"
MathTex.set_default(color=INK)


def words(s, size=30, color=INK, weight=NORMAL):
    # Draw at double size then shrink: small Pango text comes out with uneven gaps.
    return MarkupText(s, font="Lato", font_size=size * 2, color=color, weight=weight).scale(0.5)


def tex(s, at, col=INK, size=44):
    return MathTex(s, font_size=size, color=col).move_to([*at, 0])


class Clip(Scene):
    """A question across the top, with one caption at a time under it."""

    cap = None

    def ask(self, first, second="", hold=2.0):
        q = VGroup(*[words(s, 32) for s in (first, second) if s]).arrange(RIGHT, buff=0.18, aligned_edge=UP)
        if second:
            q[1].shift((q[0][0].get_bottom()[1] - q[1][0].get_bottom()[1]) * UP)   # same baseline
        q.scale(min(1, 13.2 / q.width)).move_to([0, 3.4, 0])
        rule = Line([-6.6, 2.95, 0], [6.6, 2.95, 0], color="#d1d5db", stroke_width=2)
        self.play(FadeIn(q), Create(rule), run_time=0.8)
        self.question = q
        self.wait(hold)

    def say(self, s, hold=0.0, *anims, run_time=0.8):
        new = words(s, 34, weight=BOLD).move_to([0, 2.45, 0])
        if self.cap:
            self.play(FadeOut(self.cap), run_time=0.25)
        self.play(FadeIn(new), *anims, run_time=run_time)
        self.cap = new
        if hold:
            self.wait(hold)


class CrissCross(Clip):
    """Swap the numbers for Al3+ and O2-, then show why it works with bars of charge."""

    UNIT = 0.8                                      # width of one unit of charge

    def ion(self, symbol, number, sign, at, col, size=100):
        s = MathTex(rf"\text{{{symbol}}}", font_size=size, color=col).move_to([*at, 0])
        n = MathTex(number, font_size=size * 0.6, color=col).next_to(s, UR, 0.06).shift(0.22 * DOWN)
        p = MathTex(sign, font_size=size * 0.6, color=col).next_to(n, RIGHT, 0.06)
        return VGroup(s, n, p)

    def swap(self, a, b, y):
        """Drop the symbols down and send each number across to the other one."""
        dy = (a[0].get_y() - y) * DOWN
        fa, fb = a[0].copy().shift(dy), b[0].copy().shift(dy)
        gap = 0.5
        fa.shift((-gap / 2 - 0.35 - fa.get_right()[0]) * RIGHT)
        fb.shift((gap / 2 - fb.get_left()[0]) * RIGHT)
        size = a[1].font_size
        na = MathTex(b[1].tex_string, font_size=size, color=b[1].get_color()).next_to(fa, DR, 0.05).shift(0.28 * UP)
        nb = MathTex(a[1].tex_string, font_size=size, color=a[1].get_color()).next_to(fb, DR, 0.05).shift(0.28 * UP)
        fb.align_to(fa, UP)       # tops, because the g in Mg hangs below the line
        nb.align_to(na, DOWN)
        lines = VGroup(DashedLine(a[1].get_bottom() + 0.08 * DOWN, nb.get_top() + 0.08 * UP, color=a[1].get_color(), stroke_width=3),
                       DashedLine(b[1].get_bottom() + 0.08 * DOWN, na.get_top() + 0.08 * UP, color=b[1].get_color(), stroke_width=3)).set_opacity(0.5)
        return fa, na, fb, nb, lines

    def bar(self, n, left, y, col, label):
        """One ion drawn as a strip n units long."""
        w = n * self.UNIT
        box = Rectangle(width=w, height=0.7, color=WHITE, stroke_width=4, fill_color=col, fill_opacity=1).move_to([left + w / 2, y, 0])
        ticks = VGroup(*[Line([left + k * self.UNIT, y - 0.35, 0], [left + k * self.UNIT, y - 0.2, 0], color=WHITE, stroke_width=3)
                         for k in range(1, n)])
        return VGroup(box, ticks, MathTex(label, font_size=40, color=WHITE).move_to(box))

    def construct(self):
        self.ask("Write the formula for aluminium oxide.")

        # 1. The shortcut
        al, ox = self.ion("Al", "3", "+", (-1.8, 1.0), BLUE_), self.ion("O", "2", "-", (1.5, 1.0), RED_)
        ox.align_to(al, UP)
        self.say("Write the two ions side by side", 0, FadeIn(al), FadeIn(ox))
        self.wait(1.6)
        fa, na, fb, nb, lines = self.swap(al, ox, -1.4)
        self.say("Bring the symbols down")
        self.play(TransformFromCopy(al[0], fa), TransformFromCopy(ox[0], fb), run_time=1)
        self.wait(0.6)
        self.say("Now criss-cross: each number swaps to the other side")
        self.play(Create(lines[0]), TransformFromCopy(al[1], nb), run_time=1.5)
        self.wait(0.4)
        self.play(Create(lines[1]), TransformFromCopy(ox[1], na), run_time=1.5)
        self.wait(1)
        self.say("Leave the + and − behind", 1.4, Indicate(al[2], color=BLUE_, scale_factor=1.6), Indicate(ox[2], color=RED_, scale_factor=1.6))
        formula = VGroup(fa, na, fb, nb)
        self.say("Close it up, and that's the formula: aluminium oxide", 0, FadeOut(lines),
                 VGroup(fb, nb).animate.shift((na.get_right()[0] + 0.1 - fb.get_left()[0]) * RIGHT))
        self.wait(1.8)

        # 2. Why it works: strips of charge have to end up the same length
        self.say("Why does it work? The charges have to cancel out", 0, FadeOut(al), FadeOut(ox),
                 formula.animate.scale(0.75).move_to([0, 1.25, 0]).set_opacity(0.25))
        L, yp, ym = -2.4, -0.3, -1.4
        row1 = MathTex(r"\text{Al}^{3+}", font_size=48, color=BLUE_).move_to([L - 1.1, yp, 0])
        row2 = MathTex(r"\text{O}^{2-}", font_size=48, color=RED_).move_to([L - 1.1, ym, 0])
        self.play(FadeIn(row1), FadeIn(row2), run_time=0.5)
        pos = [self.bar(3, L + 3 * i * self.UNIT, yp, BLUE_, "+3") for i in range(2)]
        neg = [self.bar(2, L + 2 * i * self.UNIT, ym, RED_, "-2") for i in range(3)]
        xt = L + 6 * self.UNIT + 0.75
        tot = lambda s, y, col: MathTex(s, font_size=46, color=col).move_to([xt, y, 0])
        t1, t2 = tot("+3", yp, BLUE_), tot("-2", ym, RED_)
        self.play(FadeIn(pos[0], shift=0.4 * DOWN), FadeIn(t1), run_time=0.7)
        self.play(FadeIn(neg[0], shift=0.4 * UP), FadeIn(t2), run_time=0.7)
        self.say("One of each doesn't balance: +3 and −2", 1.6)

        def add(piece, old, s, y, col, shift):
            new = tot(s, y, col)
            self.play(FadeIn(piece, shift=shift), FadeOut(old), FadeIn(new), run_time=0.8)
            self.wait(0.9)
            return new
        self.say("Keep adding ions to the shorter row")
        t2 = add(neg[1], t2, "-4", ym, RED_, 0.4 * UP)
        t1 = add(pos[1], t1, "+6", yp, BLUE_, 0.4 * DOWN)
        t2 = add(neg[2], t2, "-6", ym, RED_, 0.4 * UP)
        end = DashedLine([L + 6 * self.UNIT, yp + 0.55, 0], [L + 6 * self.UNIT, ym - 0.55, 0], color=GREEN_, stroke_width=5)
        self.say("Now they match: +6 and −6 add to 0", 1.6, Create(end))
        c1 = words("2 aluminium ions and 3 oxide ions", 30, INK).move_to([0, -2.6, 0])
        self.say("That's the same answer the shortcut gave", 0, FadeIn(c1), formula.animate.set_opacity(1))
        self.play(Circumscribe(formula, color=GREEN_, buff=0.15), run_time=1.4)
        self.wait(1.8)

        # 3. The trap: simplify
        self.play(FadeOut(VGroup(formula, row1, row2, *pos, *neg, t1, t2, end, c1, self.question, self.cap)), run_time=0.6)
        self.cap = None
        self.question = words("Now try magnesium oxide.", 32).move_to([0, 3.4, 0])
        mg, ox = self.ion("Mg", "2", "+", (-1.9, 1.25), BLUE_), self.ion("O", "2", "-", (1.5, 1.25), RED_)
        ox.align_to(mg, UP)
        self.play(FadeIn(self.question), FadeIn(mg), FadeIn(ox), run_time=0.7)
        fa, na, fb, nb, lines = self.swap(mg, ox, -0.6)
        self.say("Criss-cross again", 0, TransformFromCopy(mg[0], fa), TransformFromCopy(ox[0], fb))
        self.play(Create(lines[0]), TransformFromCopy(mg[1], nb), run_time=1.3)
        self.play(Create(lines[1]), TransformFromCopy(ox[1], na), run_time=1.3)
        self.wait(1)
        self.say("Both numbers divide by 2, so simplify")
        marks = VGroup(*[Line(m.get_corner(DL) + 0.08 * DL, m.get_corner(UR) + 0.08 * UR, color="#d81b60", stroke_width=6) for m in (na, nb)])
        self.play(Create(marks), run_time=0.7)
        self.wait(0.8)
        final = VGroup(MathTex(r"\text{Mg}", font_size=100, color=BLUE_), MathTex(r"\text{O}", font_size=100, color=RED_))
        final.arrange(RIGHT, buff=0.08, aligned_edge=UP).move_to([-0.35, -2.75, 0])
        self.play(TransformFromCopy(fa, final[0]), TransformFromCopy(fb, final[1]), run_time=1)
        self.wait(1.4)
        self.say("Swap the numbers, simplify, then check the charges", 3.5)


PROTON, NEUTRON, ELECTRON = "#d32f2f", "#9ca3af", "#1565c0"


class Decay(Clip):
    """Shared parts of the two decay clips: nuclei, isotope symbols and the equation row."""

    XS = (-4.0, -2.15, 0.0, 1.9, 3.8)               # parent, arrow, daughter, plus, particle
    EY = -2.75
    HOME = np.array([-4.0, 0.75, 0])                # centre of the nucleus

    def particle(self, kind, r):
        return Circle(r, color=WHITE, stroke_width=1.2 if r < 0.1 else 3, fill_color=kind, fill_opacity=1)

    def nucleus(self, protons, neutrons, r, seed):
        """Every particle drawn, mixed at random in a round bunch."""
        n = protons + neutrons
        kinds = [PROTON] * protons + [NEUTRON] * neutrons
        np.random.default_rng(seed).shuffle(kinds)
        golden = PI * (3 - np.sqrt(5))
        return VGroup(*[self.particle(k, r).move_to(self.HOME + 1.06 * r * np.sqrt(i + 0.5)
                        * np.array([np.cos(i * golden), np.sin(i * golden), 0])) for i, k in enumerate(kinds)])

    def iso(self, top, bottom, symbol, x, col=INK):
        """Isotope symbol with the two numbers lined up on the right. The proton number is red."""
        s = MathTex(symbol, font_size=84, color=col)
        t, b = MathTex(top, font_size=46), MathTex(bottom, font_size=46, color=PROTON)
        t.next_to(s, LEFT, 0.08).align_to(s, UP).shift(0.16 * UP)
        b.next_to(s, LEFT, 0.08).align_to(s, DOWN).shift(0.16 * DOWN)
        return VGroup(s, t, b).move_to([x, self.EY, 0])

    def counts(self, protons, neutrons):
        g = VGroup(words(f"{protons} protons", 28, PROTON), words(f"{neutrons} neutrons", 28, GREY),
                   words(f"{protons + neutrons} in total", 28, INK, BOLD)).arrange(DOWN, buff=0.12)
        return g.move_to([self.HOME[0], -1.3, 0])


class AlphaDecay(Decay):
    """Uranium-238 throws out two protons and two neutrons."""

    def construct(self):
        self.ask("Uranium-238 gives off an alpha particle.", "Write the nuclear equation.")
        nuc = self.nucleus(92, 146, 0.08, 4)
        # Four neighbours on the right-hand edge become the alpha particle
        order = sorted(range(238), key=lambda i: np.linalg.norm(nuc[i].get_center() - (self.HOME + 1.6 * RIGHT)))[:1]
        order = sorted(range(238), key=lambda i: np.linalg.norm(nuc[i].get_center() - nuc[order[0]].get_center()))[:4]
        want = [PROTON, NEUTRON, PROTON, NEUTRON]
        for i, k in zip(order, want):               # swap colours so the totals stay at 92 and 146
            have = nuc[i].get_fill_color().to_hex().lower()
            if have != k:
                j = next(j for j in range(60) if nuc[j].get_fill_color().to_hex().lower() == k)
                nuc[j].set_fill(have)
                nuc[i].set_fill(k)
        four = VGroup(*[nuc[i] for i in order])
        rest = VGroup(*[m for i, m in enumerate(nuc) if i not in order])
        assert sum(m.get_fill_color().to_hex().lower() == PROTON for m in nuc) == 92

        # 1. The nucleus and what the two numbers mean
        cnt = self.counts(92, 146)
        self.say("Here are all 238 particles in the nucleus", 0, FadeIn(nuc), FadeIn(cnt))
        self.wait(1.6)
        par = self.iso("238", "92", r"\text{U}", self.XS[0])
        note_t = words("top number: total particles", 26, INK).next_to(par, RIGHT, 0.5).shift(0.32 * UP)
        note_b = words("bottom number: protons", 26, PROTON).next_to(par, RIGHT, 0.5).shift(0.32 * DOWN)
        note_b.align_to(note_t, LEFT)
        self.say("The symbol for uranium shows two of those numbers", 0, FadeIn(par), FadeIn(note_t), FadeIn(note_b))
        self.wait(2.4)

        # 2. The alpha particle leaves
        self.say("It's too big to be stable, so a small piece breaks off", 0, FadeOut(note_t), FadeOut(note_b))
        self.wait(0.5)
        target = VGroup(*[self.particle(k, 0.3) for k in want])
        for m, d in zip(target, ((-0.28, 0.28), (0.28, 0.28), (0.28, -0.28), (-0.28, -0.28))):
            m.move_to([self.XS[4] + d[0], self.HOME[1] + d[1], 0])
        self.bring_to_front(four)
        self.play(four.animate.shift(0.5 * RIGHT), run_time=0.7)
        self.play(*[Transform(a, b) for a, b in zip(four, target)], run_time=1.8, rate_func=rush_from)
        lab = VGroup(words("2 protons", 28, PROTON), words("2 neutrons", 28, GREY), words("4 in total", 28, INK, BOLD)).arrange(DOWN, buff=0.12)
        lab.move_to([self.XS[4], -1.3, 0])
        arrow = MathTex(r"\rightarrow", font_size=70).move_to([self.XS[1], self.EY, 0])
        plus = MathTex("+", font_size=60).move_to([self.XS[3], self.EY, 0])
        he = self.iso("4", "2", r"\text{He}", self.XS[4])
        ask = MathTex("?", font_size=84, color=PURPLE_).move_to([self.XS[2], self.EY, 0])
        self.say("An alpha particle is 2 protons and 2 neutrons", 0, FadeIn(lab), FadeIn(arrow), FadeIn(plus), FadeIn(he), FadeIn(ask))
        self.wait(2.2)

        # 3. Work out the new nucleus
        new = self.iso("234", "90", r"\text{Th}", self.XS[2])
        w1 = tex(r"238 - 4 = 234", (0, 1.1), INK, 48)
        w2 = tex(r"92 - 2 = 90", (0, 0.3), PROTON, 48)
        self.say("Top number: take away 4", 0, FadeOut(ask))
        self.play(Write(w1), run_time=1)
        self.play(TransformFromCopy(w1[0][-3:], new[1]), run_time=0.8)
        self.wait(0.8)
        self.say("Bottom number: take away 2")
        self.play(Write(w2), run_time=1)
        self.play(TransformFromCopy(w2[0][-2:], new[2]), run_time=0.8)
        cnt2 = self.counts(90, 144)
        self.play(FadeOut(cnt), FadeIn(cnt2), run_time=0.6)
        self.wait(1)
        self.say("Element 90 on the periodic table is thorium, Th", 0, FadeIn(new[0], scale=1.4))
        self.wait(2.2)
        self.say("Different number of protons, so it's a new element", 2.4)
        c1 = tex(r"238 = 234 + 4", (0, 1.1), INK, 48)
        c2 = tex(r"92 = 90 + 2", (0, 0.3), PROTON, 48)
        self.say("Check: the top and bottom numbers add up on both sides", 0, FadeOut(w1), FadeOut(w2), FadeIn(c1), FadeIn(c2))
        self.wait(4)


class BetaDecay(Decay):
    """In carbon-14, a neutron turns into a proton and an electron."""

    def construct(self):
        self.ask("Carbon-14 gives off a beta particle.", "Write the nuclear equation.")
        nuc = self.nucleus(6, 8, 0.3, 3)
        pick = next(i for i in (8, 13, 11, 10, 12, 9) if nuc[i].get_fill_color().to_hex().lower() == NEUTRON)
        one = nuc[pick]
        cnt = self.counts(6, 8)
        par = self.iso("14", "6", r"\text{C}", self.XS[0])
        self.say("Here is the nucleus of a carbon-14 atom", 0, FadeIn(nuc), FadeIn(cnt), FadeIn(par))
        self.wait(2)

        # 1. The neutron changes
        self.say("It has too many neutrons to be stable", 1.6)
        ring = Circle(0.36, color=PURPLE_, stroke_width=6).move_to(one)
        self.say("One neutron is about to change", 0, Create(ring))
        big_n = self.particle(NEUTRON, 0.55).move_to([-0.9, 0.9, 0])
        ln = words("neutron", 26, GREY).next_to(big_n, DOWN, 0.15)
        self.play(TransformFromCopy(one, big_n), FadeIn(ln), run_time=1)
        self.wait(1)
        self.say("It turns into a proton and an electron")
        big_p = self.particle(PROTON, 0.55).move_to(big_n)
        big_e = self.particle(ELECTRON, 0.2).move_to([0.75, 0.9, 0])
        lp, le = words("proton", 26, PROTON).move_to(ln), words("electron", 26, ELECTRON).next_to(big_e, DOWN, 0.5)
        le.align_to(lp, UP)
        start_e = big_e.copy().move_to(big_n).scale(0.3)
        self.add(start_e, big_n)
        self.play(FadeOut(big_n), FadeIn(big_p), ReplacementTransform(start_e, big_e), FadeOut(ln), FadeIn(lp), FadeIn(le),
                  one.animate.set_fill(PROTON), run_time=1.4)
        self.wait(1.8)

        # 2. The proton stays and the electron leaves
        cnt2 = self.counts(7, 7)
        self.say("The proton stays in the nucleus", 0, FadeOut(ring), FadeOut(lp),
                 big_p.animate.move_to(one).scale(0.3 / 0.55), FadeOut(cnt), FadeIn(cnt2), run_time=1.2)
        self.remove(big_p)
        self.wait(1.4)
        gone = np.array([self.XS[4], self.HOME[1], 0])
        self.say("The electron shoots out. That's the beta particle", 0, FadeOut(le))
        self.play(big_e.animate(rate_func=rush_from).move_to(gone), run_time=0.9)
        lab = words("beta particle", 28, ELECTRON).next_to(big_e, DOWN, 0.25)
        arrow = MathTex(r"\rightarrow", font_size=70).move_to([self.XS[1], self.EY, 0])
        plus = MathTex("+", font_size=60).move_to([self.XS[3], self.EY, 0])
        el = self.iso("0", "-1", r"\text{e}", self.XS[4])
        ask = MathTex("?", font_size=84, color=PURPLE_).move_to([self.XS[2], self.EY, 0])
        self.play(FadeIn(lab), FadeIn(arrow), FadeIn(plus), FadeIn(el), FadeIn(ask), run_time=0.7)
        self.wait(1.6)

        # 3. The new nucleus
        new = self.iso("14", "7", r"\text{N}", self.XS[2])
        w1 = tex(r"14 - 0 = 14", (0, 1.1), INK, 48)
        w2 = tex(r"6 + 1 = 7", (0, 0.3), PROTON, 48)
        self.say("Top number: still 14 particles, so it stays the same", 0, FadeOut(ask))
        self.play(Write(w1), run_time=1)
        self.play(TransformFromCopy(w1[0][-2:], new[1]), run_time=0.8)
        self.wait(1)
        self.say("Bottom number: one more proton, so it goes up by 1")
        self.play(Write(w2), run_time=1)
        self.play(TransformFromCopy(w2[0][-1:], new[2]), run_time=0.8)
        self.wait(1)
        self.say("Element 7 on the periodic table is nitrogen, N", 0, FadeIn(new[0], scale=1.4))
        self.wait(2)
        c1 = tex(r"14 = 14 + 0", (0, 1.1), INK, 48)
        c2 = tex(r"6 = 7 + (-1)", (0, 0.3), PROTON, 48)
        self.say("Check: the top and bottom numbers add up on both sides", 0, FadeOut(w1), FadeOut(w2), FadeIn(c1), FadeIn(c2))
        self.wait(3)
        self.say("The electron came from the nucleus, not from the shells", 3.5)


class BalanceWater(Clip):
    """H2 + O2 -> H2O: add whole molecules until the atoms match, then rearrange them."""

    H, O = BLUE_, RED_
    XH, XO, XA, XW = -4.3, -1.2, 0.95, 3.7          # columns: H2, O2, arrow, H2O
    ROWS = (0.25, -0.85)                            # first and second molecule in a column

    def atom(self, kind, at):
        col, r = (self.H, 0.25) if kind == "H" else (self.O, 0.37)
        ball = Circle(radius=r, color=WHITE, stroke_width=3, fill_color=col, fill_opacity=1)
        letter = words(kind, 24 if kind == "H" else 30, WHITE, BOLD)
        return VGroup(ball, letter).move_to([*at, 0])

    def pair(self, kind, x, y):
        d = 0.22 if kind == "H" else 0.33
        return VGroup(self.atom(kind, (x - d, y)), self.atom(kind, (x + d, y)))

    def water(self, x, y):
        hs = [self.atom("H", (x + s * 0.43, y - 0.27)) for s in (-1, 1)]
        return VGroup(*hs, self.atom("O", (x, y + 0.08)))

    def formula(self, s, x):
        return MathTex(*s, font_size=80).move_to([x, 1.45, 0])

    def number(self, x, y, n, col):
        return MathTex(str(n), font_size=54, color=col).move_to([x, y, 0])

    def recount(self, old, new, *also):
        """Swap one count for another, with a small pop so the eye finds it."""
        self.play(FadeOut(old), FadeIn(new, scale=1.6), *also, run_time=0.7)
        return new

    def construct(self):
        self.ask("Balance this equation: hydrogen and oxygen make water.")
        h2 = self.formula([r"\text{H}", "_2"], self.XH).set_color(self.H)
        o2 = self.formula([r"\text{O}", "_2"], self.XO).set_color(self.O)
        w = self.formula([r"\text{H}", "_2", r"\text{O}"], self.XW)
        w[:2].set_color(self.H)
        w[2].set_color(self.O)
        for f in (o2, w):
            f.shift((h2[0].get_bottom()[1] - f[0].get_bottom()[1]) * UP)
        plus = MathTex("+", font_size=70).move_to([(self.XH + self.XO) / 2, 1.5, 0])
        arrow = Arrow([self.XA - 0.6, 1.5, 0], [self.XA + 0.6, 1.5, 0], buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.22)
        self.say("Start with one of each molecule", 0, FadeIn(VGroup(h2, plus, o2, arrow, w)))
        y0, y1 = self.ROWS
        hh, oo, w1 = self.pair("H", self.XH, y0), self.pair("O", self.XO, y0), self.water(self.XW, y0)
        self.play(LaggedStart(*[FadeIn(m, shift=0.3 * DOWN) for m in (hh, oo, w1)], lag_ratio=0.35), run_time=1.5)
        self.wait(1.2)

        # Count the atoms on each side
        yh, yo, xl = -2.3, -3.15, (self.XH + self.XO) / 2
        self.say("Count the atoms on each side", 0,
                 Create(Line([-6.6, -1.6, 0], [6.6, -1.6, 0], color="#d1d5db", stroke_width=2)),
                 FadeIn(words("H atoms", 30, self.H).move_to([-5.6, yh, 0])), FadeIn(words("O atoms", 30, self.O).move_to([-5.6, yo, 0])))
        hl, hr = self.number(xl, yh, 2, self.H), self.number(self.XW, yh, 2, self.H)
        ol, or_ = self.number(xl, yo, 2, self.O), self.number(self.XW, yo, 1, self.O)
        sign = lambda ok, y: MathTex("=" if ok else r"\neq", font_size=54, color=GREEN_ if ok else "#d81b60").move_to([self.XA, y, 0])
        sh, so = sign(True, yh), sign(False, yo)
        self.play(Indicate(hh, color=None, scale_factor=1.15), FadeIn(hl), run_time=0.8)
        self.play(Indicate(w1[:2], color=None, scale_factor=1.15), FadeIn(hr), FadeIn(sh), run_time=0.8)
        self.wait(0.5)
        self.play(Indicate(oo, color=None, scale_factor=1.15), FadeIn(ol), run_time=0.8)
        self.play(Indicate(w1[2], color=None, scale_factor=1.15), FadeIn(or_), FadeIn(so), run_time=0.8)
        self.wait(0.6)
        self.say("Oxygen doesn't match. An atom can't just disappear", 2.0, Circumscribe(VGroup(ol, or_), color="#d81b60", buff=0.12))
        self.say("Leave the small numbers alone. They're part of the formula", 2.2, Indicate(h2[1], scale_factor=1.6), Indicate(o2[1], scale_factor=1.6),
                 Indicate(w[1], scale_factor=1.6), run_time=1.3)

        # Fix oxygen, which upsets hydrogen
        big = lambda f: MathTex("2", font_size=80, color=PURPLE_).next_to(f[0], LEFT, 0.14).align_to(f[0], DOWN)
        cw, ch = big(w), big(h2)
        w2 = self.water(self.XW, y1)
        self.say("You can add another whole molecule of water", 0, FadeIn(cw, scale=1.6), FadeIn(w2, shift=0.3 * DOWN))
        self.wait(1)
        or_ = self.recount(or_, self.number(self.XW, yo, 2, self.O), FadeOut(so))
        so = sign(True, yo)
        self.play(FadeIn(so), run_time=0.4)
        self.wait(0.6)
        self.say("But it brought 2 more hydrogens with it")
        self.play(Indicate(w2[:2], color=None, scale_factor=1.25), run_time=0.8)
        hr = self.recount(hr, self.number(self.XW, yh, 4, self.H), FadeOut(sh))
        sh = sign(False, yh)
        self.play(FadeIn(sh), run_time=0.4)
        self.wait(1.5)

        # Fix hydrogen
        hh2 = self.pair("H", self.XH, y1)
        self.say("So add another hydrogen molecule on the left", 0, FadeIn(ch, scale=1.6), FadeIn(hh2, shift=0.3 * DOWN))
        self.wait(0.8)
        hl = self.recount(hl, self.number(xl, yh, 4, self.H), FadeOut(sh))
        sh = sign(True, yh)
        self.play(FadeIn(sh), run_time=0.4)
        self.wait(0.6)
        self.say("Now both sides match, so it's balanced", 2.0, Circumscribe(VGroup(hl, hr, ol, or_), color=GREEN_, buff=0.12), run_time=1.4)

        # What the balanced equation means: the same atoms, joined up in a new way
        self.say("The reaction only rearranges the atoms", 0, w1.animate.set_opacity(0.15), w2.animate.set_opacity(0.15))
        self.wait(0.5)
        starts, ends = [*hh, *hh2, *oo], [w1[0], w1[1], w2[0], w2[1], w1[2], w2[2]]
        movers = [a.copy() for a in starts]
        self.play(*[m.animate.move_to(e.get_center()) for m, e in zip(movers, ends)],
                  *[a.animate.set_opacity(0.15) for a in starts], run_time=2.6)
        self.wait(1.8)

        eq = MathTex("2", r"\text{H}_2", r"\text{(g)}", "+", r"\text{O}_2", r"\text{(g)}", r"\rightarrow", "2", r"\text{H}_2", r"\text{O}", r"\text{(l)}", font_size=80)
        for i, c in {0: PURPLE_, 1: self.H, 2: GREY, 4: self.O, 5: GREY, 7: PURPLE_, 8: self.H, 9: self.O, 10: GREY}.items():
            eq[i].set_color(c)
        eq.move_to([0, 1.45, 0])
        self.say("Last step: add the states, gas and liquid", 0, FadeOut(VGroup(h2, plus, o2, arrow, w, cw, ch)), FadeIn(eq))
        self.wait(3.5)


class BalancePropane(Clip):
    """C3H8 + 5O2 -> 3CO2 + 4H2O: carbon first, then hydrogen, then oxygen last."""

    COL = {"C": "#374151", "H": BLUE_, "O": RED_}
    R = {"C": 0.23, "H": 0.155, "O": 0.22}
    YC, YH, YO = -2.3, -2.95, -3.6                  # rows of the atom count
    XL, XA, XR = -3.3, 0.0, 3.4

    def atom(self, kind, x, y):
        ball = Circle(self.R[kind], color=WHITE, stroke_width=2, fill_color=self.COL[kind], fill_opacity=1)
        return VGroup(ball, words(kind, 14 if kind == "H" else 20, WHITE, BOLD)).move_to([x, y, 0])

    def propane(self, x, y):
        cs = [self.atom("C", x + i * 0.56, y) for i in (-1, 0, 1)]
        hs = [self.atom("H", x + i * 0.56, y + s * 0.37) for s in (1, -1) for i in (-1, 0, 1)]
        hs += [self.atom("H", x + s * 0.93, y) for s in (-1, 1)]
        return VGroup(*hs, *cs)                     # 8 hydrogens, then 3 carbons

    def o2(self, i):
        x, y = -2.35 + (i % 2) * 1.15, 0.4 - (i // 2) * 0.75
        return VGroup(self.atom("O", x - 0.19, y), self.atom("O", x + 0.19, y))

    def co2(self, i):
        y = 0.4 - i * 0.75
        return VGroup(self.atom("O", 2.0 - 0.42, y), self.atom("O", 2.0 + 0.42, y), self.atom("C", 2.0, y))

    def water(self, i):
        x, y = 4.3 + (i % 2) * 1.35, 0.3 - (i // 2) * 0.9
        return VGroup(self.atom("H", x - 0.29, y - 0.17), self.atom("H", x + 0.29, y - 0.17), self.atom("O", x, y + 0.05))

    def number(self, x, y, n, kind):
        return MathTex(str(n), font_size=50, color=self.COL[kind]).move_to([x, y, 0])

    def sign(self, ok, y):
        return MathTex("=" if ok else r"\neq", font_size=50, color=GREEN_ if ok else "#d81b60").move_to([self.XA, y, 0])

    def recount(self, side, kind, n):
        """Swap one count, then show whether that row now matches."""
        y = {"C": self.YC, "H": self.YH, "O": self.YO}[kind]
        old, new = self.count[side, kind], self.number(self.XL if side == "l" else self.XR, y, n, kind)
        self.n[side, kind] = n
        self.count[side, kind] = new
        self.play(FadeOut(old), FadeIn(new, scale=1.6), run_time=0.7)
        ok = self.n["l", kind] == self.n["r", kind]
        mark = self.sign(ok, y)
        self.play(FadeOut(self.marks[kind]), FadeIn(mark), run_time=0.4)
        self.marks[kind] = mark

    def big(self, n, f):
        return MathTex(str(n), font_size=72, color=PURPLE_).next_to(f, LEFT, 0.12).align_to(f, DOWN).shift(0.14 * UP)

    def construct(self):
        self.ask("Balance the complete combustion of propane, C₃H₈.")

        def formula(s, x, col):
            m = MathTex(s, font_size=68, color=col)
            return m.move_to([x, 1.45, 0])
        f1 = formula(r"\text{C}_3\text{H}_8", -5.1, INK)
        f2 = formula(r"\text{O}_2", -1.75, self.COL["O"])
        f3 = formula(r"\text{CO}_2", 2.1, INK)
        f4 = formula(r"\text{H}_2\text{O}", 4.95, INK)
        plus1 = MathTex("+", font_size=60).move_to([-3.35, 1.45, 0])
        plus2 = MathTex("+", font_size=60).move_to([3.45, 1.45, 0])
        arrow = Arrow([-0.5, 1.45, 0], [0.5, 1.45, 0], buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.25)
        eqn = VGroup(f1, plus1, f2, arrow, f3, plus2, f4)
        self.say("Complete combustion makes carbon dioxide and water", 0, FadeIn(eqn))
        fuel, ox, cd, wat = self.propane(-5.1, 0.0), [self.o2(0)], [self.co2(0)], [self.water(0)]
        self.play(LaggedStart(*[FadeIn(m, shift=0.3 * DOWN) for m in (fuel, ox[0], cd[0], wat[0])], lag_ratio=0.35), run_time=1.8)
        self.wait(1.5)

        # Count the atoms
        self.say("Count the atoms on each side")
        self.play(Create(Line([-6.6, -1.85, 0], [6.6, -1.85, 0], color="#d1d5db", stroke_width=2)), run_time=0.4)
        self.n = {("l", "C"): 3, ("l", "H"): 8, ("l", "O"): 2, ("r", "C"): 1, ("r", "H"): 2, ("r", "O"): 3}
        self.count, self.marks = {}, {}
        for kind, y in (("C", self.YC), ("H", self.YH), ("O", self.YO)):
            label = words(f"{kind} atoms", 28, self.COL[kind]).move_to([-5.7, y, 0])
            for side, x in (("l", self.XL), ("r", self.XR)):
                self.count[side, kind] = self.number(x, y, self.n[side, kind], kind)
            self.marks[kind] = self.sign(self.n["l", kind] == self.n["r", kind], y)
            self.play(FadeIn(label), FadeIn(self.count["l", kind]), FadeIn(self.count["r", kind]), FadeIn(self.marks[kind]), run_time=0.7)
            self.wait(0.4)
        self.say("None of them match yet", 1.6)

        # 1. Carbon
        c3 = self.big(3, f3)
        cd += [self.co2(1), self.co2(2)]
        self.say("Carbon first. The fuel has 3, so make 3 lots of CO₂", 0, FadeIn(c3, scale=1.6),
                 *[FadeIn(m, shift=0.3 * DOWN) for m in cd[1:]])
        self.wait(0.8)
        self.recount("r", "C", 3)
        self.recount("r", "O", 7)
        self.wait(1.2)

        # 2. Hydrogen
        c4 = self.big(4, f4)
        wat += [self.water(i) for i in (1, 2, 3)]
        self.say("Hydrogen next. 8 H makes 4 waters, with 2 H in each", 0, FadeIn(c4, scale=1.6),
                 *[FadeIn(m, shift=0.3 * DOWN) for m in wat[1:]])
        self.wait(1)
        self.recount("r", "H", 8)
        self.recount("r", "O", 10)
        self.wait(1.4)

        # 3. Oxygen last
        self.say("Oxygen last: O₂ is on its own, so it upsets nothing else", 2.4)
        self.say("The right side has 10 O atoms: 6 in CO₂ and 4 in water", 0,
                 *[Indicate(m[:2], color=None, scale_factor=1.3) for m in cd])
        self.play(*[Indicate(m[2], color=None, scale_factor=1.3) for m in wat], run_time=1)
        self.wait(1.2)
        c5 = self.big(5, f2)
        ox += [self.o2(i) for i in (1, 2, 3, 4)]
        self.say("Each O₂ brings 2, so you need 10 ÷ 2 = 5 of them", 0, FadeIn(c5, scale=1.6),
                 *[FadeIn(m, shift=0.3 * DOWN) for m in ox[1:]], run_time=1.2)
        self.wait(1)
        self.recount("l", "O", 10)
        self.say("Every row matches, so it's balanced", 2.2,
                 Circumscribe(VGroup(*self.count.values()), color=GREEN_, buff=0.15), run_time=1.4)

        # The same atoms, joined up in a new way
        self.say("The same atoms, just joined up in a new way", 0,
                 *[m.animate.set_opacity(0.15) for m in cd + wat])
        starts = {"C": [*fuel[8:]], "H": [*fuel[:8]], "O": [a for m in ox for a in m]}
        ends = {"C": [m[2] for m in cd], "H": [a for m in wat for a in m[:2]],
                "O": [a for m in cd for a in m[:2]] + [m[2] for m in wat]}
        movers, moves = [], []
        for k in "CHO":
            assert len(starts[k]) == len(ends[k])
            for a, b in zip(starts[k], ends[k]):
                m = a.copy()
                movers.append(m)
                moves += [m.animate.move_to(b.get_center()), a.animate.set_opacity(0.15)]
        self.add(*movers)
        self.play(*moves, run_time=3)
        self.wait(2)

        eq = MathTex(r"\text{C}_3\text{H}_8", r"\text{(g)}", "+", "5", r"\text{O}_2", r"\text{(g)}", r"\rightarrow",
                     "3", r"\text{CO}_2", r"\text{(g)}", "+", "4", r"\text{H}_2\text{O}", r"\text{(g)}", font_size=64)
        for i in (1, 5, 9, 13):
            eq[i].set_color(GREY)
        for i in (3, 7, 11):
            eq[i].set_color(PURPLE_)
        eq[4].set_color(self.COL["O"])
        eq.move_to([0, 1.45, 0])
        self.say("Last step: add the states. The water comes off as a gas", 0, FadeOut(VGroup(eqn, c3, c4, c5)), FadeIn(eq))
        self.wait(2.5)
        self.say("Carbon, then hydrogen, then oxygen", 3.5)
