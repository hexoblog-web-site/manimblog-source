from manim import *

CN = "STLiti"
MONO = "Consolas"


class CreateFamily(Scene):
    """创建销毁：Create->ShowPartial；Uncreate 继承 Create；Write/Unwrite->DrawBorderThenFill。"""

    def construct(self):
        title = VGroup(
            Text("创建与销毁：", font=CN, font_size=28, color=BLUE_B),
            Text("Create / Uncreate / Write / Unwrite", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        items = [
            ("Create", "ShowPartial -> Animation", RED_B),
            ("Uncreate", "subclass of Create / remover", TEAL),
            ("Write", "DrawBorderThenFill", GOLD),
            ("Unwrite", "subclass of Write / reverse", PURPLE),
        ]
        cards = VGroup()
        for i, (name, note, col) in enumerate(items):
            x = -4.95 + i * 3.3
            bg = RoundedRectangle(
                width=3.05, height=1.05, corner_radius=0.1,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, 1.95, 0])
            nm = Text(name, font=MONO, font_size=19, color=col).move_to([x, 2.18, 0])
            nt = Text(note, font=MONO, font_size=10.5, color=GREY_B).move_to([x, 1.78, 0])
            cards.add(VGroup(bg, nm, nt))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.25) for c in cards],
                              lag_ratio=0.18), run_time=1.4)

        sq = Square(side_length=1.4, color=RED_B).move_to([-2.0, -0.4, 0])
        self.play(Create(sq), run_time=1.4)
        self.play(Uncreate(sq), run_time=1.1)

        txt = Text("Manim", font=MONO, font_size=38, color=GOLD).move_to([2.2, -0.4, 0])
        self.play(Write(txt), run_time=1.5)
        self.play(Unwrite(txt), run_time=1.1)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("Create", font=MONO, font_size=15, color=YELLOW),
            Text(" 只描边不填充；", font=CN, font_size=15, color=YELLOW),
            Text("Write", font=MONO, font_size=15, color=YELLOW),
            Text(" 先描边后填充；", font=CN, font_size=15, color=YELLOW),
            Text("Uncreate", font=MONO, font_size=15, color=YELLOW),
            Text(" 的 ", font=CN, font_size=15, color=YELLOW),
            Text("remover=True", font=MONO, font_size=15, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
