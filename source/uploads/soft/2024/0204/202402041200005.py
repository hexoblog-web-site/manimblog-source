from manim import *

CN = "STLiti"
MONO = "Consolas"


class MobjectVsVMobject(Scene):
    """0.22.1 实跑：裸 Mobject 无 points 画不出东西；Circle 是 VMobject，有 32 个贝塞尔点。"""

    def construct(self):
        title = VGroup(
            Text("构造：", font=CN, font_size=31, color=BLUE_B),
            Text("Mobject() / VMobject() / Circle()", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 左：裸 Mobject 加进场景也看不见
        box = Square(side_length=2.2, color=GREY_B, stroke_width=2,
                     stroke_opacity=0.5).shift(LEFT * 4.3)
        box_lab = VGroup(
            Text("裸 Mobject", font=CN, font_size=16, color=GREY_B),
            Text(" points=0", font=MONO, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).next_to(box, DOWN, buff=0.3)
        self.play(Create(box), run_time=0.5)
        bare = Mobject()
        self.add(bare)
        self.play(FadeIn(box_lab), run_time=0.35)
        q = Text("？", font=CN, font_size=42, color=GREY_B).move_to(box.get_center())
        self.play(FadeIn(q), run_time=0.3)
        self.play(FadeOut(q), run_time=0.3)

        # 中：VMobject 子类 Circle
        circle = Circle(radius=0.9, color=TEAL, stroke_width=4).shift(ORIGIN)
        c_lab = VGroup(
            Text("Circle 是 ", font=CN, font_size=15, color=TEAL),
            Text("VMobject", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.06).next_to(circle, DOWN, buff=0.32)
        self.play(Create(circle), run_time=0.6)
        self.play(FadeIn(c_lab), run_time=0.35)

        # 右：VGroup 收纳两个子对象
        g = VGroup(
            Circle(radius=0.42, fill_color=GOLD, fill_opacity=0.8, stroke_width=2),
            Circle(radius=0.42, fill_color=RED, fill_opacity=0.8, stroke_width=2),
        ).arrange(RIGHT, buff=0.3).shift(RIGHT * 4.1)
        g_lab = VGroup(
            Text("VGroup.submobjects=", font=MONO, font_size=13, color=GOLD),
            Text("2", font=MONO, font_size=13, color=GOLD),
        ).arrange(RIGHT, buff=0.04).next_to(g, DOWN, buff=0.32)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in g], lag_ratio=0.2),
                  run_time=0.6)
        self.play(FadeIn(g_lab), run_time=0.35)

        note = VGroup(
            Text("实测：Mobject() points=", font=CN, font_size=14, color=GREY_B),
            Text("(0,3)", font=MONO, font_size=14, color=TEAL),
            Text("，", font=CN, font_size=14, color=GREY_B),
            Text("Circle().points", font=MONO, font_size=14, color=TEAL),
            Text(" 有 ", font=CN, font_size=14, color=GREY_B),
            Text("32", font=MONO, font_size=14, color=TEAL),
            Text(" 行贝塞尔控制点。", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.6)
