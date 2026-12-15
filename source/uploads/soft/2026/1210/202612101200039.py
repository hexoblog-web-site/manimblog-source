"""
正方体展开图 10 · 独立动画脚本 (Manim Community Edition 0.22+)

场景：Net10
运行：manim --renderer=cairo -pqh Net10.py Net10
输出：1080p60 视频
坐标：[(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1)]
"""

import numpy as np
from manim import *


FACE_COLORS = [BLUE, PURPLE, TEAL, GREEN, YELLOW, ORANGE]
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def fold_frame(frame, d):
    """由父面姿态推出子面折好后的姿态。"""
    n, r, u = frame
    if d == (1, 0):
        return (r, -n, u)
    if d == (-1, 0):
        return (-r, n, u)
    if d == (0, 1):
        return (u, r, -n)
    return (-u, r, n)


def hinge_info(frame, d):
    """返回 (旋转轴上的一点, 旋转轴, 折叠角)。

    注意：根面已被平移到 n_root，因此 hinge 直接用 n ± r/u，
    不能再额外叠加 shift，否则偏移会加两次。
    """
    n, r, u = frame
    if d == (1, 0):
        return n + r, u, PI / 2
    if d == (-1, 0):
        return n - r, u, -PI / 2
    if d == (0, 1):
        return n + u, r, -PI / 2
    return n - u, r, PI / 2


class NetFold(ThreeDScene):
    net = [(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1)]
    index = 1

    def construct(self):
        cells = list(self.net)
        cellset = set(cells)

        # 以“邻居最多、位置靠上靠左”的格子为根，树形更均衡
        def degree(c):
            return sum((c[0] + dx, c[1] + dy) in cellset for dx, dy in DIRS)

        root = max(cells, key=lambda c: (degree(c), -c[1], -c[0]))

        # BFS 建立折叠树
        parent = {root: None}
        dir_map = {}
        order = []
        queue = [root]
        while queue:
            c = queue.pop(0)
            order.append(c)
            for d in DIRS:
                nb = (c[0] + d[0], c[1] + d[1])
                if nb in cellset and nb not in parent:
                    parent[nb] = c
                    dir_map[nb] = d
                    queue.append(nb)

        # 每个面折好后的姿态；中心 = 法向量 (棱长取 2，半棱长 1)
        frames = {root: (
            np.array([0., 0., 1.]),
            np.array([1., 0., 0.]),
            np.array([0., 1., 0.]),
        )}
        for c in order:
            if parent[c] is not None:
                frames[c] = fold_frame(frames[parent[c]], dir_map[c])

        # 平铺坐标：整体居中后，再把根面挪到 (0,0,1)
        xs = [c[0] for c in cells]
        ys = [c[1] for c in cells]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        flat = {c: np.array([2 * (c[0] - cx), 2 * (c[1] - cy), 0.]) for c in cells}
        shift = np.array([0., 0., 1.]) - flat[root]

        squares = {}
        groups = {}
        for i, c in enumerate(order):
            sq = Square(
                side_length=2,
                fill_color=FACE_COLORS[i % 6],
                fill_opacity=0.65,
                stroke_color=WHITE,
                stroke_width=2,
            ).move_to(flat[c] + shift)
            squares[c] = sq
            groups[c] = Group(sq)
        for c in order:
            if parent[c] is not None:
                groups[parent[c]].add(groups[c])

        title = Text(f"正方体展开图  {self.index:02d}", font_size=28, weight=BOLD)
        title.to_edge(UP)
        hint = Text("平面展开  →  折叠成正方体  →  再展开", font_size=17, color=GRAY_B)
        hint.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(title, hint)

        self.set_camera_orientation(
            phi=12 * DEGREES, theta=0, center_point=shift, zoom=0.45
        )
        self.play(
            LaggedStart(*[Create(squares[c]) for c in order], lag_ratio=0.08),
            run_time=1.0,
        )
        self.move_camera(
            phi=68 * DEGREES, theta=-50 * DEGREES,
            center_point=ORIGIN, run_time=0.9,
        )

        # 折叠：按 BFS 顺序逐子树绕公共边转 90°
        records = []
        for c in order[1:]:
            point, axis, angle = hinge_info(frames[parent[c]], dir_map[c])
            self.play(
                Rotate(groups[c], angle, axis=axis, about_point=point),
                run_time=0.45,
            )
            records.append((groups[c], point, axis, angle))

        self.move_camera(theta=-10 * DEGREES, zoom=0.72, run_time=0.8)
        self.wait(0.3)

        # 展开前先退回广角，避免面片甩出画面
        self.move_camera(zoom=0.45, run_time=0.4)

        # 展开：严格逆序回放同一批旋转
        for g, point, axis, angle in reversed(records):
            self.play(
                Rotate(g, -angle, axis=axis, about_point=point),
                run_time=0.45,
            )

        self.move_camera(
            phi=12 * DEGREES, theta=0, center_point=shift, zoom=0.45, run_time=0.8
        )
        self.wait(0.6)




class Net10(NetFold):
    net = [(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1)]
    index = 10
