# -*- coding: utf-8 -*-
# 文章第3节核心脚本：QuadraticRootDance（SymPy 自动求根/顶点）
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> QuadraticRootDance

from manim import *
import numpy as np
from numpy import array
import sympy as sp
import sympy as sp
class QuadraticRootDance(Scene):
    def construct(self):
        # ========== SymPy 符号准备 ==========
        x_sym = sp.Symbol("x", real=True)
        a_val, c_val = 1, 2  # 固定 a, c，只让 b 变化
        b_sym = sp.Symbol("b")
        expr = a_val * x_sym**2 + b_sym * x_sym + c_val
        # 判别式表达式
        delta_expr = b_sym**2 - 4 * a_val * c_val  # b² - 8
        # 顶点 x 坐标（求导）
        vertex_x_expr = sp.solve(sp.diff(expr, x_sym), x_sym)[0]  # -b/2
        # 顶点 y 坐标
        vertex_y_expr = expr.subs(x_sym, vertex_x_expr)
        # ========== Manim 场景搭建 ==========
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-1, 7, 1],
            axis_config={"include_numbers": True, "font_size": 18},
            tips=False,
        ).add_coordinates()
        self.play(Create(axes))
        b_tracker = ValueTracker(-3)  # b 初始值 -3
        # 抛物线：always_redraw 保证系数一更新图像就重绘
        graph = always_redraw(
            lambda: axes.plot(
                lambda x: a_val * x**2 + b_tracker.get_value() * x + c_val, color=BLUE
            )
        )
        self.play(*[FadeIn(_o) for _o in [graph]], run_time=1.0)
        # 交点集合（实心圆点）
        roots_dots = always_redraw(
            lambda: self.get_roots_dots(axes, b_tracker, x_sym, expr)
        )
        self.play(*[FadeIn(_o) for _o in [roots_dots]], run_time=1.0)
        # 顶点标记
        vertex_dot = always_redraw(
            lambda: self.get_vertex_dot(axes, b_tracker, vertex_x_expr, vertex_y_expr)
        )
        self.play(*[FadeIn(_o) for _o in [vertex_dot]], run_time=1.0)
        # 动态文本：判别式 & 交点个数
        info_text = always_redraw(
            lambda: self.get_info_text(b_tracker, delta_expr, x_sym, expr)
        )
        info_text.to_corner(UR)
        self.play(*[FadeIn(_o) for _o in [info_text]], run_time=1.0)
        # 动画：b 从 -3 滑到 3
        self.play(b_tracker.animate.set_value(3), run_time=5, rate_func=linear)
        self.wait()
    # ---------- 辅助方法（内部封装 SymPy 计算）----------
    def get_roots_dots(self, axes, tracker, x_sym, expr):
        """返回当前参数下所有实根对应的 Dot"""
        b_val = tracker.get_value()
        # 用 SymPy 解方程，并数值化
        roots = sp.solve(expr.subs("b", b_val), x_sym)
        real_roots = []
        for r in roots:
            r_num = complex(r.evalf())  # 转为 Python 复数判断虚实
            if abs(r_num.imag) < 1e-8:  # 虚部为 0 -> 实根
                real_roots.append(r_num.real)
        # 为每个实根创建红点
        dot_group = VGroup()
        for rx in real_roots:
            dot_group.add(Dot(axes.coords_to_point(rx, 0), color=RED))
        return dot_group
    def get_vertex_dot(self, axes, tracker, vx_expr, vy_expr):
        """返回顶点位置的 Dot"""
        b_val = tracker.get_value()
        vx = float(vx_expr.subs("b", b_val).evalf())
        vy = float(vy_expr.subs("b", b_val).evalf())
        return Dot(axes.coords_to_point(vx, vy), color=YELLOW)
    def get_info_text(self, tracker, delta_expr, x_sym, expr):
        """生成判别式与交点个数的信息文本"""
        b_val = tracker.get_value()
        delta_val = float(delta_expr.subs("b", b_val).evalf())
        # 判断实根个数（用 solve 求全部根，再筛实根）
        roots = sp.solve(expr.subs("b", b_val), x_sym)
        real_count = sum(1 for r in roots if abs(complex(r.evalf()).imag) < 1e-8)
        text1 = MathTex(
            f"\\Delta = {delta_val:.2f}",
            tex_to_color_map={f"\\Delta = {delta_val:.2f}": GREEN},
            font_size=24,
        )
        text2 = Text(f"交点个数：{real_count}", font="Microsoft YaHei", font_size=24, color=WHITE)
        text = VGroup(text1, text2).arrange(RIGHT, buff=1).shift(UP)
        return text
