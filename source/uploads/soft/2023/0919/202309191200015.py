from manim import *

CN = "STLiti"
MONO = "Consolas"


class AddRemoveDemo(Scene):
    """add/remove 显式管理场景对象；FadeOut 是 remover，清场时自动移除。"""

    def construct(self):
        title = VGroup(
            Text("add 与 remove", font=CN, font_size=32, color=BLUE_B),
            Text("self.add(m) / self.remove(m)", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.5)

        box = Square(side_length=1.3, color=YELLOW).set_fill(YELLOW, 0.2)
        box.move_to([-5.4, 1.4, 0])
        self.add(box)
        self.play(FadeIn(box), run_time=0.4)

        steps = [
            ("self.add(box)", "对象进入 scene.mobjects", TEAL),
            ("self.remove(box)", "对象离开场景，但仍可复用", GOLD),
            ("FadeOut(box)", "remover：finish 后自动 remove", RED_B),
            ("self.add(box)", "对象还在，可以重新显示", BLUE_B),
        ]
        cards = VGroup()
        for i, (code, note_text, col) in enumerate(steps):
            y = 1.9 - i * 1.35
            bg = RoundedRectangle(
                width=8.4, height=1.0, corner_radius=0.1,
                stroke_color=col, stroke_width=1.3,
                fill_color=col, fill_opacity=0.07,
            ).move_to([2.6, y, 0])
            pair = VGroup(
                Text(code, font=MONO, font_size=15, color=col),
                Text("  " + note_text, font=CN, font_size=14, color=GREY_B),
            ).arrange(RIGHT, buff=0.05).move_to([2.6, y, 0])
            cards.add(VGroup(bg, pair))
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.25) for c in cards],
                              lag_ratio=0.2), run_time=1.6)

        self.play(box.animate.move_to([-5.4, -0.4, 0]), run_time=0.5)
        self.remove(box)
        self.wait(0.3)
        self.add(box)
        self.play(FadeOut(box), run_time=0.5)
        self.wait(0.3)
        self.add(box)
        self.play(FadeIn(box), run_time=0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("remove", font=MONO, font_size=15, color=GREY_B),
            Text(" 不等于销毁；", font=CN, font_size=15, color=GREY_B),
            Text("FadeOut", font=MONO, font_size=15, color=GREY_B),
            Text(" 只是自动帮你 remove。", font=CN,
                 font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to([0, -3.35, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.8)
