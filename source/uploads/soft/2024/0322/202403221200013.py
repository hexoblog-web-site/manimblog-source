from manim import *

CN = "STLiti"
MONO = "Consolas"


class PathArc(Scene):
    """path_arc 只改变移动轨迹：0 直线，正数/负数向两侧弯。"""

    def construct(self):
        title = VGroup(
            Text("路径也可以弯", font=CN, font_size=32, color=BLUE_B),
            Text("  path_arc", font=MONO, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        specs = [
            (0.0, GREEN, "path_arc = 0", "直线"),
            (0.9, BLUE, "path_arc = 0.9", "向上弯"),
            (-0.9, MAROON, "path_arc = -0.9", "向下弯"),
        ]
        starts, ends, traces = [], [], []
        for i, (arc, col, code, note) in enumerate(specs):
            y = 1.5 - i * 1.5
            start = Dot(LEFT * 4.0 + UP * y, color=col, radius=0.09)
            end = Dot(RIGHT * 4.0 + UP * y, color=col, radius=0.09)
            trace = TracedPath(start.get_center, stroke_color=col, stroke_width=3)
            starts.append(start)
            ends.append(end)
            traces.append(trace)
            self.add(start, end, trace)
            label = VGroup(
                Text(code, font=MONO, font_size=16, color=col),
                Text("  " + note, font=CN, font_size=16, color=col),
            ).arrange(RIGHT, buff=0.06).next_to(start, LEFT, buff=0.2)
            self.play(FadeIn(label), run_time=0.3)

        self.play(
            *[Transform(d, e, path_arc=a)
              for (a, _, _, _), d, e in zip(specs, starts, ends)],
            run_time=2.0,
        )

        tip = VGroup(
            Text("0.22.1 没有 ", font=CN, font_size=15, color=YELLOW),
            Text("shift", font=MONO, font_size=15, color=YELLOW),
            Text(" / ", font=CN, font_size=15, color=YELLOW),
            Text("target_position", font=MONO, font_size=15, color=YELLOW),
            Text(" 参数，弯曲只走 path_arc / path_func", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.4)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
