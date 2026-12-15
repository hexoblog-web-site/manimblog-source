from manim import *

CN = "STLiti"
def cn(t, s=22, c=WHITE):
    return Text(t, font=CN, font_size=s, color=c)

class IndicateDemo(Scene):
    def construct(self):
        title = cn("Indicate：缩放闪烁强调", 28).to_edge(UP)
        words = ["注意力", "关键点", "结论"]
        group = VGroup(*[cn(w, 36) for w in words]).arrange(RIGHT, buff=0.8)
        self.add(title, group)
        for w in group:
            self.play(Indicate(w, scale_factor=1.3, color=YELLOW), run_time=2)
        self.wait(1.5)
