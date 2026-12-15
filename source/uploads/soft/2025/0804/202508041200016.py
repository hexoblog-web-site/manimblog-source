# -*- coding: utf-8 -*-
# 坐标分解：vector_to_coords 把箭头拆成 x / y 两条分量线
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CoordsDemo

from manim import *


class CoordsDemo(VectorScene):
    def construct(self):
        self.plane = self.add_plane(animate=False)
        # 平面自带的白色坐标轴会盖住绿色分量线，把它调暗
        self.plane.x_axis.set_stroke(opacity=0.15)
        self.plane.y_axis.set_stroke(opacity=0.15)
        title = Text("坐标分解：vector_to_coords", font_size=32)
        title.to_edge(UP, buff=0.3)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)
        self.wait(0.3)

        # 返回 (列矩阵, x 分量线, y 分量线)；x 线恒为 GREEN_C，y 线恒为 RED_C
        array, x_line, y_line = self.vector_to_coords(
            [3, 2], integer_labels=True, clean_up=False
        )
        note = Text("绿线是 x 分量，红线是 y 分量，列矩阵贴在箭头旁",
                    font_size=20).to_edge(DOWN, buff=0.3)
        self.play(Write(note), run_time=1.0)
        self.wait(1.4)
