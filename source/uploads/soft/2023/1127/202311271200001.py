# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Demo

from manim import *
class Demo(Scene):
    def construct(self):
        s = 'def hello(s):\n    print(f"Hello {s}!")\n\nhello("Manim")'
        code = Code(code_string=s, language="python", formatter_style="vim",
                    paragraph_config={"font": "Consolas", "font_size": 28})
        self.play(FadeIn(code.scale(1.2)), run_time=1.0)
        self.wait(4.6)
        with open("code_highlight.html", "w", encoding="utf-8") as f:
            f.write(str(code._code_html))
