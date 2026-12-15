from manim import *

CN = "STLiti"
MONO = "Consolas"


class WaitRhythm(Scene):
    """wait 控制停顿；默认 1.0 秒，且每次 wait 会往场景塞一个占位对象。"""

    def construct(self):
        title = VGroup(
            Text("wait 的节奏", font=CN, font_size=32, color=BLUE_B),
            VGroup(
                Text("wait(duration=1.0)", font=MONO, font_size=17, color=BLUE_B),
                Text("  默认一秒", font=CN, font_size=17, color=BLUE_B),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.5)

        rows = []
        for i, (lab, dur, col) in enumerate([
            ("0.2 秒", 0.2, TEAL),
            ("0.6 秒", 0.6, GOLD),
            ("默认 1.0 秒", None, RED_B),
        ]):
            y = 1.9 - i * 1.55
            track = Line([-5.6, y, 0], [2.4, y, 0],
                         stroke_color=GREY_B, stroke_width=2)
            marker = Dot(color=col, radius=0.18).move_to([-5.6, y, 0])
            text = VGroup(
                Text("wait(", font=MONO, font_size=15, color=col),
                Text("默认" if dur is None else ("%.1f" % dur),
                     font=CN if dur is None else MONO,
                     font_size=15, color=col),
                Text(")", font=MONO, font_size=15, color=col),
                Text("  " + lab, font=CN, font_size=15, color=col),
            ).arrange(RIGHT, buff=0.03).move_to([4.9, y, 0])
            self.add(track, marker, text)
            self.play(marker.animate.shift(RIGHT * 8.0),
                      run_time=(1.0 if dur is None else dur),
                      rate_func=linear)
            rows.append((marker, col))

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("wait()", font=MONO, font_size=15, color=GREY_B),
            Text(" 每秒推进一帧计数；", font=CN,
                 font_size=15, color=GREY_B),
            Text("mobjects", font=MONO, font_size=15, color=GREY_B),
            Text(" 每次 +1 是占位对象。", font=CN,
                 font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.02).move_to([0, -3.35, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.8)
