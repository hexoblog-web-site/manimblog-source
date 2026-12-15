from manim import *

CN = "STLiti"
MONO = "Consolas"


class UnderlineSwitch(Scene):
    """下划线三参数：include_underline / match_underline_width_to_text / underline_buff。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("下划线开关：", font=CN, font_size=28, color=BLUE_B),
            Text("include_underline", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 默认：带下划线
        t1 = Title("Default", font_size=26).move_to(UP * 2.6)
        c1 = Text("默认：include_underline=True", font=MONO, font_size=15, color=TEAL).move_to(UP * 1.85)
        self.play(FadeIn(t1), FadeIn(c1), run_time=0.7)

        # 关掉下划线
        t2 = Title("No underline", include_underline=False, font_size=26).move_to(UP * 1.05)
        c2 = Text("include_underline=False", font=MONO, font_size=15, color=TEAL).move_to(UP * 0.3)
        self.play(FadeIn(t2), FadeIn(c2), run_time=0.7)

        # 下划线匹配文字宽
        t3 = Title("Match", match_underline_width_to_text=True, font_size=26).move_to(DOWN * 0.5)
        c3 = Text("match_underline_width_to_text=True", font=MONO, font_size=15, color=GOLD).move_to(DOWN * 1.25)
        self.play(FadeIn(t3), FadeIn(c3), run_time=0.7)

        # 加大下划线与文字间隔
        t4 = Title("Big buff", underline_buff=0.8, font_size=26).move_to(DOWN * 2.05)
        c4 = Text("underline_buff=0.8", font=MONO, font_size=15, color=GOLD).move_to(DOWN * 2.8)
        self.play(FadeIn(t4), FadeIn(c4), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("include_underline", font=MONO, font_size=14, color=YELLOW),
            Text(" 开关；", font=CN, font_size=14, color=YELLOW),
            Text("match_underline_width_to_text", font=MONO, font_size=13, color=YELLOW),
            Text(" 匹配文字宽；", font=CN, font_size=14, color=YELLOW),
            Text("underline_buff", font=MONO, font_size=14, color=YELLOW),
            Text(" 控间距", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
