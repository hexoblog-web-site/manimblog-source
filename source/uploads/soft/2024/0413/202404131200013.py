from manim import *

CN = "STLiti"
MONO = "Consolas"


class LightBackground(Scene):
    """换浅底之后，白色元素与默认黑背景块都要一起处理。"""

    def construct(self):
        self.camera.background_color = "#F2F2F2"

        title = Text("浅色底：白色元素会直接消失", font=CN, font_size=30,
                     color=BLUE_E)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        def sample(x, label, txt_color, line_color, ok):
            box = RoundedRectangle(corner_radius=0.18, width=5.3, height=1.75,
                                   stroke_color=line_color, stroke_width=2.5,
                                   fill_color=WHITE, fill_opacity=1)
            txt = Text(label, font=CN, font_size=23, color=txt_color)
            txt.move_to(box.get_center())
            mark = Text("OK" if ok else "看不见", font=CN, font_size=18,
                        color=GREEN if ok else RED)
            mark.next_to(box, DOWN, buff=0.12)
            grp = VGroup(box, txt, mark).move_to(RIGHT * x + UP * 1.35)
            return grp

        bad = sample(-3.1, "默认白色", WHITE, WHITE, False)
        good = sample(3.1, "换成深色", "#1F2937", "#1F2937", True)
        self.play(FadeIn(bad), FadeIn(good), run_time=0.7)
        self.wait(0.5)

        rule = VGroup(
            Text("换底色时，文字与描边也要跟着换", font=CN, font_size=20,
                 color=BLUE_E),
            Text("浅底用深色，深底用浅色", font=CN, font_size=19, color=GREY_D),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 0.05)
        self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.5)

        t1 = Text("默认黑底块", font=CN, font_size=22, color=WHITE)
        br1 = BackgroundRectangle(t1, buff=0.12)
        t1.add_to_back(br1)
        b1 = VGroup(t1, Text("BackgroundRectangle(t)", font=MONO, font_size=16,
                             color=RED)).arrange(DOWN, buff=0.16)
        b1.move_to(LEFT * 3.1 + DOWN * 1.55)

        t2 = Text("指定白底块", font=CN, font_size=22, color="#1F2937")
        br2 = BackgroundRectangle(t2, color=WHITE, buff=0.12)
        t2.add_to_back(br2)
        b2 = VGroup(t2, Text("color=WHITE", font=MONO, font_size=16,
                             color=GREEN)).arrange(DOWN, buff=0.16)
        b2.move_to(RIGHT * 3.1 + DOWN * 1.55)

        self.play(FadeIn(b1), FadeIn(b2), run_time=0.7)
        self.wait(0.5)

        tip = VGroup(
            Text("背景块默认取 config.background_color，不是相机当前底色", font=CN,
                 font_size=18, color=RED),
            Text("实测默认值：#000000，opacity=0.75", font=CN, font_size=17,
                 color=GREY_D),
        ).arrange(DOWN, buff=0.1).move_to(DOWN * 3.15)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
