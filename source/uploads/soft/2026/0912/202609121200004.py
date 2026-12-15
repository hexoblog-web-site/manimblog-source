from manim import *
from sympy import factor, Poly, expand
from sympy.abc import x

CN = "STLiti"


def cn(txt, size=24, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def factor_linear(expr):
    """把首一二次式拆成 (x+a)(x+b)，返回因子次序无关的两个常数。"""
    fac = factor(expr)
    if not fac.is_Mul or len(fac.args) != 2:
        raise ValueError("仅支持两个一次因式相乘的二次式")
    consts = []
    for item in fac.args:
        coeffs = Poly(item, x).all_coeffs()
        if len(coeffs) != 2 or coeffs[0] != 1:
            raise ValueError("本例只处理首一二次式 (x+a)(x+b)")
        consts.append(int(coeffs[1]))
    return fac, sorted(consts)


def make_blocks(a, b, x_val):
    """面积模型四块：(x^2, bx, ax, ab)，坐标由 a、b、x_val 推出。"""
    specs = [
        ("x^2", x_val, x_val, 0.0, 0.0, BLUE),
        (f"{b} \\times x", b, x_val, x_val, 0.0, RED),
        (f"{a} \\times x", x_val, a, 0.0, x_val, YELLOW),
        (f"{a * b}", b, a, x_val, x_val, GREEN),
    ]
    group = VGroup()
    for label, w, h, x0, y0, color in specs:
        rect = Rectangle(width=w, height=h, color=color, stroke_width=2)
        rect.set_fill(color, opacity=0.35)
        rect.move_to([x0 + w / 2, y0 + h / 2, 0])
        tex = MathTex(label, font_size=28)
        tex.move_to(rect.get_center())
        group.add(VGroup(rect, tex))
    group.move_to(ORIGIN)
    return group


class AreaModelFromFactor(Scene):
    def construct(self):
        expr = x**2 + 5 * x + 6
        x_val = 1.6
        fac, (a, b) = factor_linear(expr)

        title = cn("面积模型：因式分解的拼图证明", 30).to_edge(UP, buff=0.25)
        expanded = expand(expr)
        eq = MathTex(
            f"x^2 + {int(expanded.coeff(x, 1))}x + {int(expanded.coeff(x, 0))}"
            f" = (x + {a})(x + {b})",
            font_size=34,
        ).to_edge(DOWN, buff=0.45)

        puzzle = make_blocks(a, b, x_val)
        width_arrow = DoubleArrow(
            puzzle.get_left() + DOWN * 0.2,
            puzzle.get_right() + DOWN * 0.2,
            buff=0.05,
            color=YELLOW,
            stroke_width=2,
        )
        height_arrow = DoubleArrow(
            puzzle.get_top() + LEFT * 0.2,
            puzzle.get_bottom() + LEFT * 0.2,
            buff=0.05,
            color=YELLOW,
            stroke_width=2,
        )
        width_lbl = MathTex(f"x + {b}", font_size=26).next_to(width_arrow, DOWN, buff=0.2)
        height_lbl = MathTex(f"x + {a}", font_size=26).next_to(height_arrow, LEFT, buff=0.2)

        self.add(title)
        self.play(Write(eq), run_time=2)
        self.play(
            LaggedStart(*[FadeIn(item[0]) for item in puzzle], lag_ratio=0.22),
            run_time=3,
        )
        self.play(
            LaggedStart(*[Write(item[1]) for item in puzzle], lag_ratio=0.18),
            run_time=2.5,
        )
        self.play(
            Create(width_arrow),
            Create(height_arrow),
            FadeIn(width_lbl),
            FadeIn(height_lbl),
            run_time=2,
        )
        self.play(Indicate(puzzle[3][0], scale_factor=1.05), run_time=2)
        self.wait(1.5)
