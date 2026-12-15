from manim import *

CN = "STLiti"
MONO = "Consolas"


class OutputFormats(Scene):
    """一份动画，三种输出，以及它们真实的落盘名字。"""

    def construct(self):
        title = Text("一份动画，三种输出", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        cards = VGroup()
        data = [
            ("mp4", "--format mp4", "OutDemo.mp4", "视频，默认格式", TEAL, False),
            ("gif", "--format gif", "OutDemo_ManimCE_v0.22.1.gif", "动图，带版本后缀", ORANGE, True),
            ("png", "-s", "OutDemo_ManimCE_v0.22.1.png", "静帧，带版本后缀", PURPLE, True),
        ]
        for name, cmd, fname, note, col, suffix in data:
            big = Text(name, font=MONO, font_size=38, color=col)
            c = Text(cmd, font=MONO, font_size=19, color=GREY_A)
            n = Text(note, font=CN, font_size=18, color=GREY_B)
            f = Text(fname, font=MONO, font_size=14, color=col if suffix else GREY_A)
            inner = VGroup(big, c, n, f).arrange(DOWN, buff=0.20)
            f.shift(DOWN * 0.08)
            inner = VGroup(big, c, n, f)
            box = SurroundingRectangle(inner, color=col, buff=0.32,
                                       corner_radius=0.12, stroke_width=2)
            cards.add(VGroup(box, big, c, n, f))

        cards.arrange(RIGHT, buff=0.42).move_to(DOWN * 0.05)

        for card in cards:
            self.play(Create(card[0]), FadeIn(card[1], scale=0.85), run_time=0.6)
            self.play(FadeIn(card[2]), FadeIn(card[3]), FadeIn(card[4]), run_time=0.45)
        self.wait(0.6)

        hint = Text("后两个的名字里会插一段版本号", font=CN, font_size=20, color=YELLOW)
        hint.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(hint, shift=UP * 0.1), run_time=0.6)

        # 高亮版本号片段
        for card in cards[1:]:
            f = card[4]
            f.set_color(YELLOW)
        self.play(*[Indicate(cards[i][4], color=YELLOW, scale_factor=1.12) for i in (1, 2)],
                  run_time=1.4)
        self.wait(2.2)
