from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontGallery(Scene):
    """同一个字，四种字体；字体里没有的字形会变成白方块。"""

    def construct(self):
        title = VGroup(
            Text("font", font=MONO, font_size=34, color=BLUE_B),
            Text(" 决定字形，也决定有没有字形", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rows = [
            ("STLiti", "隶书，笔画扁", TEAL, False),
            ("Microsoft YaHei", "黑体，最稳", GREEN, False),
            ("KaiTi", "楷体，像手写", ORANGE, False),
            ("Consolas", "等宽，不含中文", RED_B, True),
        ]

        y = 1.85
        for fname, note, col, broken in rows:
            lab = Text(fname, font=MONO, font_size=17, color=col)
            lab.move_to(LEFT * 6.3 + UP * y, aligned_edge=LEFT)

            sample = Text("中文字体测试", font=fname, font_size=34, color=WHITE)
            sample.move_to(LEFT * 2.4 + UP * y, aligned_edge=LEFT)

            nt = Text(note, font=CN, font_size=17, color=col)
            nt.move_to(RIGHT * 2.2 + UP * y, aligned_edge=LEFT)

            self.play(FadeIn(lab), FadeIn(sample), FadeIn(nt), run_time=0.6)
            if broken:
                frame = SurroundingRectangle(sample, color=RED_B, buff=0.12,
                                             stroke_width=1.6)
                self.play(Create(frame), run_time=0.5)
                bad = Text("没有字形，画成方块", font=CN, font_size=16, color=RED_B)
                bad.next_to(frame, DOWN, buff=0.3, aligned_edge=LEFT)
                self.play(FadeIn(bad), run_time=0.4)
            y -= 1.05

        note = Text("字体里缺哪个字，Pango 就画 .notdef —— 一坨白方块", font=CN,
                    font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
