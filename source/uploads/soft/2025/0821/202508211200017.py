# -*- coding: utf-8 -*-
# 固定帧与固定朝向对象的对比
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FixedObjectsCompare

from manim import *

CN = "STLiti"


class FixedObjectsCompare(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=30 * DEGREES)

        axes = ThreeDAxes(x_length=6, y_length=6, z_length=4)
        cube = Cube(side_length=2.0, fill_opacity=0.35, fill_color=BLUE_E,
                    stroke_color=BLUE_B, stroke_width=1.4)
        self.add(axes, cube)

        # 黄色标签用 fixed_in_frame：永远钉在屏幕角落，完全不随相机动。
        screen_tag = Text("屏幕标签（fixed_in_frame）", font=CN,
                          font_size=20, color=YELLOW).to_corner(UL)
        self.add_fixed_in_frame_mobjects(screen_tag)

        # 绿色标签用 fixed_orientation：位置跟着 3D 点走，但朝向一直正对相机。
        world_tag = Text("世界标签", font=CN, font_size=26, color=GREEN)
        world_tag.next_to(cube, RIGHT, buff=1.3)
        self.add_fixed_orientation_mobjects(world_tag)

        note = Text("黄：钉屏幕不动    绿：在 3D 空间里、始终正面朝向你",
                    font=CN, font_size=18).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(note)

        self.wait(0.6)
        # 相机绕到另一侧：屏幕标签仍在左上角，世界标签跟到立方体另一侧。
        self.move_camera(phi=55 * DEGREES, theta=-40 * DEGREES, run_time=3.0)
        self.wait(0.6)
        self.move_camera(phi=75 * DEGREES, theta=140 * DEGREES, run_time=3.0)
        self.wait(0.8)
