# -*- coding: utf-8 -*-
# 176 例二：曲线比画面长，先缩取景框跟随，最后拉远看全程
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> FollowLongCurve

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


def f(x):
    return 2 * np.sin(x / 1.5)


class FollowLongCurve(MovingCameraScene):
    def construct(self):
        title = head("曲线比画面长：缩取景框，跟着点走", "MovingCameraScene / camera.frame")
        self.add(title)

        # 横轴故意拉到 30 个场景单位，远超 14.22 的画面宽度
        ax = Axes(x_range=[-12, 12, 2], y_range=[-3, 3, 1],
                  x_length=30, y_length=6.2,
                  axis_config={"color": GREY_B})
        graph = ax.plot(f, x_range=[-11.8, 11.8], color=BLUE, stroke_width=4)
        moving_dot = Dot(ax.c2p(-11.8, f(-11.8)), color=ORANGE)

        self.play(Create(ax), run_time=1.6)
        self.play(Create(graph), run_time=1.6)
        self.play(FadeIn(moving_dot), run_time=0.4)
        note = foot("整条曲线 24 个单位宽，一屏只装得下三分之一")
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)

        # 缩取景框并移到运动点上
        self.play(self.camera.frame.animate.scale(0.42).move_to(moving_dot), run_time=1.4)

        # 读数挂在取景框左上角 —— 取景框本身就是一个可挂子对象的矩形
        readout = always_redraw(lambda: Text(
            f"x = {ax.p2c(moving_dot.get_center())[0]:+.1f}",
            font="Consolas", font_size=22, color=YELLOW
        ).next_to(self.camera.frame.get_corner(UL), DR, buff=0.18))
        self.add(readout)

        def follow(mob):
            mob.move_to(moving_dot.get_center())

        self.camera.frame.add_updater(follow)
        self.play(MoveAlongPath(moving_dot, graph, rate_func=linear), run_time=9.0)
        self.camera.frame.remove_updater(follow)
        self.play(FadeOut(readout), run_time=0.4)

        # 拉远到 36 个单位宽，整条曲线与走过的路径一起入镜
        # 取景框变宽，场景里的文字会一起缩小，所以先淡出再换大字号说明
        self.play(FadeOut(title), FadeOut(note), run_time=0.5)
        self.play(self.camera.frame.animate.set_width(27).move_to(ORIGIN), run_time=2.2)
        note2 = Text("拉远到 27 个单位宽：整条曲线和走过的路一起入镜",
                     font="STLiti", font_size=40, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note2), run_time=0.6)
        self.wait(1.8)
