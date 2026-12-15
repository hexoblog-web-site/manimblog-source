from manim import *
import numpy as np
import sympy as sp

CN = "STLiti"

# 用 SymPy 解一次符号通解，再把结果 lambdify 供逐帧调用，避免每帧解方程。
x, y, a_s, b_s, c_s = sp.symbols("x y a b c", positive=True)
SOL = sp.solve(
    [x**2 + y**2 - b_s**2, (x - c_s) ** 2 + y**2 - a_s**2], (x, y), dict=True
)[0]
X_F = sp.lambdify((a_s, b_s, c_s), SOL[x], "numpy")
Y_F = sp.lambdify((a_s, b_s, c_s), SOL[y], "numpy")


def cn(txt, size=24, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def solve_vertex_C(a, b, c):
    """SSS：已知 AB=c、AC=b、BC=a，返回 SymPy 通解给出的顶点 C。"""
    if a + b <= c or a + c <= b or b + c <= a:
        return []
    return [np.array([float(X_F(a, b, c)), float(Y_F(a, b, c)), 0.0])]


class SSSCongruenceApplication(Scene):
    SCALE = 0.75
    C_LEN = 4.0

    def make_poly(self, center, a, b, color):
        pts = solve_vertex_C(a, b, self.C_LEN)
        if not pts:
            return VGroup()
        C = pts[0]
        tri = Polygon(
            center,
            center + RIGHT * self.C_LEN * self.SCALE,
            center + C * self.SCALE,
            color=color,
            stroke_width=3,
        )
        tri.set_fill(color, opacity=0.28)
        return VGroup(tri, Dot(center + C * self.SCALE, radius=0.075, color=color))

    def construct(self):
        a_tr = ValueTracker(3.00)
        b_tr = ValueTracker(3.40)
        shift_tr = ValueTracker(0.0)

        title = cn("SSS 判定：三边给定，三角形唯一确定", 30).to_edge(UP, buff=0.2)
        sub = cn("同一组边长交给 SymPy 两次求解，两个三角形应当完全重合", 19, YELLOW)
        sub.next_to(title, DOWN, buff=0.08)

        left_center = np.array([-1.9, -0.55, 0.0])
        right_center = np.array([1.9, -0.55, 0.0])
        left = always_redraw(
            lambda: self.make_poly(left_center, a_tr.get_value(), b_tr.get_value(), BLUE)
        )
        right = always_redraw(
            lambda: self.make_poly(
                right_center + LEFT * (3.8 * shift_tr.get_value()),
                a_tr.get_value(),
                b_tr.get_value(),
                GREEN,
            )
        )

        a_num = DecimalNumber(3.00, num_decimal_places=2, font_size=22, color=YELLOW)
        b_num = DecimalNumber(3.40, num_decimal_places=2, font_size=22, color=YELLOW)
        a_num.add_updater(lambda m: m.set_value(a_tr.get_value()))
        b_num.add_updater(lambda m: m.set_value(b_tr.get_value()))
        info = VGroup(cn("BC=a=", 20), a_num, cn("  AC=b=", 20), b_num).arrange(RIGHT)
        info.to_edge(DOWN, buff=0.85)
        result = cn("三边对应相等 → 由 SSS 判定全等", 23, YELLOW).to_edge(DOWN, buff=0.4)
        axis = DashedLine(
            left_center + UP * 1.6, left_center + DOWN * 0.5, color=GREY_B, dash_length=0.12
        )

        self.add(title, sub, info, left, right)
        self.play(Create(axis), run_time=2.0)
        self.play(shift_tr.animate.set_value(1.0), run_time=3.0)
        self.play(Write(result), Flash(left_center + UP * 0.5, color=YELLOW), run_time=1.5)
        self.play(shift_tr.animate.set_value(0.0), FadeOut(axis), FadeOut(result), run_time=2.0)
        self.play(a_tr.animate.set_value(3.60), b_tr.animate.set_value(2.80), run_time=3.0)
        self.play(a_tr.animate.set_value(3.00), b_tr.animate.set_value(3.40), run_time=2.0)
        self.play(Write(result), run_time=1.5)
        self.wait(1.5)
