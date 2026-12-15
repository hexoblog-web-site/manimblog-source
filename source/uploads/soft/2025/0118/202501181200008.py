from manim import *

class CubeUnfoldDemo(ThreeDScene):
    def construct(self):
        a = 2.0
        h = a / 2
        X, Y = X_AXIS, Y_AXIS

        # 闭合立方体：base 在 z=-h（展开后的十字中心），其余五面围成立方体
        base = Square(a, color=BLUE, fill_opacity=0.6, shade_in_3d=True) \
            .rotate(PI, axis=X).shift(IN * h)
        top = Square(a, color=TEAL, fill_opacity=0.6, shade_in_3d=True) \
            .shift(OUT * h)
        front = Square(a, color=YELLOW, fill_opacity=0.6, shade_in_3d=True) \
            .rotate(PI / 2, axis=X).shift(DOWN * h)
        back = Square(a, color=GREEN, fill_opacity=0.6, shade_in_3d=True) \
            .rotate(-PI / 2, axis=X).shift(UP * h)
        left = Square(a, color=RED, fill_opacity=0.6, shade_in_3d=True) \
            .rotate(-PI / 2, axis=Y).shift(LEFT * h)
        right = Square(a, color=PURPLE, fill_opacity=0.6, shade_in_3d=True) \
            .rotate(PI / 2, axis=Y).shift(RIGHT * h)

        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        self.add(VGroup(base, front, back, left, right, top))
        self.wait(0.4)

        # 展开 1：顶面沿与后面的公共棱翻下，与后面共面
        self.play(
            Rotate(top, -PI / 2, axis=X,
                   about_point=UP * h + OUT * h, run_time=1.0))

        # 展开 2：后面带着顶面一起绕底棱摊平（必须成组，支点才正确）
        self.play(
            Rotate(VGroup(back, top), -PI / 2, axis=X,
                   about_point=UP * h + IN * h, run_time=1.4))

        # 展开 3：前、左、右三面各自绕底棱向外摊平
        self.play(
            Rotate(front, PI / 2, axis=X, about_point=DOWN * h + IN * h, run_time=1.2),
            Rotate(left, -PI / 2, axis=Y, about_point=LEFT * h + IN * h, run_time=1.2),
            Rotate(right, PI / 2, axis=Y, about_point=RIGHT * h + IN * h, run_time=1.2))

        # 相机缓缓转为正俯视，规整呈现十字展开图
        self.move_camera(phi=0.01, theta=0, run_time=2)
        self.wait(1.5)
