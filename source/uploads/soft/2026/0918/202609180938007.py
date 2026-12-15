# -*- coding: utf-8 -*-
# 由 docs 文章代码块整理：可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RegisterFontDemo

from manim import *

class RegisterFontDemo(Scene):
    def construct(self):
        title = Text("register_font：按族名取字体", font="STLiti", font_size=36).to_edge(UP)
        self.play(Write(title), run_time=1.0)

        with register_font("C:/Windows/Fonts/STLITI.TTF"):
            demo = Text("字体文件没装进系统也能用", font="STLiti", font_size=34)
            self.play(Write(demo), run_time=1.5)
            self.wait(1.0)

        note = Text("font 填族名，不填文件路径", font="STLiti", font_size=28).shift(DOWN * 1.4)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=1.0)
        self.wait(1.5)
