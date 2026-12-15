from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaColor(Scene):
    """拆分后按段着色：set_color_by_tex 与 tex_to_color_map 两种写法。"""

    def construct(self):
        title = VGroup(
            Text("公式着色：整段上色 vs 按段上色", font=CN, font_size=30, color=BLUE_B),
        ).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 第一行：整体一个颜色
        whole = MathTex(r"z=\sqrt{x^2+y^2}", color=RED, font_size=44)
        lab1 = VGroup(
            Text("整体 color=RED：", font=CN, font_size=24, color=GREY_B),
            whole,
        ).arrange(RIGHT, buff=0.8).shift(UP * 1.7)

        # 第二行：set_color_by_tex 逐段
        by_tex = MathTex("z", "=", r"\sqrt{", "x", "^2 + ", "y", "^2}", font_size=44)
        by_tex.set_color_by_tex("z", BLUE)
        by_tex.set_color_by_tex("x", GREEN)
        by_tex.set_color_by_tex("y", YELLOW)
        lab2 = VGroup(
            Text("逐段 set_color_by_tex：", font=CN, font_size=24, color=TEAL),
            by_tex,
        ).arrange(RIGHT, buff=0.6).shift(UP * 0.2)

        # 第三行：字典一次设完
        by_map = MathTex("z", "=", r"\sqrt{", "x", "^2 + ", "y", "^2}", font_size=44)
        by_map.set_color_by_tex_to_color_map({"z": BLUE, "x": GREEN, "y": YELLOW})
        lab3 = VGroup(
            Text("字典 tex_to_color_map：", font=CN, font_size=24, color=TEAL),
            by_map,
        ).arrange(RIGHT, buff=0.6).shift(DOWN * 1.3)

        for row in (lab1, lab2, lab3):
            self.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.8)
        self.wait(3.0)
