# -*- coding: utf-8 -*-
# 176 例一：官方示例 FollowingGraphCamera（补标题与画幅版式）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> FollowingGraphCamera

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class FollowingGraphCamera(MovingCameraScene):
    def construct(self):
        self.add(head("镜头跟着点走：官方最小示例", "MovingCameraScene / camera.frame"))
        self.camera.frame.save_state()
        # 坐标系与曲线（官方示例的 y_range=[-1,10] 会把正弦压在底部，这里按值域收到 [-2,2]）
        ax = Axes(x_range=[-1, 10], y_range=[-2, 2], x_length=8.4, y_length=4.0).shift(DOWN * 0.2)
        graph = ax.plot(lambda x: np.sin(x), color=BLUE, x_range=[0, 3 * PI])
        # 起点、终点各放一个点，再用一个橙色点作为"镜头目标"
        dot_1 = Dot(ax.i2gp(graph.t_min, graph))
        dot_2 = Dot(ax.i2gp(graph.t_max, graph))
        moving_dot = Dot(ax.i2gp(graph.t_min, graph), color=ORANGE)
        self.play(*[FadeIn(_o) for _o in [ax, graph, dot_1, dot_2, moving_dot]], run_time=1.4)
        # 取景框缩到一半，并移动到运动点上
        self.play(self.camera.frame.animate.scale(0.5).move_to(moving_dot), run_time=1.2)

        def update_curve(mob):
            mob.move_to(moving_dot.get_center())

        self.camera.frame.add_updater(update_curve)
        self.play(MoveAlongPath(moving_dot, graph, rate_func=linear), run_time=6.0)
        self.camera.frame.remove_updater(update_curve)
        self.play(Restore(self.camera.frame), run_time=1.4)
        self.play(FadeIn(foot("save_state 存视角，Restore 一键回到全景")), run_time=0.5)
        self.wait(1.6)
