from manim import *

CN = "STLiti"
MONO = "Consolas"


class QualityWorkflow(Scene):
    """实操流程：调试用 -ql，出片用 -qh/-qp；档位只改清晰度不改构图。"""

    def construct(self):
        title = VGroup(
            Text("画质怎么调：", font=CN, font_size=27, color=BLUE_B),
            Text("调试快、出片清", font=CN, font_size=20, color=GREY_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 左：调试
        left_bg = RoundedRectangle(
            width=6.1, height=3.55, corner_radius=0.16,
            stroke_color=TEAL, stroke_width=1.8,
            fill_color=TEAL, fill_opacity=0.07,
        ).shift(LEFT * 3.35 + DOWN * 0.15)
        left_head = VGroup(
            Text("① 调试 ", font=CN, font_size=20, color=TEAL),
            Text("-ql", font=MONO, font_size=20, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to([-3.35, 1.38, 0])
        left_lines = VGroup(
            VGroup(
                Text("854 x 480 @ 15", font=MONO, font_size=17, color=WHITE),
            ),
            VGroup(
                Text("帧少、分辨率低，", font=CN, font_size=15, color=GREY_B),
                Text("渲染最快", font=CN, font_size=15, color=TEAL),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("构图与动画和成片一致", font=CN, font_size=14, color=GREY_B),
            ),
        ).arrange(DOWN, buff=0.32).move_to([-3.35, -0.2, 0])
        self.play(FadeIn(VGroup(left_bg, left_head)), run_time=0.5)
        self.play(FadeIn(left_lines, shift=UP * 0.2), run_time=0.6)

        # 右：出片
        right_bg = RoundedRectangle(
            width=6.1, height=3.55, corner_radius=0.16,
            stroke_color=GOLD, stroke_width=1.8,
            fill_color=GOLD, fill_opacity=0.07,
        ).shift(RIGHT * 3.35 + DOWN * 0.15)
        right_head = VGroup(
            Text("② 出片 ", font=CN, font_size=20, color=GOLD),
            Text("-qh / -qp", font=MONO, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to([3.35, 1.38, 0])
        right_lines = VGroup(
            VGroup(
                Text("1920 x 1080 @ 60", font=MONO, font_size=17, color=WHITE),
            ),
            VGroup(
                Text("2560 x 1440 @ 60", font=MONO, font_size=17, color=WHITE),
            ),
            VGroup(
                Text("只需换档位，构图不动", font=CN, font_size=14, color=GREY_B),
            ),
        ).arrange(DOWN, buff=0.32).move_to([3.35, -0.2, 0])
        self.play(FadeIn(VGroup(right_bg, right_head)), run_time=0.5)
        self.play(FadeIn(right_lines, shift=UP * 0.2), run_time=0.6)

        arrow = VGroup(
            Text("调好直接换 ", font=CN, font_size=16, color=GREY_B),
            Text("-qh", font=MONO, font_size=16, color=GREEN_B),
            Text(" 出片", font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.22)
        self.play(FadeIn(arrow), run_time=0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("-p", font=MONO, font_size=15, color=YELLOW),
            Text(" 是 ", font=CN, font_size=15, color=YELLOW),
            Text("preview", font=MONO, font_size=15, color=YELLOW),
            Text(" 预览开关，", font=CN, font_size=15, color=YELLOW),
            Text("-qp", font=MONO, font_size=15, color=YELLOW),
            Text(" 才是 1440p 档；别把两者搞混。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.92)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.1)
