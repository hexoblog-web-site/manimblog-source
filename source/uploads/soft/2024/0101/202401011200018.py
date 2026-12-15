from manim import *

CN = "STLiti"
MONO = "Consolas"


class SuccessionBegin(Scene):
    """0.22.1 实跑：Succession 一次只 begin 一个子动画，其余靠 next_animation 交接。"""

    def construct(self):
        title = VGroup(
            Text("Succession：一次只 begin 一个", font=CN, font_size=28,
                 color=BLUE_B),
            Text("begin #1 -> #2 -> #3 -> #4", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        colors = [RED_B, BLUE_B, TEAL, GOLD]
        dots = VGroup(*[
            Dot(color=col, radius=0.32).move_to([(i - 1.5) * 2.9, 1.2, 0])
            for i, col in enumerate(colors)
        ])
        labels = VGroup(*[
            VGroup(
                Text("begin", font=MONO, font_size=14, color=col),
                Text(" %d" % (i + 1), font=MONO, font_size=14, color=col),
            ).arrange(RIGHT, buff=0.02).move_to([(i - 1.5) * 2.9, 0.35, 0])
            for i, col in enumerate(colors)
        ])
        self.play(FadeIn(labels), run_time=0.3)

        anims = [FadeIn(d, shift=DOWN * 0.3) for d in dots]
        self.play(Succession(*anims), run_time=3.2)

        panel = RoundedRectangle(
            width=12.2, height=1.6, corner_radius=0.12,
            stroke_color=BLUE_B, stroke_width=1.5,
            fill_color=BLUE_B, fill_opacity=0.08,
        ).move_to([0, -1.85, 0])
        lines = VGroup(
            VGroup(
                Text("AnimationGroup.begin", font=MONO, font_size=15, color=TEAL),
                Text("：", font=CN, font_size=15, color=TEAL),
                Text("4 次 begin 一起发生", font=CN, font_size=15, color=TEAL),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("Succession.begin", font=MONO, font_size=15, color=GOLD),
                Text("：", font=CN, font_size=15, color=GOLD),
                Text("先 begin 第一个，再逐个交接", font=CN, font_size=15, color=GOLD),
            ).arrange(RIGHT, buff=0.04),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -1.85, 0])
        self.play(FadeIn(VGroup(panel, lines)), run_time=0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("finish()", font=MONO, font_size=14, color=YELLOW),
            Text(" 会把还没轮到的子动画全部走完。", font=CN, font_size=14,
                 color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -3.2, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
