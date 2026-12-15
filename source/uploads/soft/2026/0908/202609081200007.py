from manim import *
import sympy as sp

CN = "STLiti"


def cn(txt, size=22, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def meet_time(v_a, v_b, d0):
    """解 v_a*t = d0 + v_b*t，返回 Solve 的实数解（可能是负数）。"""
    t = sp.symbols("t", real=True)
    sol = sp.solve(sp.Eq(v_a * t, d0 + v_b * t), t)
    return float(sol[0]) if sol else None


class CatchUpBoundary(Scene):
    def construct(self):
        title = cn("提升：solve 给出负解时，追不上要判无效", 28).to_edge(UP, buff=0.2)
        d0 = 10.0
        horizon = 10.0 / 3.0

        panels = []
        for cx, v_a, v_b, name, color in [
            (-3.4, 5.0, 2.0, "能追上", GREEN),
            (3.4, 2.0, 3.0, "追不上", RED),
        ]:
            t_sol = meet_time(v_a, v_b, d0)
            valid = t_sol is not None and t_sol > 0
            panel_title = cn(
                f"{name}  v_A={v_a:g}, v_B={v_b:g}", 20, color
            ).move_to([cx, 2.25, 0])
            eq = MathTex(
                f"{v_a:g}t = {d0:g} + {v_b:g}t", font_size=24
            ).move_to([cx, 1.55, 0])
            line = NumberLine(x_range=[0, 30, 5], length=5.2).move_to([cx, -0.35, 0])
            a = Dot(line.n2p(0) + UP * 0.22, color=BLUE, radius=0.12)
            b = Dot(line.n2p(d0) + DOWN * 0.22, color=RED, radius=0.12)
            la = cn("A", 18, BLUE).next_to(a, UP, buff=0.06)
            lb = cn("B", 18, RED).next_to(b, DOWN, buff=0.06)
            la.add_updater(lambda m, a=a: m.next_to(a, UP, buff=0.06))
            lb.add_updater(lambda m, b=b: m.next_to(b, DOWN, buff=0.06))
            sign = ">" if valid else "<"
            res = MathTex(
                f"t = {t_sol:.2f} {sign} 0", font_size=26, color=color
            ).move_to([cx, -1.55, 0])
            panels.append((cx, v_a, v_b, line, a, b, la, lb, panel_title, eq, res, valid, t_sol))

        self.add(title)
        self.play(
            LaggedStart(*[FadeIn(p[8]) for p in panels], lag_ratio=0.3),
            run_time=1.5,
        )
        self.play(*[Write(p[9]) for p in panels], run_time=2)
        self.play(
            *[FadeIn(mob) for p in panels for mob in (p[3], p[4], p[5], p[6], p[7])],
            run_time=2,
        )
        self.play(*[Write(p[10]) for p in panels], run_time=2)
        self.play(
            *[
                a.animate.move_to(line.n2p(v_a * horizon) + UP * 0.22)
                for _, v_a, _, line, a, *_ in panels
            ],
            *[
                b.animate.move_to(line.n2p(d0 + v_b * horizon) + DOWN * 0.22)
                for _, _, v_b, line, _, b, *_ in panels
            ],
            run_time=4.5,
        )
        good = panels[0]
        self.play(
            Flash(good[3].n2p(good[11] * good[1]), color=GREEN, flash_radius=0.4),
            Indicate(good[10], scale_factor=1.08),
            run_time=2,
        )
        warn = cn("负解表示相遇发生在过去：判为无效，不要把动画倒放", 20, YELLOW).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(warn), run_time=1.5)
        self.wait(1.5)
