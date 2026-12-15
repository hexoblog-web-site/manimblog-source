# -*- coding: utf-8 -*-
"""016-S1：pip 安装命令流程动画（Code 逐步出现）。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class InstallFlow(Scene):
    """虚拟环境 -> pip 安装 -> 版本验证，命令用 Code 真实渲染。"""

    def construct(self):
        title = VGroup(
            Text("安装就三步", font=CN, font_size=30, color=TEAL_B),
            Text("  pip install manim", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # 0.22.1 的 Code 用 code_string；字体走 paragraph_config，没有 font/code 参数
        cmd = Code(
            code_string=(
                "python -m venv .venv\n"
                ".venv\\Scripts\\activate\n"
                "pip install manim\n"
                "manim --version"
            ),
            language="bash",
            add_line_numbers=False,
            background="window",
            paragraph_config={"font": MONO, "font_size": 20, "line_spacing": 0.5},
        ).scale(0.95).move_to(LEFT * 2.7 + DOWN * 0.25)
        self.play(FadeIn(cmd, shift=RIGHT * 0.2), run_time=0.9)
        self.wait(0.3)

        rows = VGroup(
            VGroup(
                Text("① 隔离环境  ", font=CN, font_size=17, color=YELLOW_B),
                Text("python -m venv", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.03),
            VGroup(
                Text("② 一条命令  ", font=CN, font_size=17, color=YELLOW_B),
                Text("pip install manim", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.03),
            VGroup(
                Text("③ 验证版本  ", font=CN, font_size=17, color=YELLOW_B),
                Text("manim --version", font=MONO, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=0.03),
        ).arrange(DOWN, buff=0.72).move_to(RIGHT * 3.4 + DOWN * 0.2)

        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(0.15)

        note = VGroup(
            Text("0.22.1 的 pip 包名就是 ", font=CN, font_size=15, color=GRAY_B),
            Text("manim", font=MONO, font_size=15, color=GRAY_B),
            Text("，不是旧教程里的 manimce", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.4)
