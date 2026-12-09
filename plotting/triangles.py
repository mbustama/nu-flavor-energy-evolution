"""Flavor triangles: the triangle itself, compositions placed on it, and the regions of Delta chi^2.

The triangle's corners: nu_e only bottom right, nu_mu only at the top, nu_tau only bottom left. f_e is read along the
bottom edge, f_mu along the right edge, f_tau along the left edge; grid lines every 0.2.
"""
import numpy as np
import matplotlib.tri as mtri
from matplotlib.patches import Polygon

LEVEL_2D = 2.30            # Delta chi^2 of the 68% C.L. region for two parameters
TICK = 0.035               # tick length, in units of an edge


def tri_xy(fe, fmu):
    """The Cartesian point of a composition (f_e, f_mu)."""
    fe, fmu = np.asarray(fe, float), np.asarray(fmu, float)
    return fe + 0.5 * fmu, np.sqrt(3) / 2 * fmu


def triangle_axes(ax, labels, tick_fs=5.5, label_fs=9):
    """Draw the triangle, its grid lines every 0.2, its ticks and tick labels; with labels, the three axis labels."""
    corners = [tri_xy(0, 0), tri_xy(1, 0), tri_xy(0, 1)]
    ax.add_patch(Polygon(corners, closed=True, fill=False, edgecolor='k', lw=0.8, zorder=4))
    for v in np.arange(0.2, 1.0, 0.2):
        ax.plot(*zip(tri_xy(v, 0), tri_xy(v, 1 - v)), color='0.85', lw=0.5, zorder=0)     # constant f_e
        ax.plot(*zip(tri_xy(0, v), tri_xy(1 - v, v)), color='0.85', lw=0.5, zorder=0)     # constant f_mu
        ax.plot(*zip(tri_xy(0, 1 - v), tri_xy(1 - v, 0)), color='0.85', lw=0.5, zorder=0)  # constant f_tau
    s3 = np.sqrt(3) / 2
    for v in (0.2, 0.4, 0.6, 0.8):              # each tick continues its grid line outward
        for p0, d in ((tri_xy(v, 0), (-0.5, -s3)), (tri_xy(1 - v, v), (1.0, 0.0)), (tri_xy(0, 1 - v), (-0.5, s3))):
            ax.plot([p0[0], p0[0] + TICK * d[0]], [p0[1], p0[1] + TICK * d[1]], color='k', lw=0.6, zorder=4)
            ax.text(p0[0] + 2.6 * TICK * d[0], p0[1] + 2.6 * TICK * d[1], f'{v:.1f}', fontsize=tick_fs,
                    ha='center', va='center')
    ax.set_xlim(-0.15, 1.15)
    ax.set_ylim(-0.2, 1.0)
    ax.set_aspect('equal')
    ax.axis('off')
    if labels:
        kw = dict(fontsize=label_fs, ha='center', va='center')
        ax.text(0.5, -0.17, r'$f_{e,\oplus}$', **kw)
        ax.text(1.07, 0.6, r'$f_{\mu,\oplus}$', rotation=-60, **kw)
        ax.text(-0.07, 0.6, r'$f_{\tau,\oplus}$', rotation=60, **kw)


def triangulation(points, triangles):
    """The matplotlib triangulation of a scan: points (n, 3) of compositions, triangles (m, 3) of indices."""
    x, y = tri_xy(points[:, 0], points[:, 1])
    return mtri.Triangulation(x, y, triangles)


def grid_triangulation(fe_axis, fmu_axis, grid):
    """A rectangular grid of (f_e, f_mu) with values (NaN where not computed) as (triangulation, values): each cell cut
    in two, as the scans are."""
    E, M = np.meshgrid(fe_axis, fmu_axis, indexing='ij')
    ok = np.isfinite(grid) & (1 - E - M >= -1e-9)
    idx = -np.ones(ok.shape, int)
    idx[ok] = np.arange(ok.sum())
    a, b = idx[:-1, :-1], idx[1:, :-1]
    c, d = idx[:-1, 1:], idx[1:, 1:]
    tris = np.concatenate([np.stack([a, b, c], -1).reshape(-1, 3), np.stack([b, d, c], -1).reshape(-1, 3)])
    tris = tris[(tris >= 0).all(axis=1)]
    x, y = tri_xy(E[ok], M[ok])
    return mtri.Triangulation(x, y, tris), grid[ok]


def region(ax, tri, dchi2, color, level=LEVEL_2D, zorder=1):
    """Fill the region where Delta chi^2 < level."""
    ax.tricontourf(tri, dchi2, levels=[-1.0, level], colors=[color], zorder=zorder)


def value_at(tri, dchi2, f):
    """Delta chi^2 of a scan at the composition f (linear inside the triangles); NaN outside the scanned window."""
    v = mtri.LinearTriInterpolator(tri, dchi2)(*tri_xy(f[0], f[1]))
    return float(np.ma.filled(v, np.nan))
