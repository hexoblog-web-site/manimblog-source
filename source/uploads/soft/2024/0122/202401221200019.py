from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


def marked(r, color):
    g = VGroup(
        Circle(radius=r, color=color, stroke_width=3),
        Line(ORIGIN, UP * r, color=color, stroke_width=3),
    )
    return g


class RotateBuilders(Scene):
    """静态 rotate / animate.rotate / always_redraw 三者在 0.22.1 的实测差异。"""

    def construct(self):
        title = VGroup(
            Text("三种旋转写法：", font=CN, font_size=26, color=BLUE_B),
            Text("rotate() / animate.rotate() / always_redraw()",
                 font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        c_l = marked(0.72, TEAL).shift(LEFT * 3.9 + UP * 0.25)
        c_m = marked(0.72, GOLD).shift(UP * 0.25)
        track = Circle(radius=0.72, color=GREY_B, stroke_width=1.5,
                       stroke_opacity=0.5).shift(RIGHT * 3.9 + UP * 0.25)

        def lab(head_cn, head_code, color, note_cn):
            return VGroup(
                VGroup(Text(head_cn, font=CN, font_size=14, color=color),
                       Text(head_code, font=MONO, font_size=14, color=color)
                       ).arrange(RIGHT, buff=0.05),
                Text(note_cn, font=CN, font_size=12, color=GREY_B),
            ).arrange(DOWN, buff=0.07)

        lab_l = lab("静态  ", "rotate()", TEAL, "瞬时改坐标").next_to(c_l, DOWN, buff=0.4)
        lab_m = lab("动画  ", "animate.rotate()", GOLD, "逐帧插值").next_to(c_m, DOWN, buff=0.4)
        lab_r = lab("重绘  ", "always_redraw()", RED, "每帧重建").next_to(track, DOWN, buff=0.4)

        self.play(FadeIn(c_l), FadeIn(c_m), Create(track),
                  FadeIn(lab_l), FadeIn(lab_m), FadeIn(lab_r), run_time=0.7)
        self.wait(0.5)

        # 左：Mobject.rotate 瞬时跳变，返回自身
        c_l.rotate(PI / 2, about_point=c_l.get_center())
        self.wait(0.5)

        # 中：animate.rotate 生成 _AnimationBuilder，play 时逐帧旋转
        self.play(c_m.animate.rotate(PI / 2, about_point=c_m.get_center()), run_time=2.0)

        # 右：always_redraw 每帧重建跟随点
        t = ValueTracker(0)
        follower = always_redraw(lambda: Dot(radius=0.11, color=RED).move_to(
            track.get_center() + 0.72 * np.array(
                [np.cos(t.get_value()), np.sin(t.get_value()), 0])))
        self.add(follower)
        self.play(t.animate.set_value(TAU), run_time=3.0, rate_func=linear)

        note = VGroup(
            Text("实测：", font=CN, font_size=13, color=GREY_B),
            Text("Mobject.rotate", font=MONO, font_size=13, color=TEAL),
            Text(" 返回 ", font=CN, font_size=13, color=GREY_B),
            Text("Self", font=MONO, font_size=13, color=TEAL),
            Text("；", font=CN, font_size=13, color=GREY_B),
            Text("animate.rotate", font=MONO, font_size=13, color=GOLD),
            Text(" 返回 ", font=CN, font_size=13, color=GREY_B),
            Text("_AnimationBuilder", font=MONO, font_size=13, color=GOLD),
            Text("，", font=CN, font_size=13, color=GREY_B),
            Text("build()", font=MONO, font_size=13, color=RED),
            Text(" 后为 ", font=CN, font_size=13, color=GREY_B),
            Text("_MethodAnimation", font=MONO, font_size=13, color=RED),
            Text("。", font=CN, font_size=13, color=GREY_B),
        ).arrange(RIGHT, buff=0.02).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
