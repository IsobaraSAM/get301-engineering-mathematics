"""Figures for the GET 301 study pack (hand drawn xkcd style, muted palette)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, Ellipse, Arc
import numpy as np
from handdrawn_diagram import _save, _color

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
os.makedirs(FIG, exist_ok=True)


def _arrow(ax, p0, p1, c, lw=2):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=16,
                                 linewidth=lw, color=c))


def det_area():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.0))
        u = np.array([3.0, 1.0]); v = np.array([1.0, 2.0])
        poly = np.array([[0, 0], u, u + v, v, [0, 0]])
        ax.fill(poly[:, 0], poly[:, 1], color=c, alpha=0.15)
        ax.plot(poly[:, 0], poly[:, 1], color=c, linewidth=2)
        _arrow(ax, (0, 0), tuple(u), c2)
        _arrow(ax, (0, 0), tuple(v), c2)
        ax.text(u[0] * 1.05, u[1] - 0.35, r"$\mathbf{u}=(3,1)$", color=c2, fontsize=11)
        ax.text(v[0] - 0.25, v[1] * 1.06, r"$\mathbf{v}=(1,2)$", color=c2, fontsize=11)
        ax.text(1.55, 1.35, r"area $=|\det|=5$", color=c, fontsize=11, ha="center")
        ax.axhline(0, color="0.55", lw=0.8); ax.axvline(0, color="0.55", lw=0.8)
        ax.set_xlim(-0.3, 4.4); ax.set_ylim(-0.3, 3.6); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "det_area.png"))


def line_through_points():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.0))
        x = np.array([-0.5, 5.2])
        ax.plot(x, 2 * x, color=c, linewidth=2)
        p1 = np.array([1, 2]); p2 = np.array([4, 8])
        ax.plot(*p1, "o", color=c2, ms=7); ax.plot(*p2, "o", color=c2, ms=7)
        ax.text(0.6, 2.3, r"$P(1,2)$", color=c2, fontsize=11)
        ax.text(4.15, 7.6, r"$Q(4,8)$", color=c2, fontsize=11)
        ax.plot([1, 4, 4], [2, 2, 8], linestyle=(0, (4, 3)), color="0.4", lw=1.4)
        ax.text(2.4, 1.45, r"$\Delta x=3$", color="0.3", fontsize=10, ha="center")
        ax.text(4.25, 5.0, r"$\Delta y=6$", color="0.3", fontsize=10)
        ax.text(2.5, 5.6, r"slope $m=\frac{\Delta y}{\Delta x}=2$", color=c, fontsize=11)
        ax.axhline(0, color="0.55", lw=0.8); ax.axvline(0, color="0.55", lw=0.8)
        ax.set_xlim(-0.5, 5.6); ax.set_ylim(-0.5, 9.2); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "line_two_points.png"))


def circle_sketch():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.2, 4.2))
        circ = plt.Circle((2, -1), 3, fill=False, color=c, linewidth=2)
        ax.add_patch(circ)
        ax.plot(2, -1, "o", color=c2, ms=6)
        ax.text(2.15, -1.45, r"$C(2,-1)$", color=c2, fontsize=11)
        ax.plot([2, 5], [-1, -1], color=c2, lw=1.8)
        ax.plot(5, -1, "o", color=c2, ms=5)
        ax.text(3.3, -0.75, r"$r=3$", color=c2, fontsize=11)
        ax.axhline(0, color="0.55", lw=0.8); ax.axvline(0, color="0.55", lw=0.8)
        ax.set_xlim(-1.6, 5.6); ax.set_ylim(-4.6, 2.6); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "circle_sketch.png"))


def cuboid():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.6, 4.0))
        L, H, D = 5.0, 3.0, 2.6
        # front face
        ax.plot([0, L, L, 0, 0], [0, 0, H, H, 0], color=c, lw=2)
        # depth offset
        dx, dy = 1.5, 1.2
        ax.plot([0, 0], [H, H + dy], color=c, lw=2)
        ax.plot([L, L + dx], [H, H + dy], color=c, lw=2)
        ax.plot([L, L + dx], [0, dy], color=c, lw=2)
        ax.plot([0, dx], [H, H + dy], color=c, lw=2)
        ax.plot([L, L + dx], [H, H + dy], color=c, lw=2)
        ax.plot([dx, L + dx], [H + dy, H + dy], color=c, lw=2)
        ax.plot([dx, L + dx], [dy, dy], color=c, lw=2)
        ax.plot([L + dx, L + dx], [dy, H + dy], color=c, lw=2)
        ax.plot([dx, dx], [dy, H + dy], color=c, lw=2)
        ax.text(L / 2, -0.45, r"length $l=5$", ha="center", color=c2, fontsize=11)
        ax.text(-0.35, H / 2, r"$h=4$", va="center", color=c2, fontsize=12, rotation=90)
        ax.text(L + dx * 0.55, H * 0.4, r"$w=3$", color=c2, fontsize=11)
        ax.set_xlim(-1.2, L + dx + 1.0); ax.set_ylim(-1.2, H + dy + 1.0)
        ax.set_aspect("equal"); ax.axis("off")
        return _save(fig, os.path.join(FIG, "cuboid.png"))


def cone():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.2, 4.0))
        R, H = 1.8, 3.4
        ax.plot([-R, 0, R], [0, H, 0], color=c, lw=2)
        ax.add_patch(Ellipse((0, 0), 2 * R, 0.6, fill=False, color=c, lw=2))
        ax.plot([0, 0], [0, H], linestyle=(0, (3, 3)), color="0.4", lw=1.5)
        ax.plot([0, R], [0, 0], color=c2, lw=1.8)
        ax.text(R * 0.5, -0.45, r"$r=3$", color=c2, fontsize=11, ha="center")
        ax.text(0.15, H * 0.45, r"$h=7$", color=c2, fontsize=11)
        ax.plot(0, H, "o", color=c, ms=5)
        ax.set_xlim(-R - 0.8, R + 0.8); ax.set_ylim(-1.0, H + 0.8)
        ax.set_aspect("equal"); ax.axis("off")
        return _save(fig, os.path.join(FIG, "cone.png"))


def cartesian3d():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.2))
        O = np.array([0, 0])
        _arrow(ax, O, (2.4, 0.4), c); ax.text(2.5, 0.45, r"$y$", fontsize=12, color=c)
        _arrow(ax, O, (-1.9, -0.9), c); ax.text(-2.15, -1.05, r"$x$", fontsize=12, color=c)
        _arrow(ax, O, (0, 2.6), c); ax.text(-0.05, 2.75, r"$z$", fontsize=12, color=c)
        P = np.array([1.1, 1.8])  # drawn position of P(x,y,z)
        ax.plot(*P, "o", color=c2, ms=6)
        ax.text(P[0] + 0.1, P[1] + 0.05, r"$P(x,y,z)$", color=c2, fontsize=11)
        # projection path to the xy plane: drop to z=0 (drawn at 0,0 plane point q)
        q = np.array([1.1, 0.4])  # on the y-axis side, drawn as the plane point
        ax.plot([P[0], q[0]], [P[1], q[1]], linestyle=(0, (3, 3)), color="0.4", lw=1.4)
        ax.plot([q[0], 0.95], [q[1], 0.16], linestyle=(0, (3, 3)), color="0.4", lw=1.2)
        ax.plot([q[0], P[0]], [q[1], q[1]], linestyle=(0, (3, 3)), color="0.4", lw=1.2)
        ax.text(0.45, 0.1, "projection", fontsize=9, color="0.35")
        ax.text(0, -0.35, r"$O$", fontsize=11)
        ax.set_xlim(-2.6, 3.0); ax.set_ylim(-1.4, 3.2); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "cartesian3d.png"))


def polar_plane():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.2, 4.0))
        _arrow(ax, (0, 0), (2.3, 0), c); ax.text(2.4, -0.15, r"$x$", fontsize=12, color=c)
        _arrow(ax, (0, 0), (0, 2.2), c); ax.text(0.1, 2.3, r"$y$", fontsize=12, color=c)
        r = 2.0; th = np.radians(38)
        P = (r * np.cos(th), r * np.sin(th))
        _arrow(ax, (0, 0), P, c2)
        ax.add_patch(Arc((0, 0), 1.4, 1.4, theta1=0, theta2=38, color=c2, lw=1.6))
        ax.text(0.78, 0.28, r"$\theta$", color=c2, fontsize=12)
        ax.text(1.05, 1.25, r"$r$", color=c2, fontsize=12)
        ax.text(P[0] + 0.05, P[1] + 0.05, r"$P(r,\theta)$", fontsize=11, color=c2)
        ax.plot(0, 0, "o", color=c, ms=5)
        ax.axhline(0, color="0.55", lw=0.6); ax.axvline(0, color="0.55", lw=0.6)
        ax.set_xlim(-0.4, 2.8); ax.set_ylim(-0.4, 2.6); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "polar_plane.png"))


def cylindrical():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.2))
        # base ellipse and top ellipse for the cylinder
        rho = 1.5; zt = 2.4
        ax.add_patch(Ellipse((0, 0), 2 * rho, 0.55, fill=False, color=c, lw=1.8))
        ax.add_patch(Ellipse((0, zt), 2 * rho, 0.55, fill=False, color=c, lw=1.8))
        ax.plot([-rho, -rho], [0, zt], color=c, lw=1.8)
        ax.plot([rho, rho], [0, zt], color=c, lw=1.8)
        _arrow(ax, (0, 0), (2.2, 0.35), c); ax.text(2.3, 0.35, r"$y$", fontsize=11, color=c)
        _arrow(ax, (0, 0), (-0.9, -1.1), c); ax.text(-1.15, -1.2, r"$x$", fontsize=11, color=c)
        _arrow(ax, (0, 0), (0, 3.0), c); ax.text(0.05, 3.05, r"$z$", fontsize=11, color=c)
        # point on the top rim
        P = (rho * np.cos(np.radians(30)), zt + 0.27 * np.sin(np.radians(30)))
        ax.plot(*P, "o", color=c2, ms=6)
        ax.text(P[0] + 0.1, P[1] + 0.1, r"$P(\rho,\phi,z)$", fontsize=11, color=c2)
        ax.plot([0, P[0]], [0.0, P[1]], linestyle=(0, (3, 3)), color="0.4", lw=1.2)
        ax.plot([0, P[0]], [0, zt], linestyle=(0, (3, 3)), color="0.4", lw=1.2)
        ax.text(0.75, 0.3, r"$\rho$", color=c2, fontsize=12)
        ax.text(0.15, zt * 0.55, r"$z$", color=c2, fontsize=12)
        ax.text(0.55, -0.15, r"$\phi$", color=c2, fontsize=12)
        ax.set_xlim(-1.9, 2.6); ax.set_ylim(-1.5, 3.3); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "cylindrical.png"))


def spherical():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.2))
        R = 2.0
        ax.add_patch(plt.Circle((0, 0), R, fill=False, color=c, lw=1.8))
        ax.add_patch(Ellipse((0, 0), 2 * R, 0.6, fill=False, color=c, lw=1.2))
        _arrow(ax, (0, 0), (2.5, 0), c); ax.text(2.55, -0.1, r"$y$", fontsize=11, color=c)
        _arrow(ax, (0, 0), (-1.2, -0.9), c); ax.text(-1.5, -1.05, r"$x$", fontsize=11, color=c)
        _arrow(ax, (0, 0), (0, 2.6), c); ax.text(0.05, 2.7, r"$z$", fontsize=11, color=c)
        th = np.radians(40); ph = np.radians(-25)
        P = (R * np.sin(th) * np.cos(ph), R * np.cos(th))
        _arrow(ax, (0, 0), P, c2)
        ax.text(P[0] + 0.1, P[1] + 0.08, r"$P(r,\theta,\phi)$", color=c2, fontsize=11)
        ax.text(0.55, 1.15, r"$r$", color=c2, fontsize=12)
        # polar angle arc from z axis
        ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=50, theta2=90, color=c2, lw=1.4))
        ax.text(0.12, 0.85, r"$\theta$", color=c2, fontsize=12)
        # azimuth arc in the xy plane (drawn as a small ellipse arc)
        ax.add_patch(Arc((0, 0), 1.2, 0.36, theta1=0, theta2=205, color=c2, lw=1.4))
        ax.text(0.55, -0.28, r"$\phi$", color=c2, fontsize=12)
        ax.plot(0, 0, "o", color=c, ms=5)
        ax.set_xlim(-2.2, 2.8); ax.set_ylim(-2.3, 2.9); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "spherical.png"))


def eigen_action():
    c = _color("deep_teal"); c2 = _color("rust"); c3 = _color("olive")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 4.2))
        ax.plot([-2.5, 2.5], [-2.5, 2.5], linestyle=(0, (4, 3)), color="0.5", lw=1.2)
        ax.plot([-2.5, 2.5], [2.5, -2.5], linestyle=(0, (4, 3)), color="0.5", lw=1.2)
        _arrow(ax, (0, 0), (0.9, 0.9), c2); _arrow(ax, (0, 0), (1.8, 1.8), c2)
        ax.text(1.9, 1.65, r"$\mathbf{x}=(1,1)$", color=c2, fontsize=11)
        ax.text(2.0, 2.15, r"$A\mathbf{x}=8\mathbf{x}$", color=c2, fontsize=11)
        _arrow(ax, (0, 0), (0.9, -0.9), c3); _arrow(ax, (0, 0), (1.7, -1.7), c3)
        ax.text(0.1, -1.75, r"$\mathbf{y}=(1,-1)$", color=c3, fontsize=11)
        ax.text(0.1, -2.15, r"$A\mathbf{y}=2\mathbf{y}$", color=c3, fontsize=11)
        ax.axhline(0, color="0.6", lw=0.7); ax.axvline(0, color="0.6", lw=0.7)
        ax.set_xlim(-2.2, 2.8); ax.set_ylim(-2.4, 2.6); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "eigen_action.png"))


def level_curves():
    c = _color("deep_teal")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.2, 4.0))
        t = np.linspace(0, 2 * np.pi, 200)
        for k, r in enumerate([0.8, 1.3, 1.8, 2.3], start=1):
            ax.plot(r * np.cos(t), r * np.sin(t), color=c, lw=1.8)
            ax.text(r * np.cos(np.pi / 4) * 1.02, r * np.sin(np.pi / 4) * 1.02,
                    r"$z=%d$" % (k * k), fontsize=9, color=c)
        ax.axhline(0, color="0.6", lw=0.7); ax.axvline(0, color="0.6", lw=0.7)
        ax.text(2.4, 0.15, r"$x$", fontsize=11); ax.text(0.1, 2.4, r"$y$", fontsize=11)
        ax.set_xlim(-2.6, 2.7); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, os.path.join(FIG, "level_curves.png"))


def cost_curve():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 3.4))
        x = np.linspace(0.6, 4.2, 200)
        y = 20 / x + 1.2 * x
        ax.plot(x, y, color=c, lw=2.2)
        xm = np.sqrt(20 / 1.2)
        ax.plot(xm, 20 / xm + 1.2 * xm, "o", color=c2, ms=7)
        ax.plot([xm, xm], [0, 20 / xm + 1.2 * xm], linestyle=(0, (3, 3)), color="0.45", lw=1.2)
        ax.text(xm + 0.15, 20 / xm + 1.2 * xm + 0.6, "minimum", color=c2, fontsize=10)
        ax.set_xlabel(r"$x$", fontsize=11); ax.set_ylabel(r"$C(x)$", fontsize=11)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
        ax.set_xticks([]); ax.set_yticks([])
        return _save(fig, os.path.join(FIG, "cost_curve.png"))


def power_curve():
    c = _color("deep_teal"); c2 = _color("rust")
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=(4.4, 3.4))
        R = np.linspace(0.05, 5, 300)
        P = R / (R + 1) ** 2
        ax.plot(R, P, color=c, lw=2.2)
        ax.plot(1, 0.25, "o", color=c2, ms=7)
        ax.plot([1, 1], [0, 0.25], linestyle=(0, (3, 3)), color="0.45", lw=1.2)
        ax.text(1.15, 0.255, r"$R=r$", color=c2, fontsize=11)
        ax.set_xlabel(r"load resistance $R$", fontsize=10)
        ax.set_ylabel(r"power $P$", fontsize=10)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
        ax.set_xticks([]); ax.set_yticks([])
        return _save(fig, os.path.join(FIG, "power_curve.png"))


if __name__ == "__main__":
    for fn in (det_area, line_through_points, circle_sketch, cuboid, cone,
               cartesian3d, polar_plane, cylindrical, spherical,
               eigen_action, level_curves, cost_curve, power_curve):
        print(fn())
