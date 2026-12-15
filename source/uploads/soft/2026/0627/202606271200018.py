from manim import *

CN = "STLiti"
MONO = "Consolas"


class FullOverview(Scene):
    """综合可视化：相交 / 平行 / 重合 三种位置关系并列对照。"""

    def construct(self):
        header = VGroup(
            Text("综合可视化：", font=CN, font_size=28, color=BLUE_B),
            Text("相交 / 平行 / 重合", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        def column(cx, title, tcol, cond_parts, result, rcol, kind):
            if kind == "cross":
                a = Line([cx - 0.9, 0.7, 0], [cx + 0.9, 1.9, 0], color=RED).set_stroke(width=4)
                b = Line([cx - 0.9, 1.9, 0], [cx + 0.9, 0.7, 0], color=BLUE).set_stroke(width=4)
                shape = VGroup(a, b, Dot([cx, 1.3, 0], color=YELLOW, radius=0.09))
            elif kind == "parallel":
                a = Line([cx - 0.9, 1.0, 0], [cx + 0.9, 1.0, 0], color=RED).set_stroke(width=4)
                b = Line([cx - 0.9, 1.6, 0], [cx + 0.9, 1.6, 0], color=BLUE).set_stroke(width=4)
                shape = VGroup(a, b)
            else:
                a = Line([cx - 0.9, 1.3, 0], [cx + 0.9, 1.3, 0], color=RED).set_stroke(width=8)
                b = Line([cx - 0.9, 1.3, 0], [cx + 0.9, 1.3, 0], color=BLUE).set_stroke(width=3)
                shape = VGroup(a, b)
            title_t = Text(title, font=CN, font_size=21, color=tcol).move_to([cx, 0.2, 0])
            cond_t = VGroup(*[
                Text(txt, font=f, font_size=14, color=GOLD) for txt, f in cond_parts
            ]).arrange(RIGHT, buff=0.04).move_to([cx, -0.5, 0])
            result_t = Text(result, font=CN, font_size=17, color=rcol).move_to([cx, -1.2, 0])
            return VGroup(shape, title_t, cond_t, result_t)

        c1 = column(-4.4, "相交", BLUE_B, [("D != 0", MONO)], "唯一交点", GREEN, "cross")
        c2 = column(0.0, "平行", BLUE_B, [("D = 0", MONO)], "无交点", MAROON, "parallel")
        c3 = column(4.4, "重合", BLUE_B,
                    [("D = 0 ", MONO), ("且成比例", CN)], "无穷多交点", MAROON, "coincide")
        self.play(FadeIn(c1), FadeIn(c2), FadeIn(c3), run_time=1.0)

        tree = VGroup(
            Text("判定顺序：", font=CN, font_size=16, color=YELLOW),
            Text("D != 0 -> 相交；D = 0 -> 再看系数是否成比例，成比例则重合，否则平行",
                 font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 2.9)
        self.play(FadeIn(tree), run_time=0.7)

        foot = VGroup(
            Text("实测：", font=CN, font_size=14, color=TEAL),
            Text("line_intersection", font=MONO, font_size=14, color=TEAL),
            Text(" 只处理相交；平行与重合都抛 ", font=CN, font_size=14, color=TEAL),
            Text("ValueError", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.5)
        self.play(FadeIn(foot), run_time=0.6)
        self.wait(1.6)
