from manim import *

class TypewriterChinese(Scene):
    def construct(self):
        title = Text("数学动画真好看", font="STLiti", font_size=44, color=YELLOW).to_edge(UP)
        cursor = Rectangle(height=0.6, width=0.06, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        self.add(title)
        self.play(TypeWithCursor(title, cursor, time_per_char=0.18))
        self.play(Blink(cursor, blinks=2), run_time=0.4)
        self.play(UntypeWithCursor(title, cursor, time_per_char=0.09, leave_cursor_on=True))
        self.wait(0.6)
