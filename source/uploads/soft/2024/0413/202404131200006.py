from manim import *

CN = "STLiti"
MONO = "Consolas"


class GlobalPaths(Scene):
    """config 与 manim.cfg 都在渲染启动前被读到，最终交给相机。"""

    def construct(self):
        title = VGroup(
            Text("渲染前定底色", font=CN, font_size=31, color=BLUE_B),
            Text("  两个入口", font=CN, font_size=31, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        def code_card(lines, col, x):
            body = VGroup(*[
                Text(ln, font=MONO, font_size=17, color=col)
                for ln in lines
            ]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            box = RoundedRectangle(corner_radius=0.16, width=5.25, height=1.55,
                                   stroke_color=col, stroke_width=2.2,
                                   fill_color=col, fill_opacity=0.08)
            body.move_to(box.get_center())
            grp = VGroup(box, body).move_to(RIGHT * x + UP * 1.65)
            return grp

        left = code_card([
            "config.background_color",
            "  = \"#F2F2F2\"",
            "# module top",
        ], BLUE, -3.4)
        right = code_card([
            "manim.cfg",
            "[CLI]",
            "background_color = #123456",
        ], PURPLE, 3.4)
        self.play(FadeIn(left, shift=UP * 0.15), FadeIn(right, shift=UP * 0.15),
                  run_time=0.8)

        hub = VGroup(
            RoundedRectangle(corner_radius=0.18, width=5.8, height=1.05,
                             stroke_color=TEAL, stroke_width=2.2,
                             fill_color=TEAL, fill_opacity=0.1),
            VGroup(
                Text("Scene 启动时", font=CN, font_size=19, color=TEAL),
                Text("camera.background_color = config.background_color",
                     font=MONO, font_size=14, color=GREY_A),
            ).arrange(DOWN, buff=0.12),
        )
        hub[1].move_to(hub[0].get_center())
        hub.move_to(DOWN * 0.15)

        a1 = Arrow(left.get_bottom() + DOWN * 0.05, hub.get_top() + LEFT * 1.1 + UP * 0.05,
                   color=BLUE, stroke_width=2.2, buff=0.08)
        a2 = Arrow(right.get_bottom() + DOWN * 0.05, hub.get_top() + RIGHT * 1.1 + UP * 0.05,
                   color=PURPLE, stroke_width=2.2, buff=0.08)
        self.play(Create(a1), Create(a2), FadeIn(hub), run_time=0.9)

        frame = Rectangle(width=4.2, height=1.35, fill_color=BLACK,
                          fill_opacity=1, stroke_color=GREY_B, stroke_width=1.5)
        frame.move_to(DOWN * 1.75)
        caption = Text("实际输出：黑底", font=CN, font_size=19, color=YELLOW)
        caption.next_to(frame, DOWN, buff=0.16)
        self.play(FadeIn(frame), FadeIn(caption), run_time=0.5)

        self.play(frame.animate.set_fill("#F2F2F2"), run_time=0.7)
        self.play(Transform(caption, Text("实际输出：浅灰底", font=CN, font_size=19,
                                          color=YELLOW).move_to(caption.get_center())),
                  run_time=0.4)
        self.wait(0.8)

        self.play(frame.animate.set_fill("#123456"), run_time=0.7)
        self.play(Transform(caption, Text("实际输出：深蓝底", font=CN, font_size=19,
                                          color=YELLOW).move_to(caption.get_center())),
                  run_time=0.4)

        tip = Text("两种写法最终都落到相机那一份底色上", font=CN, font_size=18,
                   color=YELLOW)
        tip.move_to(DOWN * 3.25)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.5)
        self.wait(2.0)
