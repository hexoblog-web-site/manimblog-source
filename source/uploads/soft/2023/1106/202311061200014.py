from manim import *

CN = "STLiti"
MONO = "Consolas"
LONG = "这是一段很长的中文段落文字需要被限制在指定宽度内显示我们观察它到底会不会自动折行"


class ParaWidthWrap(Scene):
    """宽段落与手动换行：width 来自 Text，只缩放不折行；真正换行要靠 \\n 或多个位置参数。"""

    def construct(self):
        title = VGroup(
            Text("宽段落与手动换行", font=CN, font_size=31, color=BLUE_B),
            Text("  width / \\n", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.36)
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        left_box = RoundedRectangle(corner_radius=0.12, width=5.5, height=3.6,
                                    stroke_color=RED, stroke_width=2,
                                    fill_color=RED, fill_opacity=0.05).shift(LEFT * 3.15 + DOWN * 0.15)
        right_box = RoundedRectangle(corner_radius=0.12, width=5.5, height=3.6,
                                     stroke_color=TEAL, stroke_width=2,
                                     fill_color=TEAL, fill_opacity=0.05).shift(RIGHT * 3.15 + DOWN * 0.15)
        self.play(Create(left_box), Create(right_box), run_time=0.6)

        llab = VGroup(
            Text("width = 5.0", font=MONO, font_size=17, color=RED),
            Text("只缩放 · 不折行", font=CN, font_size=16, color=RED),
        ).arrange(DOWN, buff=0.12).move_to(left_box.get_top() + DOWN * 0.55)
        rlab = VGroup(
            VGroup(
                Text("手动 ", font=CN, font_size=17, color=TEAL),
                Text("\\n", font=MONO, font_size=17, color=TEAL),
            ).arrange(RIGHT, buff=0.02),
            Text("真换行 · 可读", font=CN, font_size=16, color=TEAL),
        ).arrange(DOWN, buff=0.12).move_to(right_box.get_top() + DOWN * 0.55)
        self.play(FadeIn(llab), FadeIn(rlab), run_time=0.5)

        squeezed = Paragraph(LONG, font=CN, font_size=30, width=5.0, color=RED)
        squeezed.move_to(left_box.get_center() + DOWN * 0.5)
        self.play(FadeIn(squeezed), run_time=0.6)

        wrapped = Paragraph(
            LONG[0:13], LONG[13:26], LONG[26:39], LONG[39:],
            font=CN, font_size=21, line_spacing=0.6, color=TEAL,
        )
        wrapped.move_to(right_box.get_center() + DOWN * 0.35)
        self.play(FadeIn(wrapped, shift=UP * 0.08), run_time=0.7)

        note = VGroup(
            Text("想限宽又想读得清：自己断句，再把每一句作为 ", font=CN, font_size=16, color=GRAY_B),
            Text("*text", font=MONO, font_size=16, color=YELLOW),
            Text(" 传进去", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
