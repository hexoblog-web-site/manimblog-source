from manim import *

CN = "STLiti"
MONO = "Consolas"

LINES = ("第一行：内容中等内容中等", "第二行：内容短", "第三行：内容较长内容较长内容较长")
COLORS = {"第一行": RED, "第二行": BLUE, "第三行": GREEN}


class AlignmentDemo(Scene):
    """alignment 只管同一段里各行的水平对齐：left / right / center。"""

    def construct(self):
        title = VGroup(
            Text("对齐方向", font=CN, font_size=31, color=BLUE_B),
            Text("  alignment", font=MONO, font_size=27, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        frame = Rectangle(width=8.4, height=3.3, color="#9AA0A6", stroke_width=2)
        frame.shift(DOWN * 0.35)
        x_edge = 3.53
        guides = VGroup(
            DashedLine(frame.get_top() + LEFT * x_edge,
                       frame.get_bottom() + LEFT * x_edge,
                       dash_length=0.12, color="#5F6368", stroke_width=2),
            DashedLine(frame.get_top() + RIGHT * x_edge,
                       frame.get_bottom() + RIGHT * x_edge,
                       dash_length=0.12, color="#5F6368", stroke_width=2),
            DashedLine(frame.get_top(), frame.get_bottom(),
                       dash_length=0.12, color="#3C4043", stroke_width=2),
        )
        self.play(Create(frame), Create(guides), run_time=0.7)

        cases = [
            ("left", "左对齐（默认）", "三行左端对齐，右侧参差"),
            ("right", "右对齐", "三行右端对齐，左侧参差"),
            ("center", "居中对齐", "三行关于中线对称"),
        ]
        for a, label, note in cases:
            para = Paragraph(*LINES, alignment=a, font=CN, font_size=32, t2c=COLORS)
            para.move_to(frame.get_center())
            badge = VGroup(
                Text("alignment = ", font=MONO, font_size=18, color=YELLOW),
                Text('"' + a + '"', font=MONO, font_size=18, color=YELLOW),
                Text("   " + label, font=CN, font_size=18, color=YELLOW),
            ).arrange(RIGHT, buff=0.05).next_to(frame, DOWN, buff=0.22)
            tip = Text(note, font=CN, font_size=16, color=GREY_A)
            tip.next_to(badge, DOWN, buff=0.1)
            self.play(FadeIn(para, shift=UP * 0.1), FadeIn(badge), FadeIn(tip),
                      run_time=0.55)
            self.wait(1.0)
            if a != "center":
                self.play(FadeOut(para), FadeOut(badge), FadeOut(tip), run_time=0.35)

        note = VGroup(
            Text("只接受 ", font=CN, font_size=17, color=GREY_A),
            Text("left / right / center", font=MONO, font_size=17, color=GREY_A),
            Text("；写 justify 等于没写", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.0)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
