from manim import *

CN = "STLiti"
def cn(t, s=22, c=WHITE):
    return Text(t, font=CN, font_size=s, color=c)

class EmphasisComboDemo(Scene):
    def construct(self):
        title = cn("先圈定范围，再点出关键词", 26).to_edge(UP)
        line1 = cn("注意力要放在关键结论上", 34)
        line2 = cn("而不是每一句话", 34).shift(DOWN * 0.9)
        self.add(title, line1, line2)
        self.play(Circumscribe(line1, shape=Rectangle, color=BLUE, fade_out=True), run_time=1.2)
        self.play(Indicate(line1[3:5], scale_factor=1.4, color=YELLOW), run_time=1.0)
        self.play(Circumscribe(line2, shape=Circle, color=RED, fade_out=True), run_time=1.2)
        self.play(Indicate(line2[4:6], scale_factor=1.4, color=YELLOW), run_time=2)
        self.wait(1.5)
