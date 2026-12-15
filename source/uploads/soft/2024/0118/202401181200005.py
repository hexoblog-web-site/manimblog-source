from manim import *

CN = "STLiti"
MONO = "Consolas"


class QualityPresets(Scene):
    """五档画质：-ql/-qm/-qh/-qp/-qk 一次改掉分辨率与帧率（0.22.1 探针实跑）。"""

    def construct(self):
        title = VGroup(
            Text("画质档位：", font=CN, font_size=28, color=BLUE_B),
            Text("-ql / -qm / -qh / -qp / -qk", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        sub = Text("实测：每档同时写入分辨率与帧率", font=CN, font_size=16, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.22)
        self.play(FadeIn(sub), run_time=0.4)

        rows = [
            ("-ql", "854 x 480", "15 fps", "480p15", TEAL),
            ("-qm", "1280 x 720", "30 fps", "720p30", BLUE_B),
            ("-qh", "1920 x 1080", "60 fps", "1080p60", GREEN_B),
            ("-qp", "2560 x 1440", "60 fps", "1440p60", GOLD),
            ("-qk", "3840 x 2160", "60 fps", "2160p60", RED_B),
        ]
        cards = VGroup()
        ys = [1.85, 0.93, 0.01, -0.91, -1.83]
        for (flag, res, fps, dname, col), y in zip(rows, ys):
            bg = RoundedRectangle(
                width=10.6, height=0.74, corner_radius=0.12,
                stroke_color=col, stroke_width=1.6,
                fill_color=col, fill_opacity=0.08,
            )
            parts = VGroup(
                Text(flag, font=MONO, font_size=22, color=col),
                Text(res, font=MONO, font_size=19, color=WHITE),
                Text(fps, font=MONO, font_size=18, color=GREY_B),
                VGroup(
                    Text("目录 ", font=CN, font_size=15, color=GREY_B),
                    Text(dname, font=MONO, font_size=17, color=col),
                ).arrange(RIGHT, buff=0.05),
            ).arrange(RIGHT, buff=0.62).move_to(bg.get_center())
            cards.add(VGroup(bg, parts).move_to([0, y, 0]))

        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in cards],
                              lag_ratio=0.16), run_time=2.0)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("pixel_width", font=MONO, font_size=15, color=YELLOW),
            Text("、", font=CN, font_size=15, color=YELLOW),
            Text("pixel_height", font=MONO, font_size=15, color=YELLOW),
            Text("、", font=CN, font_size=15, color=YELLOW),
            Text("frame_rate", font=MONO, font_size=15, color=YELLOW),
            Text(" 一次写入。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.82)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.1)
