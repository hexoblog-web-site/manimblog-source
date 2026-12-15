from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArrowFamilyOverview(Scene):
    """四个箭头类并排，并给出真实的继承链。"""

    def construct(self):
        title = Text("带箭头的直线", font=CN, font_size=38, color=BLUE_B)
        title.to_edge(UP, buff=0.42)
        sub = Text("默认尖端是实心三角，不是空心", font=CN, font_size=21, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.9)

        ys = [1.62, 0.56, -0.5, -1.56]
        items = [
            ("Arrow", "起点终点都自己定", Arrow(ORIGIN, 4.1 * RIGHT, color=YELLOW)),
            ("DoubleArrow", "两头都有尖", DoubleArrow(ORIGIN, 4.1 * RIGHT, color=GREEN)),
            ("LabeledArrow", "线上挂一个标签", LabeledArrow(label="a", start=ORIGIN,
                                                        end=4.1 * RIGHT, color=BLUE)),
            ("Vector", "只给方向，起点在原点", Vector([4.0, 0.48], color=ORANGE)),
        ]

        rows = VGroup()
        for (name, note, mob), y in zip(items, ys):
            mob.shift(LEFT * 4.95 + UP * y)
            nm = Text(name, font=MONO, font_size=23, color=mob.get_color())
            nm.move_to(UP * (y + 0.16), aligned_edge=LEFT).shift(LEFT * 0.35)
            nt = Text(note, font=CN, font_size=19, color=GREY_B)
            nt.next_to(nm, DOWN, buff=0.06, aligned_edge=LEFT)
            rows.add(VGroup(mob, nm, nt))
        rows.shift(RIGHT * 1.65)

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), FadeIn(r[2]), run_time=0.7)
        self.wait(0.5)
        self.play(FadeOut(sub), FadeOut(rows), run_time=0.5)

        # 真实继承链
        chain_title = Text("真实的继承链", font=CN, font_size=28, color=TEAL)
        chain_title.move_to(UP * 2.75)
        self.play(FadeIn(chain_title), run_time=0.5)

        def node(txt, col, x, y):
            t = Text(txt, font=MONO, font_size=21, color=col)
            box = SurroundingRectangle(t, color=col, buff=0.18, corner_radius=0.08, stroke_width=2)
            return VGroup(box, t).move_to(RIGHT * x + UP * y)

        larrow = node("LabeledArrow", BLUE, -3.5, 1.42)
        lline = node("LabeledLine", TEAL, -3.5, 0.52)
        darrow = node("DoubleArrow", GREEN, 2.5, 0.52)
        vec = node("Vector", ORANGE, 5.75, -0.48)
        arrow = node("Arrow", YELLOW, 0.65, -0.48)
        line = node("Line", GREY_B, 0.65, -1.45)

        self.play(FadeIn(lline), FadeIn(arrow), FadeIn(line), run_time=0.5)
        self.play(Create(Arrow(arrow.get_bottom(), line.get_top(), buff=0.06,
                              color=GREY_B, stroke_width=2.5)), run_time=0.4)
        self.play(FadeIn(larrow), FadeIn(darrow), FadeIn(vec), run_time=0.5)

        self.play(Create(Arrow(larrow.get_bottom(), lline.get_top(), buff=0.06,
                              color=GREY_B, stroke_width=2.5)), run_time=0.4)
        self.play(Create(Arrow(lline.get_right(), arrow.get_corner(UL) + RIGHT * 0.12,
                              buff=0.08, color=GREY_B, stroke_width=2.5)), run_time=0.45)
        self.play(Create(Arrow(darrow.get_left(), arrow.get_corner(UR) + LEFT * 0.12,
                              buff=0.08, color=GREY_B, stroke_width=2.5)), run_time=0.45)
        self.play(Create(Arrow(vec.get_left(), arrow.get_right(), buff=0.1,
                              color=GREY_B, stroke_width=2.5)), run_time=0.45)

        tip = Text("LabeledLine 继承 Line，不继承 Arrow", font=CN, font_size=21, color=RED_B)
        tip.move_to(DOWN * 2.35)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
