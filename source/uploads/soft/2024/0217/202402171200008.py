from manim import *

CN = "STLiti"
MONO = "Consolas"


class StrokeAndColor(Scene):
    """0.22.1 实跑：stroke_width 调边框，color= 同时改 fill/stroke 但填充仍不可见。"""

    def construct(self):
        title = VGroup(
            Text("边框与颜色：", font=CN, font_size=32, color=BLUE_B),
            Text("stroke_width / color / set_stroke", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 三个三角形，边框粗细 1 / 5 / 10
        tri = lambda x, w, c: Polygon(
            [-0.9 + x, -0.8, 0], [0.9 + x, -0.8, 0], [x, 1.0, 0],
            stroke_width=w, stroke_color=c, fill_opacity=0,
        )
        shapes = VGroup(tri(-4.2, 1, WHITE), tri(0, 5, RED), tri(4.2, 10, TEAL))
        self.play(LaggedStart(*[Create(s) for s in shapes], lag_ratio=0.25), run_time=1.4)

        labs = VGroup(
            VGroup(Text("stroke_width=", font=MONO, font_size=17, color=GREY_B),
                   Text("1", font=MONO, font_size=17, color=WHITE)).arrange(RIGHT, buff=0.05),
            VGroup(Text("stroke_width=", font=MONO, font_size=17, color=GREY_B),
                   Text("5", font=MONO, font_size=17, color=RED)).arrange(RIGHT, buff=0.05),
            VGroup(Text("stroke_width=", font=MONO, font_size=17, color=GREY_B),
                   Text("10", font=MONO, font_size=17, color=TEAL)).arrange(RIGHT, buff=0.05),
        )
        for lab, s in zip(labs, shapes):
            lab.next_to(s, DOWN, buff=0.3)
        self.play(FadeIn(labs), run_time=0.5)
        self.wait(0.5)

        # 演示 color=RED 只明显改变描边（fill_opacity 仍为 0）
        demo = Text("color=RED 时 fill_color 也变红，但 fill_opacity=0 看不见",
                    font=CN, font_size=19, color=GOLD)
        demo.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(demo), run_time=0.5)
        self.play(shapes[0].animate.set_stroke(YELLOW, 8, opacity=0.8), run_time=0.8)
        self.play(shapes[0].animate.set_fill(RED, 0.6), run_time=0.8)
        self.wait(0.6)

        note = VGroup(
            Text("set_stroke 只动描边；", font=CN, font_size=18, color=GREY_B),
            Text("set_fill", font=MONO, font_size=18, color=TEAL),
            Text(" 才管填充。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
