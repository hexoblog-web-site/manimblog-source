from manim import *
import os

SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="240" height="160" viewBox="0 0 240 160">
<rect id="box" x="20" y="20" width="200" height="120" rx="16" fill="none" stroke="#ffffff" stroke-width="5"/>
<line id="line" x1="40" y1="80" x2="200" y2="80" stroke="#ffffff" stroke-width="4"/>
</svg>"""

class SvgPartsDemo(Scene):
    def construct(self):
        with open("_tmp_parts.svg", "w", encoding="utf-8") as f:
            f.write(SVG)
        icon = SVGMobject("_tmp_parts.svg")
        self.play(Create(icon), run_time=1.5)
        for part in icon.submobjects:
            self.play(part.animate.set_color(YELLOW), run_time=0.4)
        self.wait(1.5)
        os.remove("_tmp_parts.svg")
