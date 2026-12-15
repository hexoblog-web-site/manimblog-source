from manim import *
import sympy as sp

CN = "STLiti"


def cn(txt, size=24, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def solve_meet(v_a, v_b, d0, delay):
    """A 从原点追 B：B 在 d0 处以 v_b 前进，并早出发 delay 秒。"""
    t = sp.symbols("t", real=True)
    pos_a = v_a * t
    pos_b = d0 + v_b * (t + delay)
    sol = sp.solve(sp.Eq(pos_a, pos_b), t)
    if not sol:
        return None
    tm = float(sol[0])
    return tm if tm > 0 else None


class CatchUpApplication(Scene):
    def construct(self):
        v_a, v_b, d0, delay = 5.0, 2.0, 10.0, 0.0
        meet_t = solve_meet(v_a, v_b, d0, delay)
        meet_x = v_a * meet_t

        title = cn("追及问题：列方程求相遇时间", 30).to_edge(UP, buff=0.2)
        subtitle = cn(
            "A 从原点出发 v_A=5；B 在前方 10 米 v_B=2", 20, YELLOW
        ).next_to(title, DOWN, buff=0.1)
        eq = MathTex(
            f"{v_a:g}t = {d0:g} + {v_b:g}(t + {delay:g})",
            font_size=32,
        ).to_edge(DOWN, buff=1.5)
        answer = MathTex(
            f"t = {meet_t:.2f}\\ \\mathrm{{s}},\\quad x = {meet_x:.2f}\\ \\mathrm{{m}}",
            font_size=30,
            color=YELLOW,
        ).next_to(eq, DOWN, buff=0.2)

        line = NumberLine(x_range=[0, 20, 2], length=11).shift(DOWN * 1.0)
        a = Dot(line.n2p(0) + UP * 0.32, color=BLUE, radius=0.16)
        b = Dot(line.n2p(d0 + v_b * delay) + DOWN * 0.32, color=RED, radius=0.16)
        la = cn("A", 22, BLUE).next_to(a, UP, buff=0.12)
        lb = cn("B", 22, RED).next_to(b, DOWN, buff=0.12)
        la.add_updater(lambda m: m.next_to(a, UP, buff=0.12))
        lb.add_updater(lambda m: m.next_to(b, DOWN, buff=0.12))

        clock = ValueTracker(0)
        t_num = DecimalNumber(0, num_decimal_places=2, font_size=28, color=YELLOW)
        t_num.add_updater(lambda m: m.set_value(clock.get_value()))
        t_lbl = VGroup(cn("t =", 24, YELLOW), t_num).arrange(RIGHT, buff=0.1).to_corner(UR, buff=0.4)

        self.add(title, subtitle)
        self.play(Write(eq), run_time=2)
        self.play(
            FadeIn(line), FadeIn(a), FadeIn(b), FadeIn(la), FadeIn(lb), FadeIn(t_lbl),
            run_time=2,
        )
        self.play(Write(answer), run_time=1.5)
        self.play(
            a.animate.move_to(line.n2p(meet_x) + UP * 0.32),
            b.animate.move_to(line.n2p(d0 + v_b * meet_t) + DOWN * 0.32),
            clock.animate.set_value(meet_t),
            run_time=4.5,
        )
        self.play(Flash(line.n2p(meet_x), color=YELLOW, flash_radius=0.5), run_time=1.5)
        foot = cn("位置相等 → SymPy 解 t → Manim 只负责画", 20, YELLOW).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(foot), run_time=1.5)
        self.wait(1.5)
