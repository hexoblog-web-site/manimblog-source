from manim import *

CN = "STLiti"
MONO = "Consolas"


class CornersEach(Scene):
    """corner_radius 传列表，可以给每个角不同的半径。"""

    def construct(self):
        title = VGroup(
            Text("corner_radius", font=MONO, font_size=32, color=BLUE_B),
            Text(" 还可以给一串值", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rr = RoundedRectangle(width=6, height=3, corner_radius=[0.9, 0.2],
                              color=TEAL)
        rr.move_to(UP * 0.45)
        self.play(Create(rr), run_time=1.2)

        # 四个角上标出各自拿到的半径
        marks = [
            (rr.get_corner(UL), "0.9", TEAL),
            (rr.get_corner(UR), "0.2", ORANGE),
            (rr.get_corner(DR), "0.9", TEAL),
            (rr.get_corner(DL), "0.2", ORANGE),
        ]
        for corner, txt, col in marks:
            d = np.sign(corner - rr.get_center())
            t = Text(txt, font=MONO, font_size=19, color=col)
            t.move_to(corner - d * 0.62)
            self.play(FadeIn(t, scale=1.2), run_time=0.4)

        code = Text("corner_radius=[0.9, 0.2]", font=MONO, font_size=18,
                    color=GREY_A)
        code.move_to(DOWN * 1.5)
        self.play(FadeIn(code, shift=UP * 0.1), run_time=0.6)

        tip = Text("从左上角起顺时针，一个角一个值，不够长就循环",
                   font=CN, font_size=18, color=YELLOW)
        tip.move_to(DOWN * 2.15)
        self.play(FadeIn(tip), run_time=0.6)

        tip2 = Text("负值画的是凹角（第 5 支演示）", font=CN, font_size=17,
                    color=GREY_A)
        tip2.move_to(DOWN * 2.75)
        self.play(FadeIn(tip2), run_time=0.5)
        self.wait(2.2)
