from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaOpacity(Scene):
    """透明度与排序：set_opacity_by_tex 给各段不同透明度，sort 改变显示顺序。"""

    def construct(self):
        title = VGroup(
            Text("透明度与排序", font=CN, font_size=34, color=BLUE_B),
            Text("  set_opacity / sort", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 上：不同透明度 + 颜色
        top = MathTex("z", "=", r"\sqrt{", "x", "^2 + ", "y", "^2}", font_size=44).shift(UP * 1.6)
        top.set_color_by_tex_to_color_map({"z": BLUE, "x": GREEN, "y": YELLOW})
        top.set_opacity_by_tex("x", 0.4)
        top.set_opacity_by_tex("y", 0.4)
        top.set_opacity_by_tex("z", 0.6)
        t_lab = VGroup(
            Text("不同透明度：", font=CN, font_size=22, color=TEAL),
            Text("x,y=0.4  z=0.6", font=MONO, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.2).next_to(top, DOWN, buff=0.25)
        self.play(FadeIn(top), FadeIn(t_lab), run_time=0.9)

        # 下：排序前后
        before = MathTex("c", ">", "a", ">", "b", font_size=46)
        after = MathTex("c", ">", "a", ">", "b", font_size=46)
        after.sort(submob_func=lambda m: m.tex_string).arrange(RIGHT, buff=0.18)
        b_row = VGroup(Text("排序前：", font=CN, font_size=24, color=GREY_B), before).arrange(RIGHT, buff=0.7)
        a_row = VGroup(Text("排序后：", font=CN, font_size=24, color=BLUE), after).arrange(RIGHT, buff=0.7)
        VGroup(b_row, a_row).arrange(DOWN, buff=0.7).shift(DOWN * 1.0)
        self.play(FadeIn(b_row), run_time=0.7)
        self.play(
            FadeIn(a_row[0]),
            LaggedStart(*[FadeIn(p) for p in after], lag_ratio=0.25),
            run_time=1.5,
        )
        tip = Text("按 tex_string 排序后，再 arrange 重新排版", font=CN,
                   font_size=18, color=GREY_B).move_to(DOWN * 3.45)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.2)
