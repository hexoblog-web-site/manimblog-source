# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MobjectExample

from manim import *
import numpy as np
from numpy import array
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class MobjectExample(Scene):
    def construct(self):
        p1= [-1,-1,0]
        p2= [1,-1,0]
        p3= [1,1,0]
        p4= [-1,1,0]
        a = Line(p1,p2).append_points(Line(p2,p3).points).append_points(Line(p3,p4).points)
        point_start= a.get_start()
        point_end  = a.get_end()
        point_center = a.get_center()
        self.play(*[FadeIn(_o) for _o in [Text(f"a.get_start() = {np.round(point_start,2).tolist()}", font_size=24).to_edge(UR).set_color(YELLOW)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text(f"a.get_end() = {np.round(point_end,2).tolist()}", font_size=24).next_to(self.mobjects[-1],DOWN).set_color(RED)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Text(f"a.get_center() = {np.round(point_center,2).tolist()}", font_size=24).next_to(self.mobjects[-1],DOWN).set_color(BLUE)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.get_start()).set_color(YELLOW).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.get_end()).set_color(RED).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.get_top()).set_color(GREEN_A).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.get_bottom()).set_color(GREEN_D).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.get_center()).set_color(BLUE).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [Dot(a.point_from_proportion(0.5)).set_color(ORANGE).scale(2)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [*[Dot(x) for x in a.points]]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [a]], run_time=1.0)
        # 兼容 Manim CE 0.20+：补一个动画以便输出视频
        if self.mobjects:
            self.play(FadeIn(Group(*self.mobjects)))
        else:
            self.wait(1)
