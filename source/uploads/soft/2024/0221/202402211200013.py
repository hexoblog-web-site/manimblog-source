# -*- coding: utf-8 -*-
"""040 场景3：MathTex 公式——substrings_to_isolate 拆段与逐个上色。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaIsolate(Scene):
    """实测：0.22.1 里局部上色可靠做法是 isolate 拆段后 set_color。"""

    def construct(self):
        title = VGroup(
            Text("公式排版：", font=CN, font_size=30, color=BLUE_B),
            Text("MathTex + substrings_to_isolate", font=MONO,
                 font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        lab = Text("勾股定理，把 a / b / c 拆成独立片段：", font=CN,
                   font_size=17, color=GREY_A).move_to(UP * 2.3)
        self.play(FadeIn(lab), run_time=0.4)

        # 多字符串 + isolate：每个片段独立
        f = MathTex("a", "^2", "+", "b", "^2", "=", "c", "^2",
                    font_size=52,
                    substrings_to_isolate=["a", "b", "c"])
        f.move_to(UP * 1.35)
        self.play(Write(f), run_time=1.2)

        # 找到 isolate 出来的 a/b/c 片段并逐个上色
        isolated = [i for i, s in enumerate(f.submobjects)
                    if s.get_tex_string() in ("a", "b", "c")]
        cols = [RED_B, BLUE_B, GREEN_B]
        anims = []
        for idx, col in zip(isolated, cols):
            anims.append(f.submobjects[idx].animate.set_color(col))
        if anims:
            self.play(*anims, run_time=0.8)

        note1 = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_A),
            Text("tex_to_color_map", font=MONO, font_size=15, color=YELLOW),
            Text(" 读回均为白色，未上色；", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 0.15)
        note2 = VGroup(
            Text("可靠做法：", font=CN, font_size=15, color=GREEN_B),
            Text("substrings_to_isolate", font=MONO, font_size=15, color=TEAL),
            Text(" 拆段后 ", font=CN, font_size=15, color=GREEN_B),
            Text("set_color", font=MONO, font_size=15, color=TEAL),
            Text(" 逐段上色。", font=CN, font_size=15, color=GREEN_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 0.75)
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.6)

        # tex_environment 对照
        env_lab = Text("tex_environment 默认 align*，可换 gather*：", font=CN,
                       font_size=16, color=GREY_A).move_to(DOWN * 1.6)
        e1 = VGroup(
            Text("align*:", font=MONO, font_size=15, color=BLUE_B),
            MathTex(r"a=1\\b=2", font_size=28),
        ).arrange(RIGHT, buff=0.15).move_to(LEFT * 3 + DOWN * 2.55)
        e2 = VGroup(
            Text("gather*:", font=MONO, font_size=15, color=PURPLE_B),
            MathTex(r"a=1\\b=2", font_size=28, tex_environment="gather*"),
        ).arrange(RIGHT, buff=0.15).move_to(RIGHT * 3 + DOWN * 2.55)
        self.play(FadeIn(env_lab), FadeIn(e1), FadeIn(e2), run_time=0.7)
        self.wait(2.0)
