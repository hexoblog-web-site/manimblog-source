# -*- coding: utf-8 -*-
"""011-S2：写一个最小 Scene 类并真实 Write 出 Hello 场景。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class HelloScene(Scene):
    """左侧最小场景源码，右侧模拟渲染输出，验证字体与渲染链路。"""

    def construct(self):
        title = VGroup(
            Text("最小 Scene 类", font=CN, font_size=29, color=GREEN_B),
            Text("  from manim import *", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.42).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        code = Code(
            code_string=(
                "from manim import *\n"
                "\n"
                "class HelloProject(Scene):\n"
                "    def construct(self):\n"
                '        t = Text("Hello", font="Consolas")\n'
                "        self.play(Write(t))\n"
                "        self.wait()"
            ),
            language="python",
            add_line_numbers=False,
            background="window",
            paragraph_config={"font": MONO, "font_size": 15, "line_spacing": 0.45},
        ).scale(0.92).move_to(LEFT * 3.0 + DOWN * 0.1)
        self.play(FadeIn(code, shift=RIGHT * 0.2), run_time=0.9)

        box = RoundedRectangle(
            corner_radius=0.16, height=2.8, width=5.2,
            color=TEAL, fill_color=TEAL_E, fill_opacity=0.2, stroke_width=2,
        ).move_to(RIGHT * 3.2 + DOWN * 0.1)
        head = VGroup(
            Text("OUTPUT", font=MONO, font_size=14, color=GRAY_B),
            Text("  渲染输出", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).next_to(box, UP, buff=0.18)
        self.play(FadeIn(box), FadeIn(head), run_time=0.6)

        hello = Text("Hello, Manim", font=MONO, font_size=27, color=WHITE).move_to(
            box.get_center() + UP * 0.55)
        zh = Text("你好，新项目", font=CN, font_size=24, color=BLUE_B).move_to(
            box.get_center() + DOWN * 0.5)
        self.play(Write(hello), run_time=1.3)
        self.play(FadeIn(zh, shift=UP * 0.15), run_time=0.8)

        note = VGroup(
            Text("英文用 ", font=CN, font_size=15, color=YELLOW_B),
            Text("Consolas", font=MONO, font_size=15, color=YELLOW_B),
            Text("，中文用 ", font=CN, font_size=15, color=YELLOW_B),
            Text("STLiti", font=MONO, font_size=15, color=YELLOW_B),
            Text("，混排拆 VGroup", font=CN, font_size=15, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.5)
