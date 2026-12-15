from manim import *

CN = "STLiti"
MONO = "Consolas"

LINES = ("第一行：内容中等内容中等", "第二行：内容短", "第三行：内容较长内容较长内容较长")
COLORS = {"第一行": RED, "第二行": BLUE, "第三行": GREEN}


class LineSpacingDemo(Scene):
    """line_spacing 是构造参数：-1 自动，数值越大段落越高。"""

    def construct(self):
        title = VGroup(
            Text("行间距", font=CN, font_size=31, color=BLUE_B),
            Text("  line_spacing", font=MONO, font_size=27, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        frame = Rectangle(width=10.2, height=3.35, color="#9AA0A6", stroke_width=2)
        frame.shift(DOWN * 0.45)
        self.play(Create(frame), run_time=0.6)

        cases = [
            (0.5, "紧凑", "1.330", "三行贴得近"),
            (1.5, "适中", "1.997", "阅读比较舒服"),
            (2.5, "宽松", "2.664", "段落明显变高"),
        ]
        for sp, label, measured, note in cases:
            para = Paragraph(*LINES, line_spacing=sp, font=CN, font_size=32, t2c=COLORS)
            para.move_to(frame.get_center())
            badge = VGroup(
                Text("line_spacing = ", font=MONO, font_size=19, color=YELLOW),
                Text(str(sp), font=MONO, font_size=19, color=YELLOW),
                Text("   " + label, font=CN, font_size=19, color=YELLOW),
            ).arrange(RIGHT, buff=0.05).next_to(frame, DOWN, buff=0.25)
            detail = VGroup(
                Text("实测高度 ", font=CN, font_size=16, color=GREY_A),
                Text(measured, font=MONO, font_size=16, color=GREY_A),
                Text("    " + note, font=CN, font_size=16, color=GREY_A),
            ).arrange(RIGHT, buff=0.05).next_to(badge, DOWN, buff=0.12)
            self.play(FadeIn(para, shift=UP * 0.1), FadeIn(badge), FadeIn(detail),
                      run_time=0.55)
            self.wait(1.0)
            if sp != 2.5:
                self.play(FadeOut(para), FadeOut(badge), FadeOut(detail), run_time=0.35)

        auto = VGroup(
            Text("默认值 ", font=CN, font_size=17, color=GREY_A),
            Text("line_spacing = -1", font=MONO, font_size=17, color=GREY_A),
            Text(" 是自动行距，不是零行距", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.0)
        self.play(FadeIn(auto, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
