from manim import *

CN = "STLiti"
MONO = "Consolas"


class ComboFlash(Scene):
    """组合闪烁：Circumscribe 圈出 + Indicate 缩放变色 + Flash 放射。"""

    def construct(self):
        header = VGroup(
            Text("组合闪烁：", font=CN, font_size=27, color=PINK),
            Text("Flash + Circumscribe + Indicate", font=MONO, font_size=18, color=PINK),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        target = RoundedRectangle(corner_radius=0.2, height=1.6, width=3.6,
                                  color=BLUE, stroke_width=3).move_to(LEFT * 2.6 + UP * 0.3)
        ttext = Text("重点", font=CN, font_size=36, color=BLUE).move_to(target.get_center())
        self.play(FadeIn(target), FadeIn(ttext), run_time=0.5)

        steps = [
            ("Circumscribe", "圈出轮廓", RED),
            ("Indicate", "缩放变色", YELLOW),
            ("Flash", "放射线条", GOLD),
        ]
        labels = VGroup()
        for j, (name, desc, col) in enumerate(steps):
            lab = VGroup(
                Text(name, font=MONO, font_size=17, color=col),
                Text("：", font=CN, font_size=17, color=col),
                Text(desc, font=CN, font_size=17, color=col),
            ).arrange(RIGHT, buff=0.06).move_to(RIGHT * 3.0 + UP * (1.0 - j * 0.9))
            labels.add(lab)
        self.play(FadeIn(labels), run_time=0.5)

        self.play(Circumscribe(target, shape=Circle, color=RED, run_time=0.8), run_time=0.8)
        self.play(Indicate(ttext, color=YELLOW, run_time=0.6), run_time=0.6)
        self.play(Flash(target, num_lines=24, color=GOLD,
                        line_length=0.5, flash_radius=0.3, run_time=0.6), run_time=0.6)

        cap = Text("圈出 → 强调 → 放射，三步叠加更醒目", font=CN,
                   font_size=18, color=GOLD).move_to(DOWN * 3.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
