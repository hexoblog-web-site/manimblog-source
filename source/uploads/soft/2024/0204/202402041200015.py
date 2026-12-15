from manim import *

CN = "STLiti"
MONO = "Consolas"


class AddVsFadeInCreate(Scene):
    """0.22.1 实跑：self.add 瞬时入场景；play(FadeIn/Create) 用 run_time 逐帧动画入场景。"""

    def construct(self):
        title = VGroup(
            Text("显示差异：", font=CN, font_size=31, color=BLUE_B),
            Text("self.add vs play(FadeIn / Create)", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        steps = VGroup(
            VGroup(Text("self.add", font=MONO, font_size=14, color=TEAL),
                   Text(" 瞬时", font=CN, font_size=14, color=TEAL)
                   ).arrange(RIGHT, buff=0.06),
            VGroup(Text("play(FadeIn)", font=MONO, font_size=14, color=GOLD),
                   Text(" 淡入", font=CN, font_size=14, color=GOLD)
                   ).arrange(RIGHT, buff=0.06),
            VGroup(Text("play(Create)", font=MONO, font_size=14, color=RED),
                   Text(" 描边", font=CN, font_size=14, color=RED)
                   ).arrange(RIGHT, buff=0.06),
        ).arrange(RIGHT, buff=0.5).move_to(UP * 2.5)
        self.play(LaggedStart(*[FadeIn(st) for st in steps], lag_ratio=0.15), run_time=0.6)

        # 1) self.add：无动画，立即满不透明度
        sq = Square(side_length=1.3, fill_color=TEAL, fill_opacity=0.6,
                    stroke_width=3, color=TEAL).shift(LEFT * 4.2 + DOWN * 0.3)
        self.add(sq)
        c1 = VGroup(Text("scene.mobjects=", font=MONO, font_size=13, color=TEAL),
                    Text("1", font=MONO, font_size=13, color=TEAL),
                    Text("  stroke=1.00", font=MONO, font_size=13, color=TEAL)
                    ).arrange(RIGHT, buff=0.03).next_to(sq, DOWN, buff=0.35)
        self.play(FadeIn(c1), run_time=0.35)
        self.wait(0.5)

        # 2) FadeIn：Transform 淡入，结束时才满不透明度
        ci = Circle(radius=0.7, fill_color=GOLD, fill_opacity=0.6,
                    stroke_width=3, color=GOLD).shift(DOWN * 0.3)
        self.play(FadeIn(ci), run_time=1.0)
        c2 = VGroup(Text("FadeIn 是 ", font=CN, font_size=13, color=GOLD),
                    Text("Transform", font=MONO, font_size=13, color=GOLD),
                    ).arrange(RIGHT, buff=0.04).next_to(ci, DOWN, buff=0.4)
        self.play(FadeIn(c2), run_time=0.35)

        # 3) Create：逐帧画贝塞尔点
        tri = Triangle(color=RED, stroke_width=4).shift(RIGHT * 4.2 + DOWN * 0.3)
        self.play(Create(tri), run_time=1.0)
        c3 = VGroup(Text("Create: points ", font=MONO, font_size=13, color=RED),
                    Text("4→20→32", font=MONO, font_size=13, color=RED),
                    ).arrange(RIGHT, buff=0.04).next_to(tri, DOWN, buff=0.4)
        self.play(FadeIn(c3), run_time=0.35)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=GREY_B),
            Text("Create(", font=MONO, font_size=14, color=GREY_B),
            Text("裸 Mobject", font=CN, font_size=14, color=RED),
            Text(") 构造即 ", font=CN, font_size=14, color=GREY_B),
            Text("TypeError", font=MONO, font_size=14, color=RED),
            Text("；FadeIn 的 MRO 为 ", font=CN, font_size=14, color=GREY_B),
            Text("FadeIn→_Fade→Transform", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.15)
        self.play(FadeIn(note), run_time=0.45)
        self.wait(1.5)
