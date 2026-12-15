from manim import *

CN = "STLiti"
MONO = "Consolas"


class AlphaOutput(Scene):
    """半透明背景不是换个颜色，而是保留 alpha 通道并改用 MOV。"""

    def construct(self):
        title = VGroup(
            Text("透明背景", font=CN, font_size=31, color=BLUE_B),
            Text("  多一个 alpha 通道", font=CN, font_size=31, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.7)

        code = VGroup(
            Text("config.background_opacity = 0.5", font=MONO, font_size=21,
                 color=YELLOW),
            Text("config.format = \"auto\"   ->   .mov", font=MONO, font_size=19,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.16).move_to(UP * 1.75)
        self.play(FadeIn(code, shift=UP * 0.1), run_time=0.6)

        # 棋盘格：模拟导出后放到任意底图上的效果
        board = VGroup()
        cell = 0.55
        for r in range(4):
            for c in range(12):
                sq = Square(side_length=cell, stroke_width=0).set_fill(
                    "#D7DDE7" if (r + c) % 2 == 0 else "#F7F9FC", opacity=1
                )
                sq.move_to(RIGHT * ((c - 5.5) * cell) + UP * ((1.5 - r) * cell))
                board.add(sq)
        board.move_to(DOWN * 0.35)
        self.play(LaggedStart(*[FadeIn(s) for s in board], lag_ratio=0.01),
                  run_time=0.8)

        circ = Circle(radius=0.85, color=RED, stroke_width=3,
                      fill_color=RED, fill_opacity=0.5)
        circ.move_to(board.get_center())
        lab = Text("半透明圆", font=CN, font_size=22, color="#1F2937")
        lab.move_to(board.get_center())
        self.play(FadeIn(circ), FadeIn(lab), run_time=0.6)

        note = VGroup(
            Text("实测导出的 MOV 帧像素：", font=CN, font_size=18, color=GREY_A),
            Text("(252, 98, 85, 127)", font=MONO, font_size=19, color=RED),
            Text("最后一个 127 就是 alpha，不是 255", font=CN, font_size=18,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.1).move_to(DOWN * 2.15)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)

        tip = Text("opacity = 1 才走 MP4；小于 1 时 auto 选 MOV", font=CN,
                   font_size=18, color=YELLOW)
        tip.move_to(DOWN * 3.25)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
