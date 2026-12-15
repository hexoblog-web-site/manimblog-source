# -*- coding: utf-8 -*-
# get_moving_mobjects 源码逻辑演示
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MovingObjectsDemo

from manim import *

CN = "Microsoft YaHei"


def fix_to_screen(mobject, scene, screen_pos):
    frame = scene.camera.frame
    w0 = frame.width
    base_w = mobject.width
    mobject.add_updater(
        lambda m: m.set_width(base_w * frame.width / w0)
                   .move_to(frame.get_center() + screen_pos * frame.width / w0))
    return mobject


class MovingObjectsDemo(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        h = frame.height
        title = Text("谁在动？get_moving_mobjects", font=CN,
                     font_size=27, color=YELLOW)
        fix_to_screen(title, self, UP * (h / 2 - 0.55))
        note = Text("相机移动 → 相机被算作在动 → 全部对象重画", font=CN,
                    font_size=18, color=GREY_B)
        fix_to_screen(note, self, DOWN * (h / 2 - 0.9))
        self.add(title, note)

        # 静止的密集点阵作背景，验证相机一动它们都会跟着重新投影
        bg = VGroup(*[Dot(np.array([x, y, 0]), radius=0.05, color=BLUE_E)
                      for x in np.arange(-6, 6.1, 0.8)
                      for y in np.arange(-3, 3.1, 0.8)])
        label = Text("静止点阵", font=CN, font_size=22, color=BLUE).shift(UP)
        mover = Square(side_length=1.2, color=RED,
                       stroke_width=6).shift(DOWN * 1.5)
        self.add(bg, label, mover)
        self.wait(0.5)

        # 只有方块在动：相机不参与，画面其余部分保持不动
        self.play(mover.animate.shift(RIGHT * 3), run_time=1.4)
        self.wait(0.3)

        # 相机在动：frame 被算作 movement indicator，所有对象都重画
        self.play(frame.animate.move_to(RIGHT * 2).set_width(9), run_time=1.6)
        self.wait(0.4)
        self.play(frame.animate.move_to(ORIGIN).set_width(14.2), run_time=1.4)
        self.wait(0.5)
