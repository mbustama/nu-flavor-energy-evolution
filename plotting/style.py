"""The figures' style: fonts sized for print, one color per flavor and per set of telescopes, ticks, legends, saving.

The figures are drawn at their printed size: 7.0 inches wide for the paper's two-column figures, 3.4 inches for one
column. Axis labels are 9-10 pt, tick labels 8-9 pt, legends 7-8 pt.
"""
from pathlib import Path

import matplotlib

matplotlib.rc_file(Path(__file__).resolve().parent / 'matplotlibrc')     # Palatino through LaTeX
import matplotlib.pyplot as plt                                           # noqa: E402

FLAVORS = ('e', 'mu', 'tau')
COLOR = dict(e='#03045E', mu='#FF7B00', tau='#34A0A4')       # one color per flavor, in every figure
LIGHT = dict(e='#48CAE4', mu='#FFD978', tau='#85CEBA')       # the same, light: the assumed fluxes
MARKER = dict(e='o', mu='s', tau='^')
TEX = dict(e=r'$\nu_e + \bar{\nu}_e$', mu=r'$\nu_\mu + \bar{\nu}_\mu$', tau=r'$\nu_\tau + \bar{\nu}_\tau$')
FRACTION = dict(e=r'$f_{e,\oplus}$', mu=r'$f_{\mu,\oplus}$', tau=r'$f_{\tau,\oplus}$')

# the paper's three sets of telescopes: (file name, legend label); each one adds telescopes to the one before
SETS = [('icecube_km3net_gvd', 'IceCube + KM3NeT + Baikal-GVD'),
        ('icecube_km3net_gvd_pone_gen2', '+ P-ONE + IceCube-Gen2'),
        ('all_eight', '+ TRIDENT + NEON + HUNT')]
SET_COLOR = {'icecube_km3net_gvd': '#9ECAE1', 'icecube_km3net_gvd_pone_gen2': '#4292C6', 'all_eight': '#08306B'}
# the flavor triangles' regions: lighter shades, so that the smaller regions show on top of the larger
REGION_COLOR = {'icecube_km3net_gvd': '#C6DBEF', 'icecube_km3net_gvd_pone_gen2': '#6BAED6', 'all_eight': '#08306B'}
# all sets of telescopes, for the figures that compare them (the paper's Fig. G.1): (file name, label, color, line,
# marker)
SETS_ALL = [('icecube_km3net_gvd', 'IceCube + KM3NeT + Baikal-GVD', '#9ECAE1', '-', 'o'),
            ('icecube_km3net_gvd_pone_gen2', '+ P-ONE + IceCube-Gen2', '#4292C6', '-', 'o'),
            ('icecube_km3net_gvd_pone_trident', '+ P-ONE + TRIDENT', '#E69F00', '--', 's'),
            ('icecube_km3net_gvd_pone_neon', '+ P-ONE + NEON', '#009E73', '--', 'D'),
            ('icecube_km3net_gvd_pone_hunt', '+ P-ONE + HUNT', '#CC79A7', '--', '^'),
            ('all_eight', '+ P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT', '#08306B', '-', 'o')]
DECADES = ['1-10 TeV', '10-100 TeV', '0.1-1 PeV', '1-10 PeV']
DECADE_TEX = {'1-10 TeV': '1--10 TeV', '10-100 TeV': '10--100 TeV', '0.1-1 PeV': '0.1--1 PeV', '1-10 PeV': '1--10 PeV'}
FS = dict(label=10, tick=9, title=9, key=8)                  # points, for figures printed 7.0 in wide
WIDTH, COLUMN = 7.0, 3.4                                     # inches: the page, one column


def ticks(ax, size=None):
    """Inward ticks on all four sides, sized for a printed panel."""
    ax.tick_params(which='both', direction='in', top=True, right=True, labelsize=size or FS['tick'])
    ax.tick_params(which='major', length=4, width=0.6)
    ax.tick_params(which='minor', length=2, width=0.5)


def key(where, handles, labels, loc, frame=0.6, **kw):
    """A legend with a thin black square frame; `where` is an axis or the figure."""
    opts = dict(fontsize=FS['key'], frameon=True, fancybox=False, edgecolor='k', handlelength=1.8, borderpad=0.4,
                labelspacing=0.3)
    opts.update(kw)
    leg = where.legend(handles, labels, loc=loc, **opts)
    leg.get_frame().set_linewidth(frame)
    return leg


FIGURES = Path(__file__).resolve().parent.parent / 'figures'


def save(fig, name, pad=0.03, tight=True, close=True):
    """Save figures/<name>.pdf (name may hold a folder); close the figure unless close=False (to show it in a
    notebook). tight=False keeps the figure's own size (the decade-by-decade figures, as printed)."""
    path = FIGURES / f'{name}.pdf'
    path.parent.mkdir(parents=True, exist_ok=True)
    kw = dict(bbox_inches='tight', pad_inches=pad) if tight else {}
    fig.savefig(path, **kw)
    if close:
        plt.close(fig)
    return path
