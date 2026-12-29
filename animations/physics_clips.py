"""Manim clips for the Stage 5 Physics pages (videos live in docs/videos/).

Render:  manim -qh physics_clips.py LightRefraction RearrangeSpeed FormulaTriangle SpeedFromGraph WaveEquation
    manim -qh physics_clips.py ResistanceFromGraph
"""
from manim import *
import numpy as np

from chemistry_clips import BLUE_, GREEN_, GREY, INK, PURPLE_, RED_, Clip, tex, words

config.background_color = WHITE
MathTex.set_default(color=INK)


def vec(a, b, col, width=7, tip=0.26):
    return Arrow(a, b, buff=0, color=col, stroke_width=width, tip_length=tip,
                 max_stroke_width_to_length_ratio=100, max_tip_length_to_length_ratio=1)


class LightRefraction(Clip):
    """A trolley swings as it rolls onto grass, then light does the same going into glass."""

    A1 = 45 * DEGREES
    A2 = np.arcsin(np.sin(A1) / 1.5)
    H = np.array([0.0, -0.75, 0])                   # where the middle of the line meets the edge
    W = 1.3                                         # half width along the edge

    def point(self, u, t):
        """Each point u along the edge gets there at time u sin(A1); after that it goes slower."""
        d1 = np.array([np.sin(self.A1), -np.cos(self.A1), 0])
        d2 = np.array([np.sin(self.A2), -np.cos(self.A2), 0])
        s = t - u * np.sin(self.A1)
        return self.H + u * RIGHT + (s * d1 if s < 0 else s / 1.5 * d2)

    def front(self, t, col=RED_, show=1.0):
        us = [-self.W, self.W]
        cross = t / np.sin(self.A1)
        if -self.W < cross < self.W:
            us.insert(1, cross)
        m = VMobject(color=col, stroke_width=7).set_points_as_corners([self.point(u, t) for u in us])
        fade = np.clip(min((t + 2.3) / 0.3, (3.6 - t) / 0.4), 0, 1)
        return m.set_stroke(opacity=float(fade) * show)

    def ground(self, colour, edge_colour, above, below):
        low = Rectangle(width=13.4, height=self.H[1] + 3.85, stroke_width=0, fill_color=colour, fill_opacity=1)
        low.move_to([0, (self.H[1] - 3.85) / 2, 0])
        edge = Line([-6.7, self.H[1], 0], [6.7, self.H[1], 0], color=edge_colour, stroke_width=4)
        a = words(above, 28, GREY).move_to([4.9, self.H[1] + 0.4, 0])
        b = words(below, 28, INK).move_to([-4.9, -3.3, 0])
        return VGroup(low, edge, a, b)

    def construct(self):
        self.ask("Why does light bend when it goes into glass?")

        # 1. The trolley
        yard = self.ground("#dcfce7", "#4ade80", "Footpath: fast", "Grass: slow")
        self.say("Picture a trolley rolling off a footpath onto grass", 0, FadeIn(yard))
        clock = ValueTracker(-2.0)

        def trolley():
            t = clock.get_value()
            ends = [self.point(u, t) for u in (-self.W, self.W)]
            axle = Line(*ends, color="#4b5563", stroke_width=9)
            mid = (ends[0] + ends[1]) / 2
            along = ends[1] - ends[0]
            angle = np.arctan2(along[1], along[0])
            ahead = np.array([np.sin(angle), -np.cos(angle), 0])
            basket = Rectangle(width=1.5, height=0.9, color="#4b5563", stroke_width=5, fill_color=WHITE, fill_opacity=0.9)
            basket.rotate(angle).move_to(mid - 0.55 * ahead)
            wheels = VGroup(*[RoundedRectangle(width=0.22, height=0.5, corner_radius=0.08, stroke_width=0,
                                               fill_color=c, fill_opacity=1).rotate(angle).move_to(e)
                              for e, c in zip(ends, (PURPLE_, "#d97706"))])
            return VGroup(basket, axle, wheels, vec(mid, mid + 0.85 * ahead, INK, 5, 0.2))
        cart = always_redraw(trolley)
        self.play(FadeIn(cart), run_time=0.6)
        self.play(clock.animate.set_value(-self.W * np.sin(self.A1)), run_time=1.6, rate_func=linear)
        self.say("The purple wheel reaches the grass first, and slows down")
        self.play(clock.animate.set_value(0), run_time=2.4, rate_func=linear)
        self.wait(1)
        self.say("The orange wheel is still fast, so the trolley swings around")
        self.play(clock.animate.set_value(self.W * np.sin(self.A1)), run_time=2.4, rate_func=linear)
        self.wait(1)
        self.say("Now both are slow, and it rolls on in a new direction")
        self.play(clock.animate.set_value(1.9), run_time=1.6, rate_func=linear)
        self.wait(1.2)

        # 2. Light does the same
        glass = self.ground("#dbeafe", "#60a5fa", "Air: fast", "Glass: slower")
        self.play(FadeOut(cart), FadeOut(yard), FadeIn(glass), run_time=0.8)
        clock.set_value(-2.0)
        one = always_redraw(lambda: self.front(clock.get_value()))

        def heading():
            a = self.front(clock.get_value()).point_from_proportion(0.5)
            d = np.array([np.sin(self.A1), -np.cos(self.A1), 0])
            return vec(a, a + 0.8 * d, GREY, 5, 0.18)
        go = always_redraw(heading)
        self.say("Light does the same. This line is the front of a beam", 0, FadeIn(one), FadeIn(go))
        self.wait(1.4)
        self.play(clock.animate.set_value(-self.W * np.sin(self.A1)), run_time=1.5, rate_func=linear)
        self.play(FadeOut(go), run_time=0.3)
        self.say("One side reaches the glass first, and slows down")
        self.play(clock.animate.set_value(0), run_time=2.2, rate_func=linear)
        self.wait(0.8)
        self.say("The other side is still fast, so the front swings around")
        self.play(clock.animate.set_value(1.3), run_time=2.8, rate_func=linear)
        self.wait(1.2)
        self.remove(one)
        lam = 0.65
        phase, seen = ValueTracker(0), ValueTracker(0)
        many = always_redraw(lambda: VGroup(*[
            self.front(1.3 + phase.get_value() + n * lam, RED_, 1 if n == 0 else seen.get_value())
            for n in range(-18, 4) if -2.3 < 1.3 + phase.get_value() + n * lam < 3.6]))
        self.add(many)
        self.say("Every part of the wave does this, so the whole beam bends", 0,
                 phase.animate(rate_func=linear).set_value(0.65), seen.animate.set_value(1))
        self.play(phase.animate.set_value(5.2), run_time=4.5, rate_func=linear)

        # 3. As a ray diagram, going in
        H = self.H
        d1 = np.array([np.sin(self.A1), -np.cos(self.A1), 0])
        d2 = np.array([np.sin(self.A2), -np.cos(self.A2), 0])
        self.say("As a ray. The normal is at right angles to the glass", 0, FadeOut(many))
        normal = DashedLine(H + 2.4 * UP, H + 2.85 * DOWN, color=GREY, stroke_width=3)
        nl = words("normal", 26, GREY).next_to(normal.get_start(), LEFT, 0.15).shift(0.15 * DOWN)
        r1, r2 = vec(H - 3.0 * d1, H, RED_), vec(H, H + 3.0 * d2, RED_)
        straight = DashedLine(H, H + 3.0 * d1, color=RED_, stroke_width=3).set_opacity(0.4)
        sl = words("if it didn't bend", 22, GREY).next_to(straight.get_end(), RIGHT, 0.15)
        self.play(Create(normal), FadeIn(nl), run_time=0.6)
        self.play(GrowArrow(r1), run_time=0.9)
        self.play(GrowArrow(r2), Create(straight), FadeIn(sl), run_time=1)
        arc1 = Arc(1.0, PI / 2, self.A1, arc_center=H, color=PURPLE_, stroke_width=6)
        arc2 = Arc(1.25, -PI / 2, self.A2, arc_center=H, color=PURPLE_, stroke_width=6)
        self.play(Create(arc1), Create(arc2), run_time=0.7)
        self.wait(0.8)
        self.say("Into glass it slows down, and bends towards the normal", 0,
                 Indicate(arc2, color=PURPLE_, scale_factor=1.15))
        self.wait(2.6)

        # 4. Coming out
        into = VGroup(r1, r2, straight, sl, arc1, arc2)
        self.say("Now send light the other way: out of the glass into air", 0, FadeOut(into))
        q1, q2 = vec(H + 3.0 * d2 * np.array([-1, 1, 1]), H, RED_), vec(H, H + 3.0 * d1 * np.array([1, -1, 1]), RED_)
        # from lower left in the glass, up to upper right in the air
        out = d2 * np.array([1, -1, 1])
        straight = DashedLine(H, H + 2.95 * out, color=RED_, stroke_width=3).set_opacity(0.4)
        sl = words("if it didn't bend", 22, GREY).next_to(straight.get_end(), RIGHT, 0.12)
        self.play(GrowArrow(q1), run_time=0.9)
        self.play(GrowArrow(q2), Create(straight), FadeIn(sl), run_time=1)
        arc3 = Arc(1.25, -PI / 2, -self.A2, arc_center=H, color=PURPLE_, stroke_width=6)
        arc4 = Arc(1.0, PI / 2, -self.A1, arc_center=H, color=PURPLE_, stroke_width=6)
        self.play(Create(arc3), Create(arc4), run_time=0.7)
        self.say("It speeds up, so it bends away from the normal", 0, Indicate(arc4, color=PURPLE_, scale_factor=1.15))
        self.wait(2.6)

        # 5. Straight on
        self.say("Head on, the whole front hits the glass at the same time", 0,
                 FadeOut(VGroup(q1, q2, straight, sl, arc3, arc4, normal, nl)))
        y = ValueTracker(1.6)

        def flat():
            h = y.get_value()
            yy = H[1] + h if h > 0 else H[1] + h / 1.5
            return Line([-1.3, yy, 0], [1.3, yy, 0], color=RED_, stroke_width=7)
        line = always_redraw(flat)
        self.play(FadeIn(line), run_time=0.5)
        self.play(y.animate.set_value(-3.0), run_time=4, rate_func=linear)
        self.say("So it slows down, but it doesn't turn", 2.4)
        self.play(FadeOut(line), run_time=0.4)
        a = words("Slower: bends towards the normal", 36, BLUE_, BOLD).move_to([0, 0.7, 0])
        b = words("Faster: bends away from the normal", 36, RED_, BOLD).move_to([0, -2.0, 0])
        self.say("It's all about the change of speed", 0, FadeIn(a), FadeIn(b))
        self.wait(4)


D, V, T = "#7b1fa2", BLUE_, "#2e7d32"


class RearrangeSpeed(Clip):
    """v = d/t to d = vt to t = d/v by doing the same thing to both sides."""

    def eq(self, *parts, at=(0, 0.6), size=96):
        m = MathTex(*parts, font_size=size)
        for p, s in zip(m, parts):
            for letter, col in (("v", V), ("d", D), ("t", T)):
                if s.strip() == letter:
                    p.set_color(col)
        return m.move_to([*at, 0])

    def slash(self, *ms):
        return VGroup(*[Line(m.get_corner(DL) + 0.1 * DL, m.get_corner(UR) + 0.1 * UR, color="#d81b60", stroke_width=7)
                        for m in ms])

    def swap(self, old, new, run_time=1.2):
        self.play(FadeOut(old, shift=0.2 * UP), FadeIn(new, shift=0.2 * UP), run_time=run_time)
        return new

    def frac(self, top, bottom, at, size=96):
        a, b = self.eq(top, size=size), self.eq(bottom, size=size)
        bar = Line(LEFT, RIGHT, color=INK, stroke_width=size / 20).scale(size * 0.0047)
        a.next_to(bar, UP, size * 0.0019)
        b.next_to(bar, DOWN, size * 0.0019)
        return VGroup(a, bar, b).move_to([*at, 0])

    def formula(self, subject, top, bottom, at, size=96):
        x, y = at
        k = size / 96
        return VGroup(self.eq(subject, at=(x - 1.05 * k, y), size=size), self.eq("=", at=(x - 0.25 * k, y), size=size),
                      self.frac(top, bottom, (x + 0.8 * k, y), size))

    def construct(self):
        self.ask("Rearrange the speed formula to find d, then t.")

        # Numbers first: the move is one students can check
        n1 = tex(r"3 = \frac{6}{2}", (0, 0.6), INK, 96)
        self.say("Start with numbers. This is true: 3 is 6 divided by 2", 0, FadeIn(n1))
        self.wait(1.6)
        n2 = MathTex("3", r"\times 2", "=", r"\frac{6}{2}", r"\times 2", font_size=96).move_to([0, 0.6, 0])
        n2[1].set_color(PURPLE_)
        n2[4].set_color(PURPLE_)
        self.say("Times BOTH sides by 2", 0, FadeOut(n1), FadeIn(n2))
        self.wait(1.4)
        n3 = tex(r"6 = 6", (0, 0.6), INK, 96)
        self.say("Still true: do the same to both sides and they stay equal", 0, FadeOut(n2), FadeIn(n3))
        self.wait(2.4)

        # Find d
        e1 = self.formula("v", "d", "t", (0, 0.6))
        self.say("Now the speed formula. We want d on its own", 0, FadeOut(n3), FadeIn(e1))
        self.wait(2)
        self.say("d is being divided by t. To undo that, times by t", 2.2)

        v = self.eq("v", at=(-2.4, 0.6))
        t1 = MathTex(r"\times", "t", font_size=96, color=PURPLE_).move_to([-1.35, 0.6, 0])
        is_ = self.eq("=", at=(0, 0.6))
        f = self.frac("d", "t", (1.3, 0.6))
        t2 = MathTex(r"\times", "t", font_size=96, color=PURPLE_).move_to([2.8, 0.6, 0])
        self.say("Do it to both sides", 0, FadeOut(e1), FadeIn(v), FadeIn(is_), FadeIn(f), FadeIn(t1, scale=1.5), FadeIn(t2, scale=1.5))
        self.wait(1.6)
        cut = self.slash(f[2], t2[1])
        self.say("On the right, t ÷ t is 1, so they cancel", 0, Create(cut))
        self.wait(2)
        d1 = self.eq("v", r"\times", "t", "=", "d")
        self.say("That leaves d on its own")
        self.swap(VGroup(v, t1, is_, f, t2, cut), d1)
        self.wait(1.4)
        d2 = self.eq("d", "=", "v", r"\times", "t")
        self.say("Swap the sides so d comes first", 0, TransformMatchingTex(d1, d2), run_time=1.6)
        self.wait(2)

        # Find t
        self.say("Now find t. It's being multiplied by v", 0, Indicate(d2[2], color=V, scale_factor=1.5))
        self.wait(1.6)
        self.say("To undo times, divide. Divide both sides by v", 1.6)
        left = self.frac("d", "v", (-1.9, 0.6))
        is_ = self.eq("=", at=(-0.6, 0.6))
        top = self.eq("v", r"\times", "t", at=(0, 0), size=96)
        bot = self.eq("v", at=(0, 0), size=96)
        bar = Line(LEFT * 1.1, RIGHT * 1.1, color=INK, stroke_width=5).move_to([1.2, 0.6, 0])
        top.next_to(bar, UP, 0.18)
        bot.next_to(bar, DOWN, 0.18)
        right = VGroup(top, bar, bot)
        self.play(FadeOut(d2), FadeIn(left), FadeIn(is_), FadeIn(right), run_time=1.2)
        self.wait(1.2)
        cut = self.slash(top[0], bot)
        self.say("v ÷ v is 1, so they cancel", 0, Create(cut))
        self.wait(2)
        t3 = self.formula("t", "d", "v", (0, 0.6))
        self.say("That leaves t on its own. Swap the sides")
        self.swap(VGroup(left, is_, right, cut), t3)
        self.wait(2.4)

        # Check with the worked example's numbers
        self.say("Check: a student runs 100 m in 16 s, at 6.25 m/s", 0, FadeOut(t3))

        def row(symbols, numbers, y):
            a = self.eq(*symbols, at=(-3.0, y), size=68)
            b = MathTex(numbers, font_size=60).move_to([2.6, y, 0])
            return VGroup(a, b)
        r1 = VGroup(self.formula("v", "d", "t", (-3.0, 1.15), 68),
                    MathTex(r"\frac{100}{16} = 6.25\ \text{m/s}", font_size=60).move_to([2.6, 1.15, 0]))
        r2 = row(("d", "=", "v", r"\times", "t"), r"6.25 \times 16 = 100\ \text{m}", -0.5)
        r3 = VGroup(self.formula("t", "d", "v", (-3.0, -2.15), 68),
                    MathTex(r"\frac{100}{6.25} = 16\ \text{s}", font_size=60).move_to([2.6, -2.15, 0]))
        for r in (r1, r2, r3):
            self.play(FadeIn(r), run_time=0.8)
            self.wait(1.6)
        self.say("All three agree. It's one formula, written three ways", 3)

        self.say("Forgotten one? Do the same thing to both sides", 3.5)


class FormulaTriangle(Clip):
    """Cover what you want; how the other two sit tells you to multiply or divide."""

    def construct(self):
        self.ask("How do you use the speed formula triangle?")
        X = -3.4
        at = lambda x, y: [X + x, y, 0]
        tri = Polygon(at(-2.5, -3.2), at(2.5, -3.2), at(0, 1.6), color=INK, stroke_width=5)
        half = 2.5 * (1.6 + 1.1) / 4.8                    # half width of the triangle at the middle line
        mid = Line(at(-half, -1.1), at(half, -1.1), color=INK, stroke_width=5)
        split = Line(at(0, -1.1), at(0, -3.2), color=INK, stroke_width=5)
        spot = {"d": at(0, -0.2), "v": at(-0.8, -2.2), "t": at(0.8, -2.2)}
        col = {"d": D, "v": V, "t": T}
        letter = {k: MathTex(k, font_size=110, color=col[k]).move_to(spot[k]) for k in spot}
        key = VGroup(*[words(s, 40, col[k]) for k, s in (("d", "d = distance"), ("v", "v = speed"), ("t", "t = time"))])
        key.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.4, -0.8, 0])
        self.say("Each letter has its own spot, with d on top", 0,
                 FadeIn(VGroup(tri, mid, split, *letter.values())), FadeIn(key))
        self.wait(2.4)
        self.play(FadeOut(key), run_time=0.4)

        def cover(k):
            disc = Circle(0.6, color=INK, stroke_width=3, fill_color="#fde68a", fill_opacity=1).move_to(spot[k])
            return VGroup(disc, MathTex("?", font_size=80, color=INK).move_to(spot[k]))

        def answer(subject, a, b, stacked):
            lhs = MathTex(subject, "=", font_size=110)
            lhs[0].set_color(col[subject])
            x, y = MathTex(a, font_size=110, color=col[a]), MathTex(b, font_size=110, color=col[b])
            if stacked:
                bar = Line(LEFT * 0.55, RIGHT * 0.55, color=INK, stroke_width=6)
                rhs = VGroup(x, bar, y).arrange(DOWN, buff=0.2)
            else:
                rhs = VGroup(x, MathTex(r"\times", font_size=90), y).arrange(RIGHT, buff=0.3)
            return VGroup(lhs, rhs).arrange(RIGHT, buff=0.35).move_to([3.4, -0.8, 0])

        for want, a, b, stacked, first, then in (
                ("d", "v", "t", False, "Want distance? Cover d", "v and t are side by side, so multiply them"),
                ("v", "d", "t", True, "Want speed? Cover v", "d is above t, so divide d by t"),
                ("t", "d", "v", True, "Want time? Cover t", "d is above v, so divide d by v")):
            c = cover(want)
            self.say(first, 0, FadeIn(c, scale=1.8))
            self.wait(1.2)
            ans = answer(want, a, b, stacked)
            self.say(then, 0, Indicate(letter[a], scale_factor=1.25, color=col[a]), Indicate(letter[b], scale_factor=1.25, color=col[b]))
            self.play(FadeIn(ans[0][0], ans[0][1]), TransformFromCopy(letter[a], ans[1][0]),
                      TransformFromCopy(letter[b], ans[1][-1]), FadeIn(ans[1][1]), run_time=1.2)
            self.wait(2.4)
            self.play(FadeOut(c), FadeOut(ans), run_time=0.5)

        # One go with numbers
        self.say("Try it: a car goes 120 m in 8 s. How fast is it?", 2.2)
        c = cover("v")
        self.say("We want speed, so cover v", 0, FadeIn(c, scale=1.8))
        self.wait(1)
        s1 = answer("v", "d", "t", True)
        self.say("d is above t, so divide", 0, FadeIn(s1))
        self.wait(1.6)
        s2 = MathTex("v", "=", r"\frac{120}{8}", "=", r"15\ \text{m/s}", font_size=80).move_to([3.4, -0.8, 0])
        s2[0].set_color(V)
        self.say("Put the numbers in", 0, FadeOut(s1), FadeIn(s2))
        self.wait(2.6)
        self.say("Cover what you want. The other two show you what to do", 4)


class SpeedFromGraph(Clip):
    """A triangle on a distance-time graph: rise over run, using the numbers in the page's figure."""

    X0, Y0, SX, SY = -5.6, -3.15, 0.86, 0.078       # origin, units per second, units per metre

    def pt(self, t, d):
        return np.array([self.X0 + t * self.SX, self.Y0 + d * self.SY, 0])

    def label(self, s, col=INK, size=26):
        return words(s, size, col)

    def construct(self):
        self.ask("Find the speed from this distance–time graph.")
        axes = VGroup()
        for t in range(9):
            axes.add(Line(self.pt(t, 0), self.pt(t, 60), color="#e5e7eb", stroke_width=2),
                     MathTex(str(t), font_size=28).next_to(self.pt(t, 0), DOWN, 0.1))
        for d in range(0, 61, 10):
            axes.add(Line(self.pt(0, d), self.pt(8, d), color="#e5e7eb", stroke_width=2),
                     MathTex(str(d), font_size=28).next_to(self.pt(0, d), LEFT, 0.12))
        axes.add(Line(self.pt(0, 0), self.pt(8, 0), color=INK, stroke_width=4),
                 Line(self.pt(0, 0), self.pt(0, 60), color=INK, stroke_width=4),
                 self.label("Time (s)").move_to([self.pt(7, 0)[0], self.Y0 - 0.62, 0]),
                 self.label("Distance (m)").next_to(self.pt(0, 60), RIGHT, 0.12).shift(0.1 * UP))
        line = Line(self.pt(0, 10), self.pt(8, 50), color=INK, stroke_width=7)
        self.say("The line shows how far something has gone over time", 0, FadeIn(axes))
        self.play(Create(line), run_time=2, rate_func=linear)
        self.wait(0.8)

        def dot(t, d):
            return Dot(self.pt(t, d), radius=0.11, color=PURPLE_)
        a, b = dot(2, 20), dot(7, 45)
        la = self.label("(2 s, 20 m)", PURPLE_).next_to(a, UL, 0.08).shift(0.2 * RIGHT + 0.05 * UP)
        lb = self.label("(7 s, 45 m)", PURPLE_).next_to(b, UL, 0.08)
        self.say("Pick two points that are far apart, and easy to read", 0, FadeIn(a, scale=2), FadeIn(la))
        self.play(FadeIn(b, scale=2), FadeIn(lb), run_time=0.8)
        self.wait(1.6)

        corner = self.pt(7, 20)
        run = Line(self.pt(2, 20), corner, color=T, stroke_width=9)
        rise = Line(corner, self.pt(7, 45), color=D, stroke_width=9)
        x = 4.3
        self.say("Go across first. That's the run: the change in time", 0, Create(run))
        run_l = self.label("run = 5 s", T, 30).next_to(run, DOWN, 0.1)
        w_run = MathTex(r"\text{run} = 7 - 2 = 5\ \text{s}", font_size=48, color=T).move_to([x, 0.9, 0])
        self.play(FadeIn(run_l), Write(w_run), run_time=1.2)
        self.wait(1.6)
        self.say("Then go up. That's the rise: the change in distance", 0, Create(rise))
        rise_l = self.label("rise = 25 m", D, 30).next_to(rise, RIGHT, 0.12)
        w_rise = MathTex(r"\text{rise} = 45 - 20 = 25\ \text{m}", font_size=48, color=D).move_to([x, 0.0, 0])
        self.play(FadeIn(rise_l), Write(w_rise), run_time=1.2)
        self.wait(1.8)

        self.say("Speed is rise ÷ run: metres divided by seconds")
        f1 = MathTex(r"\text{speed} = \frac{\text{rise}}{\text{run}}", font_size=52).move_to([x, -1.3, 0])
        self.play(Write(f1), run_time=1.2)
        self.wait(1.2)
        f2 = MathTex(r"= \frac{25\ \text{m}}{5\ \text{s}} = 5\ \text{m/s}", font_size=52).move_to([x, -2.7, 0])
        self.play(Write(f2), run_time=1.5)
        self.wait(2)

        # What 5 m/s means: one small step for each second
        steps = VGroup(*[VMobject(color=RED_, stroke_width=5).set_points_as_corners(
            [self.pt(t, 10 + 5 * t), self.pt(t + 1, 10 + 5 * t), self.pt(t + 1, 15 + 5 * t)]) for t in range(2, 7)])
        self.say("5 m/s means: every 1 s across, it goes 5 m up", 0, FadeOut(run_l), FadeOut(rise_l))
        for st in steps:
            self.play(Create(st), run_time=0.7)
        self.wait(2)

        # The trap
        self.play(FadeOut(steps), FadeOut(VGroup(w_run, w_rise, f1, f2)), FadeOut(run), FadeOut(rise), run_time=0.6)
        drop = VGroup(DashedLine(self.pt(7, 0), self.pt(7, 45), color="#d81b60", stroke_width=4),
                      DashedLine(self.pt(0, 45), self.pt(7, 45), color="#d81b60", stroke_width=4))
        wrong = MathTex(r"\frac{45}{7} \approx 6.4", font_size=60, color="#d81b60").move_to([x, -0.3, 0])
        self.say("The trap: just dividing one point's numbers, 45 ÷ 7", 0, FadeOut(a), FadeOut(la), Create(drop), Write(wrong))
        self.wait(2.2)
        cross = Line(wrong.get_corner(DL), wrong.get_corner(UR), color="#d81b60", stroke_width=7)
        start = Circle(0.25, color="#d81b60", stroke_width=6).move_to(self.pt(0, 10))
        self.say("Wrong, because this line starts at 10 m, not at 0", 0, Create(cross), Create(start))
        self.wait(2.6)
        right = MathTex(r"\frac{45 - 20}{7 - 2} = 5\ \text{m/s}", font_size=56, color=GREEN_).move_to([x, -2.0, 0])
        self.say("So always use the changes between two points", 0, FadeOut(drop), FadeOut(start), FadeIn(a), FadeIn(la),
                 Create(run), Create(rise), Write(right))
        self.wait(4)


class WaveEquation(Clip):
    """A 100 MHz radio wave: change the units first, then rearrange v = f x wavelength."""

    def construct(self):
        self.ask("A radio station broadcasts at 100 MHz.", "What is its wavelength?")
        F, L, S = "#2e7d32", PURPLE_, BLUE_

        def colour(m, *pairs):
            for i, c in pairs:
                m[i].set_color(c)
            return m

        def row(label, *parts, y, col=INK, size=52):
            a = words(label, 32, GREY).move_to([-4.6, y, 0])
            b = MathTex(*parts, font_size=size, color=col).move_to([1.0, y, 0])
            return a, b

        # 1. What we know
        kf = row("frequency", "f", "=", r"100\ \text{MHz}", y=1.2, col=F)
        kv = row("wave speed", "v", "=", r"300\,000\,000\ \text{m/s}", y=0.1, col=S)
        kl = row("wavelength", r"\lambda", "=", "?", y=-1.0, col=L)
        self.say("Write down what you know", 0, FadeIn(VGroup(*kf)))
        self.wait(1)
        self.say("Radio waves travel at the speed of light", 0, FadeIn(VGroup(*kv)))
        self.wait(1.8)
        self.say("We want the wavelength", 0, FadeIn(VGroup(*kl)))
        self.wait(1.6)

        # 2. Units first
        self.say("Stop: MHz isn't Hz. Change the units first", 0,
                 Indicate(kf[1][2], color="#d81b60", scale_factor=1.3))
        self.wait(1.6)
        m1 = MathTex(r"1\ \text{MHz} = 1\,000\,000\ \text{Hz}", font_size=48).move_to([1.0, -2.3, 0])
        self.say("M means mega: a million", 0, Write(m1))
        self.wait(1.6)
        m2 = MathTex(r"100 \times 1\,000\,000 = 100\,000\,000\ \text{Hz}", font_size=48).move_to([1.0, -3.3, 0])
        self.say("So 100 MHz is 100 million waves every second", 0, Write(m2))
        self.wait(2)
        new_f = MathTex("f", "=", r"100\,000\,000\ \text{Hz}", font_size=52, color=F).move_to(kf[1])
        self.play(FadeOut(kf[1]), TransformFromCopy(m2[0][-11:], new_f[2]), FadeIn(new_f[0], new_f[1]), run_time=1.2)
        self.wait(1)
        self.play(FadeOut(VGroup(m1, m2, *kf[:1], new_f, *kv, *kl)), run_time=0.6)

        # 3. Rearrange
        e1 = colour(MathTex("v", "=", "f", r"\times", r"\lambda", font_size=96), (0, S), (2, F), (4, L)).move_to([0, 0.4, 0])
        self.say("The wave equation: speed = frequency × wavelength", 0, FadeIn(e1))
        self.wait(2)
        e2 = colour(MathTex(r"\frac{v}{f}", "=", r"\lambda", font_size=96), (2, L)).move_to([0, 0.4, 0])
        e2[0][0].set_color(S)
        e2[0][2].set_color(F)
        self.say("We want λ on its own, so divide both sides by f")
        self.play(FadeOut(e1, shift=0.2 * UP), FadeIn(e2, shift=0.2 * UP), run_time=1.2)
        self.wait(1.6)
        e3 = colour(MathTex(r"\lambda", "=", r"\frac{v}{f}", font_size=96), (0, L)).move_to([0, 0.4, 0])
        e3[2][0].set_color(S)
        e3[2][2].set_color(F)
        self.say("Swap the sides so λ comes first", 0, TransformMatchingTex(e2, e3), run_time=1.4)
        self.wait(1.4)

        # 4. Numbers, cancelling the zeros
        top, bot = r"300\,000\,000", r"100\,000\,000"
        lam = MathTex(r"\lambda", "=", font_size=80, color=L)
        a, b = MathTex(top, font_size=72, color=S), MathTex(bot, font_size=72, color=F)
        frac = VGroup(a, Line(LEFT * 2.0, RIGHT * 2.0, color=INK, stroke_width=5), b).arrange(DOWN, buff=0.2)
        e4 = VGroup(lam, frac).arrange(RIGHT, buff=0.35).move_to([-1.2, 0.3, 0])
        self.say("Now put the numbers in", 0, FadeOut(e3), FadeIn(e4))
        self.wait(1.6)

        def zeros(m):                                    # the last eight digits are all zeros
            return [Line(d.get_corner(DL), d.get_corner(UR), color="#d81b60", stroke_width=5) for d in m[0][-8:]]
        cuts = VGroup(*zeros(a), *zeros(b))
        self.say("Cross out the same number of zeros, top and bottom", 0, Create(cuts), run_time=2)
        self.wait(1.4)
        ans = MathTex("=", r"\frac{3}{1}", "=", r"3\ \text{m}", font_size=80).next_to(e4, RIGHT, 0.4)
        ans[3].set_color(L)
        self.say("That leaves 3 ÷ 1", 0, Write(ans))
        self.wait(2)

        # 5. Check
        check = MathTex(r"100\,000\,000 \times 3 = 300\,000\,000\ \text{m/s}\ \checkmark", font_size=48, color=GREEN_)
        check.move_to([0, -2.2, 0])
        self.say("Check: 100 million waves, each 3 m long, every second", 0, Write(check))
        self.wait(2.8)
        miss = MathTex(r"\frac{300\,000\,000}{100} = 3\,000\,000\ \text{m}", font_size=48, color="#d81b60").move_to([0, -3.35, 0])
        self.say("Skip the units step and you get 3000 km. Way too long!", 0, FadeIn(miss))
        self.wait(2.6)
        self.say("Change to Hz first, then use the equation", 3.5, FadeOut(miss))


class ResistanceFromGraph(Clip):
    """Gradient of the current-voltage graph on the page, then why resistance is 1 over it."""

    X0, Y0, SX, SY = -5.6, -3.15, 0.46, 6.4           # origin, units per volt, units per amp

    def pt(self, v, i):
        return np.array([self.X0 + v * self.SX, self.Y0 + i * self.SY, 0])

    def construct(self):
        self.ask("Find the resistance from this current–voltage graph.")
        axes = VGroup()
        for v in range(0, 13, 2):
            axes.add(Line(self.pt(v, 0), self.pt(v, 0.7), color="#e5e7eb", stroke_width=2),
                     MathTex(str(v), font_size=28).next_to(self.pt(v, 0), DOWN, 0.1))
        for k in range(8):
            axes.add(Line(self.pt(0, k / 10), self.pt(12, k / 10), color="#e5e7eb", stroke_width=2),
                     MathTex(f"{k / 10:g}", font_size=28).next_to(self.pt(0, k / 10), LEFT, 0.12))
        axes.add(Line(self.pt(0, 0), self.pt(12, 0), color=INK, stroke_width=4),
                 Line(self.pt(0, 0), self.pt(0, 0.7), color=INK, stroke_width=4),
                 words("Voltage (V)", 26).move_to([self.pt(10, 0)[0], self.Y0 - 0.62, 0]),
                 words("Current (A)", 26).next_to(self.pt(0, 0.7), RIGHT, 0.12).shift(0.1 * UP))
        line = Line(self.pt(0, 0), self.pt(12, 0.6), color=INK, stroke_width=7)
        self.say("More voltage pushes more current through the resistor", 0, FadeIn(axes))
        self.play(Create(line), run_time=2, rate_func=linear)
        self.wait(1)

        dots = VGroup(Dot(self.pt(0, 0), radius=0.11, color=PURPLE_), Dot(self.pt(12, 0.6), radius=0.11, color=PURPLE_))
        lab = words("(12 V, 0.6 A)", 26, PURPLE_).next_to(dots[1], UL, 0.08)
        self.say("Pick two points far apart: (0, 0) and (12 V, 0.6 A)", 0, FadeIn(dots, scale=2), FadeIn(lab))
        self.wait(1.6)

        run = Line(self.pt(0, 0), self.pt(12, 0), color=V, stroke_width=9)
        rise = Line(self.pt(12, 0), self.pt(12, 0.6), color=RED_, stroke_width=9)
        x = 3.9
        run_l = words("run = 12 V", 30, V).next_to(run, UP, 0.15).shift(0.8 * RIGHT)
        rise_l = words("rise = 0.6 A", 30, RED_).next_to(rise, RIGHT, 0.12)
        self.say("Draw the triangle: across is the run, up is the rise", 0, Create(run), FadeIn(run_l))
        self.play(Create(rise), FadeIn(rise_l), run_time=1)
        self.wait(1.4)
        g = MathTex(r"\text{gradient} = \frac{0.6}{12} = 0.05", font_size=52).move_to([x + 0.3, 0.9, 0])
        self.say("Gradient is rise ÷ run", 0, Write(g))
        self.wait(2)

        # What the gradient means: a small step for every volt
        def steps(slope, col):
            return VGroup(*[VMobject(color=col, stroke_width=5).set_points_as_corners(
                [self.pt(k, k * slope), self.pt(k + 2, k * slope), self.pt(k + 2, (k + 2) * slope)]) for k in range(0, 12, 2)])
        st = steps(0.05, PURPLE_)
        self.say("It means each extra volt gives 0.05 A more current", 0, FadeOut(run_l))
        self.play(LaggedStart(*[Create(m) for m in st], lag_ratio=0.8), run_time=3)
        self.wait(2)

        # Resistance is the other way up
        d1 = MathTex(r"\text{gradient} = \frac{\text{current}}{\text{voltage}}", font_size=48).move_to([x + 0.3, 0.9, 0])
        d2 = MathTex(r"R = \frac{\text{voltage}}{\text{current}}", font_size=48, color=GREEN_).move_to([x + 0.3, -0.6, 0])
        self.say("Gradient is current ÷ voltage", 0, FadeOut(st), FadeOut(g), FadeIn(d1))
        self.wait(1.4)
        self.say("Resistance is voltage ÷ current: the same, upside down", 0, TransformFromCopy(d1, d2), run_time=1.6)
        self.wait(2)
        r = MathTex(r"R = \frac{1}{0.05} = 20\ \Omega", font_size=56, color=GREEN_).move_to([x + 0.3, -2.3, 0])
        self.say("So resistance = 1 ÷ gradient", 0, Write(r))
        self.wait(2.4)
        chk = MathTex(r"\frac{12\ \text{V}}{0.6\ \text{A}} = 20\ \Omega\ \checkmark", font_size=52, color=GREEN_).move_to([x + 0.3, -1.9, 0])
        self.say("Check with one point: 12 V ÷ 0.6 A", 0, FadeOut(d1), FadeOut(d2), r.animate.move_to([x + 0.3, 0.2, 0]))
        self.play(Write(chk), run_time=1.2)
        self.wait(2.6)

        # Steeper means less resistance
        steep = Line(self.pt(0, 0), self.pt(6, 0.6), color=RED_, stroke_width=7)
        sl = words("5 Ω", 30, RED_).next_to(steep.get_end(), UP, 0.1)
        wl = words("20 Ω", 30, INK).next_to(self.pt(12, 0.6), RIGHT, 0.2)
        self.play(FadeOut(VGroup(run, rise, rise_l, lab, dots, chk, r)), FadeIn(wl), run_time=0.6)
        self.say("A steeper line has more current for each volt", 0, Create(steep), FadeIn(sl))
        self.wait(1.6)
        note = VGroup(words("steeper line", 36, RED_, BOLD), words("= less resistance", 36, RED_, BOLD)).arrange(DOWN).move_to([x + 0.3, -0.8, 0])
        self.say("So it has less resistance", 0, FadeIn(note))
        self.wait(3.5)
