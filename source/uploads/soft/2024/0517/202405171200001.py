from manim import *

CN = "STLiti"
MONO = "Consolas"


class RateFuncCompare(Scene):
    """同一段数值变化，不同 rate_func 决定滑动条的节奏。"""

    def construct(self):
        specs = [("linear", linear), ("smooth", smooth), ("rush_into", rush_into)]
        rows, trackers = VGroup(), []
        for name, rf in specs:
            t = ValueTracker(0)
            trackers.append((t, rf))
            bar = Rectangle(width=0.1, height=0.4, color=YELLOW, fill_opacity=0.8)
            bar.add_updater(lambda m, tt=t: m.set_width(0.1 + tt.get_value() * 6))
            lab = Text(name, font=MONO, font_size=20)
            rows.add(VGroup(lab, bar).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.6)
        self.add(rows)
        # 三支 tracker 同时跑完，各自节奏不同
        self.play(*[t.animate.set_value(1).set(rate_func=rf)
                    for t, rf in trackers], run_time=2.5)
        self.wait(0.5)
