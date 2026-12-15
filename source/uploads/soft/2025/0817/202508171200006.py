# -*- coding: utf-8 -*-
# set_width 决定取景框宽度
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ZoomDemo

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


class ZoomDemo(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        h = frame.height
        title = Text("set_width 决定取景范围", font=CN,
                     font_size=29, color=YELLOW)
        fix_to_screen(title, self, UP * (h / 2 - 0.55))
        self.add(title)

        # 一把刻度尺：横向 14 格，每格挂一个普通中文/数字文本（不依赖 LaTeX）
        ruler = Line(LEFT * 7, RIGHT * 7, color=GREY_B, stroke_width=2)
        ticks = VGroup()
        for x in range(-7, 8):
            tick = Line([x, -0.18, 0], [x, 0.18, 0],
                        color=GREY_B, stroke_width=2)
            ticks.add(tick)
        dots = VGroup(*[Dot([x, 0, 0], radius=0.09, color=BLUE)
                        for x in range(-7, 8)])
        self.add(ruler, ticks, dots)

        label = Text("width = 14.2（全景）", font=CN,
                     font_size=22, color=TEAL)
        fix_to_screen(label, self, DOWN * (h / 2 - 0.9))
        self.add(label)
        self.wait(0.6)

        for w, txt in [(8, "width = 8"), (4, "width = 4"), (2, "width = 2")]:
            new_label = Text(txt, font=CN, font_size=22, color=TEAL)
            fix_to_screen(new_label, self, DOWN * (h / 2 - 0.9))
            self.play(Transform(label, new_label),
                      frame.animate.set_width(w), run_time=1.2)
            self.wait(0.4)

        self.play(frame.animate.set_width(14.2), run_time=1.4)
        self.wait(0.5)
