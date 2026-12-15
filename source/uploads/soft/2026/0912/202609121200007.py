from manim import *
from sympy import factor, Poly
from sympy.abc import x

CN = "STLiti"


def cn(txt, size=24, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def read_pairs(factors):
    """逐个因式读 (首项系数 p, 常数项 q)，不依赖因式的排列顺序。"""
    pairs = []
    for item in factors:
        coeffs = Poly(item, x).all_coeffs()
        if len(coeffs) != 2:
            raise ValueError("只支持一次因式")
        pairs.append((int(coeffs[0]), int(coeffs[1])))
    return pairs


def build_blocks(pairs, x_val, naive):
    """naive=True：误把 (px+q) 当作 (x+q)；False：按真实系数拼图。"""
    (p1, q1), (p2, q2) = pairs
    if naive:
        p1 = p2 = 1
    specs = [
        (f"{p1 * p2}x^2", p1 * x_val, p2 * x_val, 0.0, 0.0, BLUE),
        (f"{q2} \\cdot {p1}x", p1 * x_val, q2, p1 * x_val, 0.0, RED),
        (f"{q1} \\cdot {p2}x", q1, p2 * x_val, 0.0, p2 * x_val, YELLOW),
        (f"{q1 * q2}", q1, q2, p1 * x_val, p2 * x_val, GREEN),
    ]
    group = VGroup()
    for label, w, h, x0, y0, color in specs:
        rect = Rectangle(width=w, height=h, color=color, stroke_width=2)
        rect.set_fill(color, opacity=0.35)
        rect.move_to([x0 + w / 2, y0 + h / 2, 0])
        tex = MathTex(label, font_size=22)
        tex.move_to(rect.get_center())
        group.add(VGroup(rect, tex))
    return group


class FactorPitfall(Scene):
    def construct(self):
        expr = 2 * x**2 + 7 * x + 3
        x_val = 1.5
        fac = factor(expr)
        pairs = read_pairs(fac.args)
        naive_area = (x_val + pairs[0][1]) * (x_val + pairs[1][1])
        true_area = float(expr.subs(x, x_val))

        title = cn("提升：非首一二次式的拼图坑", 30).to_edge(UP, buff=0.1)
        formula = MathTex(
            "2x^2 + 7x + 3 = (x + 3)(2x + 1)", font_size=30
        ).next_to(title, DOWN, buff=0.15)
        lbl_wrong = cn("错：只取常数项", 22, RED).move_to([-3.5, 1.9, 0])
        lbl_right = cn("对：逐个读系数", 22, GREEN).move_to([3.5, 1.9, 0])

        scale = 0.62
        wrong = build_blocks(pairs, x_val, naive=True)
        correct = build_blocks(pairs, x_val, naive=False)
        wrong.move_to(ORIGIN).scale(scale).shift(LEFT * 3.5 + DOWN * 0.2)
        correct.move_to(ORIGIN).scale(scale).shift(RIGHT * 3.5 + DOWN * 0.2)

        area_wrong = MathTex(
            f"S = {naive_area:g} \\neq {true_area:g}", font_size=26, color=RED
        ).move_to([-3.5, -2.2, 0])
        area_right = MathTex(
            f"S = {true_area:g} = (2x+1)(x+3)", font_size=26, color=GREEN
        ).move_to([3.5, -2.2, 0])
        warn = cn("因式顺序不固定：必须逐个因式读 (p, q)", 22, YELLOW).move_to(
            [0, -2.9, 0]
        )

        self.add(title)
        self.play(Write(formula), run_time=2)
        self.play(FadeIn(lbl_wrong), FadeIn(lbl_right), run_time=1.5)
        self.play(
            LaggedStart(*[FadeIn(item[0]) for item in wrong], lag_ratio=0.22),
            run_time=2.5,
        )
        self.play(
            LaggedStart(*[FadeIn(item[0]) for item in correct], lag_ratio=0.22),
            run_time=2.5,
        )
        self.play(Write(area_wrong), Write(area_right), run_time=2)
        self.play(Indicate(area_wrong, scale_factor=1.08), run_time=2)
        self.play(FadeIn(warn), run_time=1.5)
        self.wait(1.5)
