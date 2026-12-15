# -*- coding: utf-8 -*-
"""011-S3：一个文件多个 Scene，渲染时指定类名。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class MultiScene(Scene):
    """左侧两个 Scene 类，右侧两条命令：指定类名 / 不指定渲染全部。"""

    def construct(self):
        title = VGroup(
            Text("多场景管理", font=CN, font_size=30, color=PURPLE_B),
            Text("  一个文件多个 Scene", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.42).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        code = Code(
            code_string=(
                "from manim import *\n"
                "\n"
                "class SceneA(Scene):\n"
                "    def construct(self): ...\n"
                "\n"
                "class SceneB(Scene):\n"
                "    def construct(self): ..."
            ),
            language="python",
            add_line_numbers=False,
            background="window",
            paragraph_config={"font": MONO, "font_size": 16, "line_spacing": 0.5},
        ).scale(0.9).move_to(LEFT * 3.0 + DOWN * 0.1)
        self.play(FadeIn(code, shift=RIGHT * 0.2), run_time=0.9)

        box = RoundedRectangle(
            corner_radius=0.14, height=2.6, width=5.4,
            color=TEAL, fill_color=TEAL_E, fill_opacity=0.18, stroke_width=2,
        ).move_to(RIGHT * 3.2 + DOWN * 0.1)
        head = VGroup(
            Text("COMMANDS", font=MONO, font_size=14, color=GRAY_B),
            Text("  两种渲染方式", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).next_to(box, UP, buff=0.18)
        self.play(FadeIn(box), FadeIn(head), run_time=0.6)

        cmd1 = Text("manim -pql main.py SceneA", font=MONO, font_size=16, color=GREEN_B)
        lab1 = VGroup(
            Text("只渲染 ", font=CN, font_size=14, color=WHITE),
            Text("SceneA", font=MONO, font_size=14, color=GREEN_B),
        ).arrange(RIGHT, buff=0.04).next_to(cmd1, DOWN, buff=0.16)
        cmd2 = Text("manim -pql main.py", font=MONO, font_size=16, color=YELLOW_B)
        lab2 = VGroup(
            Text("不指定类名：渲染全部 ", font=CN, font_size=14, color=WHITE),
            Text("Scene", font=MONO, font_size=14, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.04).next_to(cmd2, DOWN, buff=0.16)
        grp1 = VGroup(cmd1, lab1).move_to(box.get_center() + UP * 0.55)
        grp2 = VGroup(cmd2, lab2).move_to(box.get_center() + DOWN * 0.65)
        self.play(FadeIn(grp1, shift=RIGHT * 0.15), run_time=0.6)
        self.play(FadeIn(grp2, shift=RIGHT * 0.15), run_time=0.6)

        self.play(grp1.animate.scale(1.06), run_time=0.45)
        self.play(grp1.animate.scale(1 / 1.06), run_time=0.45)

        note = VGroup(
            Text("实测：生成项目的 cfg 写 ", font=CN, font_size=14, color=GRAY_B),
            Text("scene_names=Default", font=MONO, font_size=13, color=GRAY_B),
            Text("，仍渲染全部类", font=CN, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.1).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.5)
