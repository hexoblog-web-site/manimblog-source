from manim import *
import numpy as np
import sympy as sp

CN = "STLiti"

# SymPy 先解出两类约束的符号通解，逐帧只调用 lambdify 后的数值函数。
x, y, a_s, b_s, c_s, th_s = sp.symbols("x y a b c theta", positive=True)
SSS_SOL = sp.solve(
    [x**2 + y**2 - b_s**2, (x - c_s) ** 2 + y**2 - a_s**2], (x, y), dict=True
)[0]
BC_SQ = c_s**2 + b_s**2 - 2 * c_s * b_s * sp.cos(sp.rad(th_s))
SAS_SOL = sp.solve(
    [x**2 + y**2 - b_s**2, (x - c_s) ** 2 + y**2 - BC_SQ], (x, y), dict=True
)[0]
SSS_X = sp.lambdify((a_s, b_s, c_s), SSS_SOL[x], "numpy")
SSS_Y = sp.lambdify((a_s, b_s, c_s), SSS_SOL[y], "numpy")
SAS_X = sp.lambdify((b_s, c_s, th_s), SAS_SOL[x], "numpy")
SAS_Y = sp.lambdify((b_s, c_s, th_s), SAS_SOL[y], "numpy")


def cn(txt, size=22, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def sss_vertex(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return None
    return np.array([float(SSS_X(a, b, c)), float(SSS_Y(a, b, c)), 0.0])


def sas_vertex(b, c, angle_deg):
    return np.array([float(SAS_X(b, c, angle_deg)), float(SAS_Y(b, c, angle_deg)), 0.0])


class SASBoundaryAdvance(Scene):
    SCALE = 0.62
    C_LEN = 4.0
    AC = 3.4

    def make_poly(self, center, C, color):
        tri = Polygon(
            center,
            center + RIGHT * self.C_LEN * self.SCALE,
            center + C * self.SCALE,
            color=color,
            stroke_width=3,
        )
        tri.set_fill(color, opacity=0.25)
        return VGroup(tri, Dot(center + C * self.SCALE, radius=0.065, color=color))

    def construct(self):
        a_tr = ValueTracker(3.00)
        theta_tr = ValueTracker(40.0)
        lc = np.array([-1.9, -0.55, 0.0])
        rc = np.array([1.9, -0.55, 0.0])

        title = cn("约束方程的边界：边长会无解，夹角总能定形", 28).to_edge(UP, buff=0.2)
        sub = cn("左：SSS 三边约束　右：SAS 夹角约束", 20, YELLOW).next_to(title, DOWN, buff=0.08)
        sep = DashedLine(UP * 1.9 + DOWN * 0.9, DOWN * 2.1, color=GREY_B, dash_length=0.12)
        foot = cn("角度条件先用余弦定理写成方程，再交给 solve；三边条件可能根本无解", 17, YELLOW)
        foot.to_edge(DOWN, buff=0.15)

        a_num = DecimalNumber(3.00, num_decimal_places=2, font_size=20, color=YELLOW)
        th_num = DecimalNumber(40, num_decimal_places=0, font_size=20, color=YELLOW)
        a_num.add_updater(lambda m: m.set_value(a_tr.get_value()))
        th_num.add_updater(lambda m: m.set_value(theta_tr.get_value()))
        l_info = VGroup(cn("SSS: a=", 18), a_num, cn("  前提 a+b>c", 18, GREY_B)).arrange(RIGHT)
        l_info.move_to(lc + UP * 1.85)
        r_info = VGroup(cn("SAS: θ=", 18), th_num, cn("°", 18)).arrange(RIGHT)
        r_info.move_to(rc + UP * 1.85)

        no_sol = cn("无解：a+b≤c", 24, RED).move_to(lc + UP * 0.35)
        no_sol.set_opacity(0)
        no_sol.add_updater(
            lambda m: m.set_opacity(1 if a_tr.get_value() + self.AC <= self.C_LEN else 0)
        )

        left = always_redraw(
            lambda: self.make_poly(
                lc, sss_vertex(a_tr.get_value(), self.AC, self.C_LEN), BLUE
            )
            if sss_vertex(a_tr.get_value(), self.AC, self.C_LEN) is not None
            else VGroup()
        )
        right = always_redraw(
            lambda: self.make_poly(
                rc, sas_vertex(self.AC, self.C_LEN, theta_tr.get_value()), GREEN
            )
        )

        self.add(title, sub, l_info, r_info, no_sol, left, right)
        self.play(Create(sep), run_time=2.0)
        self.play(a_tr.animate.set_value(0.40), run_time=3.5)
        self.play(FadeIn(foot), run_time=1.5)
        self.play(a_tr.animate.set_value(3.00), run_time=2.0)
        self.play(theta_tr.animate.set_value(120.0), run_time=3.5)
        self.wait(1.5)
