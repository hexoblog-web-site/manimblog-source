from manim import *

CN = "STLiti"
MONO = "Consolas"


class StillFrameTrap(Scene):
    """-s 只截最后一帧；结尾是 FadeOut 就只剩一张空图。-o 还能改名字。"""

    def construct(self):
        title = VGroup(
            Text("-s", font=MONO, font_size=34, color=BLUE_B),
            Text(" 只截最后一帧", font=CN, font_size=34, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        specs = [
            (-3.05, "wait(0.3)", True, "有内容", "8125 B", GREEN),
            (3.05, "FadeOut", False, "几乎全空", "2670 B", RED_B),
        ]

        for cx, cap_code, has_content, verdict, size, col in specs:
            panel = Rectangle(width=3.6, height=2.0,
                              stroke_color=col, stroke_width=2,
                              fill_color=BLACK, fill_opacity=0.35)
            panel.move_to(RIGHT * cx + UP * 0.95)

            cap = VGroup(
                Text("结尾", font=CN, font_size=18, color=GREY_A),
                Text(" " + cap_code, font=MONO, font_size=17, color=GREY_A),
            ).arrange(RIGHT, buff=0.08)
            cap.next_to(panel, UP, buff=0.2)

            self.play(Create(panel), FadeIn(cap), run_time=0.6)

            if has_content:
                content = VGroup(
                    Square(side_length=0.92, stroke_color=BLUE, stroke_width=2.4),
                    Circle(radius=0.5, stroke_color=YELLOW, stroke_width=2.4,
                           fill_color=YELLOW, fill_opacity=0.28),
                ).move_to(panel.get_center())
                self.play(Create(content[0]), Create(content[1]), run_time=0.7)
            else:
                blank = Text("（空）", font=CN, font_size=26, color=GREY_D)
                blank.move_to(panel.get_center())
                self.play(FadeIn(blank), run_time=0.5)

            vd = Text(verdict, font=CN, font_size=21, color=col)
            vd.next_to(panel, DOWN, buff=0.16)
            sz = Text(size, font=MONO, font_size=17, color=col)
            sz.next_to(vd, DOWN, buff=0.08)
            self.play(FadeIn(vd), FadeIn(sz), run_time=0.5)

        # 文件名也能自己定
        rule = Line(LEFT * 6.6 + UP * -1.55, RIGHT * 6.6 + UP * -1.55,
                    color=GREY_D, stroke_width=1)
        self.play(Create(rule), run_time=0.4)

        long_name = Text("OutDemo_ManimCE_v0.22.1.gif", font=MONO,
                         font_size=17, color=ORANGE)
        long_name.move_to(LEFT * 5.7 + UP * -2.3, aligned_edge=LEFT)

        arrow = Arrow(long_name.get_right() + RIGHT * 0.3,
                      long_name.get_right() + RIGHT * 1.3,
                      color=GREY_B, stroke_width=2, buff=0,
                      max_tip_length_to_length_ratio=0.26)

        opt = Text("-o my_demo", font=MONO, font_size=16, color=YELLOW)
        opt.next_to(arrow, UP, buff=0.12)

        short_name = Text("my_demo.gif", font=MONO, font_size=17, color=TEAL)
        short_name.next_to(arrow, RIGHT, buff=0.22)

        note = Text("版本号后缀被顶掉", font=CN, font_size=19, color=GREY_A)
        note.next_to(short_name, RIGHT, buff=0.45)

        self.play(FadeIn(long_name, shift=RIGHT * 0.1), run_time=0.5)
        self.play(GrowArrow(arrow), FadeIn(opt), run_time=0.6)
        self.play(FadeIn(short_name, shift=RIGHT * 0.1), FadeIn(note), run_time=0.6)
        self.wait(2.4)
