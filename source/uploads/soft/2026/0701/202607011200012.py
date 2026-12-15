from manim import *
from manim.utils.rate_functions import linear

CN = "STLiti"
MONO = "Consolas"


class PathArcDemo(Scene):
    """0.22.1 实测：path_arc 通过 .animate(path_arc=...) 传入，正角向下弯。"""

    def construct(self):
        header = VGroup(
            Text("弧线路径：", font=CN, font_size=28, color=YELLOW),
            Text("path_arc", font=MONO, font_size=26, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        sub = Text("0.22.1 传法：animate(path_arc=角度).移动方法()", font=CN,
                   font_size=17, color=GREY_B).next_to(header, DOWN, buff=0.28)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.6)

        startx = LEFT * 4.5
        shift = RIGHT * 9.0
        rail = Line(startx + UP * 0.8, startx + shift + UP * 0.8,
                    color=GREY_B, stroke_width=1.5)
        self.play(FadeIn(rail), run_time=0.4)

        def dot_at(x, y, col):
            return Dot(x * RIGHT + y * UP, color=col, radius=0.15)

        tags = VGroup()
        dots = VGroup()
        anims = []
        configs = [
            ("0", BLUE, 0),
            ("PI/2", TEAL, PI / 2),
            ("-PI/2", ORANGE, -PI / 2),
        ]
        for i, (name, col, arc) in enumerate(configs):
            y = 1.9 - i * 1.9
            d = dot_at(-4.5, y, col)
            lab = VGroup(
                Text("path_arc=", font=CN, font_size=14, color=col),
                Text(name, font=MONO, font_size=14, color=col),
            ).arrange(RIGHT, buff=0.05).next_to(d, UP, buff=0.2)
            dots.add(d)
            tags.add(lab)
            if arc == 0:
                anims.append(ApplyMethod(d.shift, shift, rate_func=linear))
            else:
                anims.append(d.animate(path_arc=arc, rate_func=linear).shift(shift))

        self.play(FadeIn(dots), FadeIn(tags), run_time=0.5)
        self.play(*anims, run_time=3.5)

        foot = VGroup(
            Text("实测：path_arc=PI 中点落在 (0,-2)，正角向下弯，负角向上弯", font=CN,
                 font_size=15, color=GOLD),
        ).arrange(RIGHT).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
