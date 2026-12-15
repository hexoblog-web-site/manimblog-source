from manim import *
import os

SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
<circle cx="100" cy="100" r="80" fill="none" stroke="#ffffff" stroke-width="6"/>
<path d="M60 100 L100 40 L140 100 Z" fill="none" stroke="#ffffff" stroke-width="6"/>
</svg>"""

class SvgDemo(Scene):
    def construct(self):
        with open("_tmp_icon.svg", "w", encoding="utf-8") as f:
            f.write(SVG)
        icon = SVGMobject("_tmp_icon.svg")
        self.play(DrawBorderThenFill(icon), run_time=2)
        self.play(icon.animate.scale(1.5).set_color(BLUE), run_time=2)
        self.wait(1.5)
        os.remove("_tmp_icon.svg")
