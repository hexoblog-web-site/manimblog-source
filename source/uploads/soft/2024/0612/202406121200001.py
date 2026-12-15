# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AngleGetValue

from manim import *
class AngleGetValue(Scene):
    """Angle.get_value() 读角度值：degrees=True 返回度数，默认返回弧度。
    下面这组点构成 71.565 度的角，正好对应文章里给出的运行结果。
    """
    def construct(self):
        A, B, C = RIGHT + 3 * UP, ORIGIN, RIGHT
        angle = Angle(Line(B, C), Line(B, A), radius=0.9)
        deg = angle.get_value(degrees=True)
        rad = angle.get_value()
        print("角度：%s" % deg)
        print("弧度：%s" % rad)
        # 运行结果
        # 角度：71.56505117707799
        # 弧度：1.2490457723982544
        info = VGroup(
            Text("度数 %.4f 度" % deg, font="STLiti", font_size=30),
            Text("弧度 %.4f rad" % rad, font="STLiti", font_size=30),
        ).arrange(DOWN, buff=0.4).shift(3 * RIGHT)
        self.add(Line(B, C), Line(B, A), angle, info)
        self.wait(1)
