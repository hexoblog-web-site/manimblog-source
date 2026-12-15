# -*- coding: utf-8 -*-
# ThreeDScene 中三个球坐标角定位相机
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> SceneBasics

from manim import *

CN = "STLiti"


class SceneBasics(ThreeDScene):
    def construct(self):
        title = Text("ThreeDScene：三个相机角度", font=CN, font_size=30).to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)

        axes = ThreeDAxes(x_length=6, y_length=6, z_length=4)
        cube = Cube(side_length=2.2, fill_color=BLUE, fill_opacity=0.55,
                    stroke_color=BLUE_B, stroke_width=1.5)
        self.add(axes, cube)

        caps = [
            Text("phi=70deg  theta=35deg  gamma=0deg", font="Consolas",
                 font_size=24, color=YELLOW).to_edge(DOWN),
            Text("phi=45deg  theta=120deg gamma=0deg", font="Consolas",
                 font_size=24, color=YELLOW).to_edge(DOWN),
            Text("phi=90deg  theta=-45deg gamma=20deg", font="Consolas",
                 font_size=24, color=YELLOW).to_edge(DOWN),
        ]
        for c in caps:
            c.set_opacity(0)
        self.add_fixed_in_frame_mobjects(*caps)

        states = [(70, 35, 0), (45, 120, 0), (90, -45, 20)]
        for cap, (phi, theta, gamma) in zip(caps, states):
            self.set_camera_orientation(phi=phi * DEGREES,
                                        theta=theta * DEGREES,
                                        gamma=gamma * DEGREES)
            self.play(cap.animate.set_opacity(1), run_time=0.4)
            self.play(Rotate(cube, axis=OUT, angle=PI / 3), run_time=1.1)
            self.wait(0.3)
            self.play(cap.animate.set_opacity(0), run_time=0.3)

        self.wait(0.4)
