from manim import *

CN = "STLiti"
MONO = "Consolas"

BG = "#DCE9F7"


class AlphaShowdown(Scene):
    """默认 png 不透明，贴到浅色底上会带一块黑；--transparent 才干净。"""

    def construct(self):
        title = VGroup(
            Text("png", font=MONO, font_size=34, color=BLUE_B),
            Text(" 默认带一块黑底", font=CN, font_size=34, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rows = [
            ("-s", "自带黑底", "黑底露出来", "alpha 255", RED_B, True),
            ("-s --transparent", "背景全透明", "和背景融在一起", "alpha 0", GREEN, False),
        ]

        cy = 1.42
        for cmd, verdict, inner_note, alpha, col, opaque in rows:
            panel = RoundedRectangle(width=8.9, height=1.72, corner_radius=0.14,
                                     fill_color=BG, fill_opacity=1,
                                     stroke_color=GREY_B, stroke_width=1.5)
            panel.move_to(RIGHT * 0.45 + UP * cy)

            lab = Text(cmd, font=MONO, font_size=19, color=col)
            lab.move_to(LEFT * 6.5 + UP * (cy + 0.2), aligned_edge=LEFT)
            vd = Text(verdict, font=CN, font_size=21, color=col)
            vd.next_to(lab, DOWN, buff=0.2, aligned_edge=LEFT)

            note = Text(inner_note, font=CN, font_size=20, color=col)
            note.move_to(panel.get_left() + RIGHT * 0.45, aligned_edge=LEFT)

            stage_c = panel.get_center() + RIGHT * 2.9 + UP * 0.2
            shapes = VGroup(
                Square(side_length=0.78, stroke_color=BLUE, stroke_width=2.5),
                Circle(radius=0.42, stroke_color=YELLOW, stroke_width=2.5,
                       fill_color=YELLOW, fill_opacity=0.26),
            ).move_to(stage_c)

            self.play(Create(panel), FadeIn(lab), FadeIn(vd), run_time=0.65)

            if opaque:
                black = Rectangle(width=1.95, height=1.12,
                                  fill_color=BLACK, fill_opacity=1,
                                  stroke_width=0).move_to(stage_c)
                self.play(FadeIn(black), run_time=0.45)
                self.play(Create(shapes[0]), Create(shapes[1]), run_time=0.65)
                frame = SurroundingRectangle(black, color=RED_B, buff=0.0,
                                             stroke_width=2.2)
                self.play(Create(frame), FadeIn(note, shift=RIGHT * 0.1),
                          run_time=0.55)
            else:
                self.play(FadeIn(shapes[0], scale=0.9),
                          FadeIn(shapes[1], scale=0.9), run_time=0.7)
                self.play(FadeIn(note, shift=RIGHT * 0.1), run_time=0.55)

            al = Text(alpha, font=MONO, font_size=15, color=GREY_C)
            al.next_to(stage_c + DOWN * 0.56, DOWN, buff=0.06)
            self.play(FadeIn(al), run_time=0.3)

            cy -= 1.98

        tail = Text("透明通道要自己开口子，默认是不给的", font=CN,
                    font_size=21, color=YELLOW)
        tail.next_to(panel, DOWN, buff=0.62)
        self.play(FadeIn(tail, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
