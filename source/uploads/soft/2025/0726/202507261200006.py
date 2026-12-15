# -*- coding: utf-8 -*-
"""161-1 相机缩放：MovingCameraScene 里改 frame 尺寸，物体本身不动。"""
from manim import *

W0 = 14.2222
H0 = 8.0


def fix_to_screen(mob, screen_pos, scene):
    """把 mob 钉在屏幕上：随视野反比缩放 + 跟随视野中心。"""
    w0 = mob.width

    def upd(m):
        fr = scene.camera.frame
        r = fr.width / W0
        m.scale_to_fit_width(w0 * r)
        m.move_to(fr.get_center() + screen_pos * r)

    mob.add_updater(upd)
    return mob


class ZoomDemo(MovingCameraScene):
    def construct(self):
        plane = NumberPlane(
            x_range=[-7, 7, 1], y_range=[-4, 4, 1],
            background_line_style={"stroke_color": BLUE_E, "stroke_width": 1.4},
            axis_config={"stroke_color": GREY_B, "stroke_width": 2},
        )
        sq = Square(side_length=2, color=BLUE, stroke_width=6)
        sq.move_to([3, 1.5, 0])
        ci = Circle(radius=0.8, color=RED, stroke_width=6)
        ci.move_to([-3, -1.5, 0])
        self.add(plane, sq, ci)
        self.wait(0.9)

        # 视野缩到 8 宽，同时把中心挪向方块
        self.play(self.camera.frame.animate.set(width=8, height=4.5)
                  .move_to([2, 1, 0]), run_time=1.9)
        self.wait(0.6)

        # 再缩到 5.2 宽，正好把方块框住
        self.play(self.camera.frame.animate.set(width=5.2, height=2.925)
                  .move_to([3, 1.5, 0]), run_time=1.9)
        self.wait(0.6)

        tip = Text("物体一个都没动，变的只是视野宽度",
                   font_size=30, color=YELLOW)
        fix_to_screen(tip, np.array([0, -3.45, 0]), self)
        self.add(tip)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(1.5)

        # 拉回全景
        self.play(self.camera.frame.animate.set(width=W0, height=H0)
                  .move_to(ORIGIN), FadeOut(tip), run_time=1.9)
        self.wait(0.9)
