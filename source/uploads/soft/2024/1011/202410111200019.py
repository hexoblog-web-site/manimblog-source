# -*- coding: utf-8 -*-
"""z_normal / light_source / gloss / num_axis_pieces 与 move_camera 转视角。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CameraShading(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("相机的转动与三维光照参数", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(z_normal=OUT, num_axis_pieces=12,
                          gloss=0.2).scale(0.62)
        axes.add_coordinates()
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.4)
        c0 = cap("z_normal=DOWN=[0,-1,0]  # default",
                 "默认 z 轴朝 DOWN；传 OUT 改成朝屏幕外的经典方向")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("light_source=[-7,-9,10]  gloss=0.5",
                 "光源位置与光泽度影响轴的明暗着色", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("move_camera(phi=..., theta=..., run_time=1)",
                 "move_camera 只转相机，不动固定帧上的中文", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.move_camera(phi=55 * DEGREES, theta=-75 * DEGREES, run_time=1.2)
        self.wait(1.2)
