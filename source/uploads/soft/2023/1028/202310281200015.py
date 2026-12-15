# -*- coding: utf-8 -*-
"""013-S3 局部着色：多参数 + tex_to_color_map，以及 substrings_to_isolate 的行为差异。"""
import os

TEXBIN = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows"
os.environ["PATH"] = TEXBIN + os.pathsep + os.environ.get("PATH", "")

from manim import *

CN = "STLiti"
MONO = "Consolas"


class LocalColor(Scene):
    """0.22.1 实跑：map 与 isolate 都能上色，但顶层段数不同。"""

    def construct(self):
        title = VGroup(
            Text("局部着色：拆段 vs 隔离", font=CN, font_size=34, color=BLUE_B),
            Text("  tex_to_color_map / substrings_to_isolate",
                 font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 上：多字符串参数，顶层真的拆成 4 段
        parts = MathTex("E", "=", "mc", "^2", font_size=52,
                        tex_to_color_map={"E": YELLOW, "mc": TEAL})
        parts.move_to(UP * 1.8)
        lab1 = VGroup(
            Text("多参数 + map：", font=CN, font_size=18, color=TEAL),
            Text("顶层 4 段，E / mc 各自上色", font=CN, font_size=17, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(parts, DOWN, buff=0.35)
        self.play(Write(parts), run_time=0.9)
        self.play(FadeIn(lab1), run_time=0.4)
        self.play(Indicate(parts[0], color=YELLOW), run_time=0.6)
        self.wait(0.2)

        # 下：单字符串 + substrings_to_isolate，顶层仍是 1 段
        iso = MathTex(r"E = mc^2", font_size=52,
                      substrings_to_isolate=["E", "mc^2"])
        iso.set_color_by_tex("E", YELLOW)
        iso.set_color_by_tex("mc^2", TEAL)
        iso.move_to(DOWN * 1.2)
        lab2 = VGroup(
            Text("子串隔离：", font=CN, font_size=18, color=BLUE),
            Text("顶层仍是 1 段，get_part_by_tex 可取到 E / mc^2",
                 font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(iso, DOWN, buff=0.35)
        self.play(FadeIn(iso), run_time=0.7)
        self.play(FadeIn(lab2), run_time=0.4)
        self.play(Indicate(iso.get_part_by_tex("E"), color=YELLOW), run_time=0.6)
        self.wait(0.2)

        tip = VGroup(
            Text("颜色实际落在字形上；顶层 get_color() 仍是白色，",
                 font=CN, font_size=16, color=GREY_B),
            Text("map 的键会自动加入 substrings_to_isolate",
                 font=CN, font_size=16, color=MAROON),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.4)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.5)
