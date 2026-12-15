# -*- coding: utf-8 -*-
"""016-S2：验证安装——Hello Manim 最小场景真实渲染文字。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class VerifyInstall(Scene):
    """左侧最小场景源码，右侧真实 Write 出英文与中文，验证字体与渲染链路。"""

    def construct(self):
        title = VGroup(
            Text("验证安装：Hello Manim", font=CN, font_size=29, color=GREEN_B),
            Text("  最小场景", font=CN, font_size=17, color=GRAY_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # 源码只放 ASCII，避免 Consolas 写中文出白方块
        code = Code(
            code_string=(
                "from manim import *\n"
                "\n"
                "class HelloManim(Scene):\n"
                "    def construct(self):\n"
                '        t = Text("Hello Manim", font="Consolas")\n'
                "        self.play(Write(t))\n"
                "        self.wait()"
            ),
            language="python",
            add_line_numbers=False,
            background="window",
            paragraph_config={"font": MONO, "font_size": 16, "line_spacing": 0.45},
        ).scale(0.9).move_to(LEFT * 2.9 + DOWN * 0.2)
        self.play(FadeIn(code, shift=RIGHT * 0.2), run_time=0.9)

        # 右侧：模拟渲染输出窗口
        box = RoundedRectangle(
            corner_radius=0.16, height=2.6, width=5.3,
            color=TEAL, fill_color=TEAL_E, fill_opacity=0.18, stroke_width=2,
        ).move_to(RIGHT * 3.2 + DOWN * 0.15)
        head = VGroup(
            Text("OUTPUT", font=MONO, font_size=14, color=GRAY_B),
            Text("  渲染输出", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).next_to(box, UP, buff=0.18)
        self.play(FadeIn(box), FadeIn(head), run_time=0.6)

        hello = Text("Hello Manim", font=MONO, font_size=28, color=WHITE).move_to(
            box.get_center() + UP * 0.55)
        nihao = Text("你好，Manim", font=CN, font_size=25, color=BLUE_B).move_to(
            box.get_center() + DOWN * 0.5)
        self.play(Write(hello), run_time=1.3)
        self.play(FadeIn(nihao, shift=UP * 0.15), run_time=0.8)

        note = VGroup(
            Text("中文显示白方块，说明字体没找到：中文用 ", font=CN, font_size=15, color=YELLOW_B),
            Text("STLiti", font=MONO, font_size=15, color=YELLOW_B),
            Text("，代码用 ", font=CN, font_size=15, color=YELLOW_B),
            Text("Consolas", font=MONO, font_size=15, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.6)
