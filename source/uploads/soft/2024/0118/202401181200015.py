from manim import *

CN = "STLiti"
MONO = "Consolas"


class OutputDirDemo(Scene):
    """输出目录名 = 高度p帧率；config.quality 是反查值，漂移后为 None。"""

    def construct(self):
        title = VGroup(
            Text("输出目录怎么命名：", font=CN, font_size=26, color=BLUE_B),
            Text("{height}p{frame_rate}", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        template = Text(
            "video_dir = {media_dir}/videos/{module_name}/{quality}",
            font=MONO, font_size=17, color=WHITE,
        ).move_to(UP * 2.45)
        self.play(FadeIn(template), run_time=0.5)

        rule = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("quality", font=MONO, font_size=15, color=GREY_B),
            Text(" = ", font=CN, font_size=15, color=GREY_B),
            Text("pixel_height", font=MONO, font_size=15, color=GREY_B),
            Text(" + ", font=CN, font_size=15, color=GREY_B),
            Text("frame_rate", font=MONO, font_size=15, color=GREY_B),
            Text(" 拼成，如 ", font=CN, font_size=15, color=GREY_B),
            Text("1080p60", font=MONO, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).move_to(UP * 1.95)
        self.play(FadeIn(rule), run_time=0.4)

        items = [
            ("-ql", "854x480 @ 15", "480p15", "low_quality", TEAL),
            ("-qm", "1280x720 @ 30", "720p30", "medium_quality", BLUE_B),
            ("-qh", "1920x1080 @ 60", "1080p60", "high_quality", GREEN_B),
            ("-qh --fps 24", "1920x1080 @ 24", "1080p24", "None", GOLD),
        ]
        ys = [1.2, 0.32, -0.56, -1.44]
        for (cmd, res, dname, qual, col), y in zip(items, ys):
            bg = RoundedRectangle(
                width=10.8, height=0.72, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([0, y, 0])
            parts = VGroup(
                Text(cmd, font=MONO, font_size=18, color=col),
                Text(res, font=MONO, font_size=16, color=WHITE),
                VGroup(
                    Text("目录 ", font=CN, font_size=14, color=GREY_B),
                    Text(dname, font=MONO, font_size=17, color=col),
                ).arrange(RIGHT, buff=0.04),
                VGroup(
                    Text("quality=", font=MONO, font_size=13, color=GREY_B),
                    Text(qual, font=MONO, font_size=13, color=col),
                ).arrange(RIGHT, buff=0.04),
            ).arrange(RIGHT, buff=0.55).move_to(bg.get_center())
            self.play(FadeIn(VGroup(bg, parts), shift=RIGHT * 0.25), run_time=0.45)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("config.quality", font=MONO, font_size=15, color=YELLOW),
            Text(" 是反查表，", font=CN, font_size=15, color=YELLOW),
            Text("-r", font=MONO, font_size=15, color=YELLOW),
            Text(" 或 ", font=CN, font_size=15, color=YELLOW),
            Text("--fps", font=MONO, font_size=15, color=YELLOW),
            Text(" 一改就不匹配任何档位，返回 ", font=CN, font_size=15, color=YELLOW),
            Text("None", font=MONO, font_size=15, color=YELLOW),
            Text("，但目录名照算。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.58)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.1)
