# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> UniformRoseCurve

from manim import *
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import bisect
class UniformRoseCurve(Scene):
    def construct(self):
        # ===== SymPy + 数值积分计算等弧长参数点 =====
        theta = sp.Symbol("theta", real=True)
        n = 5
        # 极坐标方程 r = 2*cos(5θ)
        r = 2 * sp.cos(n * theta)
        # 极坐标转直角坐标
        x_expr = r * sp.cos(theta)
        y_expr = r * sp.sin(theta)
        # 弧长微元
        dx = sp.diff(x_expr, theta)
        dy = sp.diff(y_expr, theta)
        ds_dtheta = sp.sqrt(dx**2 + dy**2)
        # 数值弧长函数
        ds_func = sp.lambdify(theta, ds_dtheta, "numpy")
        def arc_length(t):
            val, _ = quad(ds_func, 0, t, limit=100)
            return val
        # 总弧长（k为奇数时只需π即可画完）
        total_len = arc_length(np.pi)
        print(f"总弧长: {total_len:.4f}")
        # 用二分法反解等弧长 theta（速度快）
        N = 500
        s_vals = np.linspace(0, total_len, N)
        theta_vals = [0.0]
        def f(t, s):
            return arc_length(t) - s
        for i in range(1, N):
            s = s_vals[i]
            left = theta_vals[-1]
            right = left + 0.5
            # 扩展右边界直到 f(right) > 0
            while f(right, s) < 0:
                right += 0.5
            sol = bisect(f, left, right, args=(s,), xtol=1e-8)
            theta_vals.append(float(sol))
        theta_vals = np.array(theta_vals)
        # 计算直角坐标点
        x_func = sp.lambdify(theta, x_expr, "numpy")
        y_func = sp.lambdify(theta, y_expr, "numpy")
        # ===== Manim 动画 =====
        axes = Axes(x_range=[-3, 3], y_range=[-3, 3])
        self.play(*[FadeIn(_o) for _o in [axes]], run_time=1.0)
        points = []
        for t in theta_vals:
            px = float(x_func(t))
            py = float(y_func(t))
            points.append(axes.c2p(px, py))
        curve = VMobject(color=PINK, stroke_width=3)
        curve.set_points_as_corners(points)
        self.play(Create(curve), run_time=5, rate_func=linear)
        self.wait()
