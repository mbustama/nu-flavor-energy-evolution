"""The paper's figures, drawn from the files in data/ at their printed size (7.0 in wide unless said).

    decade_figure(flux)          Figs. 1, 3, 5, 6, B.1, E.1: the flux of each flavor bin by bin, and the flavor
                                 composition decade by decade in four triangles
    compositions_figure()        Fig. 2: the flavor composition at Earth against energy for the assumed fluxes
    source_fraction_figure(...)  Figs. 4, E.2: the nu_e fraction at the sources, decade by decade
    limits_figure()              Fig. 7: limits on neutrino decay and Lorentz violation
    echoes_figure()              Fig. 8: with echoes and visible inelasticity
    steps_figure()               Fig. B.2: how strongly a step between source classes is seen
    limit_scans_figure()         Fig. D.1: Delta chi^2 against each model's parameter
    sets_figure(flux)            Fig. G.1: the precision of each fraction, per decade, for six sets of telescopes
Each returns the figure; plotting.style.save(fig, name) writes it to figures/.
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.transforms import blended_transform_factory, offset_copy

from . import data, style
from .style import FLAVORS, COLOR, LIGHT, MARKER, TEX, FS, WIDTH
from .triangles import LEVEL_2D, region, triangle_axes, triangulation, tri_xy, value_at, grid_triangulation

# ---- Figs. 1, 3, 5, 6, B.1, E.1 ---------------------------------------------------------------------------------------
TITLE = {'pion_decay': r'$\pi$ decay at the sources, IceCube broken power law',
         'cooling_B1e3G': r'$\mu$ and $\pi$ synchrotron-cooled in $B = 10^3$~G',
         'cooling_B1e4G': r'$\mu$ and $\pi$ synchrotron-cooled in $B = 10^4$~G',
         'cooling_B1e5G': r'$\mu$ and $\pi$ synchrotron-cooled in $B = 10^5$~G',
         'nue_bump': r'$\pi$ decay plus a $\nu_e$ bump at 1.4~PeV',
         'neutron_decay_bump': r'$\pi$ decay at the sources, plus a bump from $n$ decay at 1.4~PeV',
         'decay_tau_m_1e3': r'$\pi$ decay at the sources; $\nu_2$, $\nu_3$ decay invisibly, $\tau / m = 10^3$~s~eV$^{-1}$',
         'decay_tau_m_316': r'$\pi$ decay at the sources; $\nu_2$, $\nu_3$ decay invisibly, $\tau / m = 316$~s~eV$^{-1}$',
         'lorentz_violation_d4': r'$\pi$ decay at the sources; Lorentz violation ($d = 4$, flavor-diagonal), '
                                 r'$E_{\rm LIV} = 200$~TeV',
         'lorentz_violation_d6': r'$\pi$ decay at the sources; Lorentz violation ($d = 6$, flavor-diagonal), '
                                 r'$E_{\rm LIV} = 200$~TeV',
         'sequence_n_pi_mud': r'Sources change with energy: $n$ decay, then $\pi$ decay, then $\mu$-damped',
         'sequence_n_pi_mud_sharp': r'Sources change with energy: $n$ decay, then $\pi$ decay, then $\mu$-damped',
         'sequence_pi_charm': r'Sources change with energy: $\pi$ decay, then charm',
         'pion_decay_plus_charm': r'$\pi$ decay plus charm, half the flux at 1~PeV'}
# the source classes marked on the triangles, at Earth: (class, marker, color, label)
MARKS = [('pion_decay', 'o', '#fa8072', r'$\pi$ decay, $(1/3, 2/3, 0)_{\rm S}$'),
         ('muon_damped', 's', '#ffa500', r'$\mu$-damped, $(0, 1, 0)_{\rm S}$'),
         ('neutron_decay', '^', '#32cd32', r'$n$ decay, $(1, 0, 0)_{\rm S}$')]
CHARM_MARK = ('charm', 'p', '#9370DB', r'charm, $(1/2, 1/2, 0)_{\rm S}$')
SEQ_LABEL = dict(n=r'$n$ decay', pi=r'$\pi$ decay', mud=r'$\mu$-damped', mub=r'$\mu$ decay', charm='charm')
CHANGE_TEX = {'Complete decay -> no decay': r'Complete decay $\to$ no decay',
              'Standard mixing -> no mixing': r'Standard mixing $\to$ no mixing', 'Bump from n decay': r'Bump from $n$ decay'}
GAP_SHIFT = 0.19                   # inches: how far the triangles move apart for the key between them
IC_BAND = '0.82'


def _change_label(label):
    """The change ranges' labels, as LaTeX."""
    if '$' in label:
        return label
    return CHANGE_TEX.get(label, label)


def _range_bar(fig, ax, lo, hi, label):
    """A bracket above the frame from lo to hi (log10 E), its label centered above it."""
    on_top = blended_transform_factory(ax.transData, ax.transAxes)
    tr = offset_copy(on_top, fig=fig, y=3.5, units='points')
    ax.plot([lo, hi], [1.0, 1.0], transform=tr, clip_on=False, color='k', lw=1.2, zorder=8, solid_capstyle='butt',
            marker='|', markersize=4.5, markeredgewidth=1.2)
    ax.annotate(label, xy=(0.5 * (lo + hi), 1.0), xycoords=on_top, xytext=(0, 6.0), textcoords='offset points',
                ha='center', va='bottom', fontsize=8.5)


def _marker_above(fig, ax, lg, text):
    """A downward triangle above the frame at log10 E = lg, its label to its left."""
    on_top = blended_transform_factory(ax.transData, ax.transAxes)
    ms = 6.0
    ax.plot([lg], [1.0], ls='none', marker='v', color='k', markersize=ms, clip_on=False, zorder=8,
            transform=offset_copy(on_top, fig=fig, y=ms / 2, units='points'))
    ax.annotate(text, xy=(lg, 1.0), xycoords=on_top, xytext=(-(ms / 2 + 2.5), 3.0), textcoords='offset points',
                ha='right', va='bottom', fontsize=8.5)


def decade_figure(flux, first=True):
    """Top: the flux of each flavor fitted bin by bin with all eight telescopes (68% C.L.), the assumed flux and IceCube's
    measured flux. Bottom: one flavor triangle per decade with the 68% C.L. regions (two parameters) of the paper's three
    sets of telescopes, and the source classes at Earth. first=False leaves out the 1-10 TeV triangle and puts the
    keys in its place."""
    E, phi, ann = data.assumed_flux(flux)
    keep = (E >= 1e3) & (E <= 1e7)
    E, phi = E[keep], phi[:, keep]
    sc = data.source_compositions()
    marks = [(sc['classes'][c]['at_earth'], m, col, lb) for c, m, col, lb in
             MARKS + ([CHARM_MARK] if 'charm' in flux else [])]
    extra = []
    if flux.startswith('decay'):                                      # complete decay: nu_1 only
        extra = [dict(f=sc['complete_decay'], m='*', c='#9370DB', text='Complete decay,\n$\\nu_1$ only',
                      xytext=(1.205, 0.57), ha='center', va='bottom', relpos=(0.5, 0.0))]
    elif flux.startswith('lorentz'):                                  # a dominant term stops the mixing
        extra = [dict(f=sc['no_mixing'], m='D', c='#9370DB', text='No mixing,\n$(1/3, 2/3, 0)_\\oplus$',
                      xytext=(0.98, 0.64), ha='left', va='center', relpos=(0.0, 0.5))]
    allmarks = marks + [(e['f'], e['m'], e['c'], e['text']) for e in extra]
    H = 5.57 if first else 5.44
    fig = plt.figure(figsize=(WIDTH, H))
    left, right = 0.09, 0.985
    tri_h = 1.45 / H
    base = 0.34 / H if first else 0.11 / H
    top_b = base + tri_h + 0.62 / H
    room = 0.27 if ann['change_ranges'] else 0.21
    top = fig.add_axes([left, top_b, right - left, 1 - room / H - top_b])
    width = (right - left) / 4
    sh = [-1, -1, 1, 1] if first else [0, 0, 0, 0]
    tris = [fig.add_axes([left + k * width + 0.004 + sh[k] * GAP_SHIFT / WIDTH, base, width - 0.008, tri_h])
            for k in range(4)]

    # top: the flux of each flavor, bin by bin
    bins = data.flux_per_bin(flux, 'all_eight')
    ymin, ymax = 1e-10, 4e-7
    for j in range(1, 12, 2):                      # every other bin shaded: a bin's three points belong together
        top.axvspan(bins[j]['log10_E_lo'], bins[j]['log10_E_hi'], color='0.95', lw=0, zorder=0)
    eb, lo_b, hi_b = data.icecube_band()
    top.fill_between(np.log10(eb), lo_b, hi_b, color=IC_BAND, lw=0, zorder=1)
    if 'cooling_energies_GeV' in ann:              # where the muons, then the pions, cool before they decay
        c = ann['cooling_energies_GeV']
        _marker_above(fig, top, np.log10(c['muons']), r'$\mu$ cooling')
        _marker_above(fig, top, np.log10(c['pions']), r'$\pi$ cooling')
    for rg in ann['change_ranges']:
        _range_bar(fig, top, rg['log10_E_lo'], rg['log10_E_hi'], _change_label(rg['label']))
    for st in ann.get('sharp_steps', []):
        _marker_above(fig, top, st['log10_E'],
                      (rf"{SEQ_LABEL[st['from_class']]} $\to$ {SEQ_LABEL[st['to_class']]}").capitalize())
    for k, f in enumerate(FLAVORS):
        top.plot(np.log10(E), E ** 2 * phi[k], color=LIGHT[f], lw=2.0, zorder=2)
    shift = dict(e=-0.065, mu=0.0, tau=0.065)
    bar = dict(elinewidth=1.3, capsize=2, capthick=1.0, markersize=4, linewidth=0, zorder=5)
    for b in bins:
        xc = 0.5 * (b['log10_E_lo'] + b['log10_E_hi'])
        for f in FLAVORS:
            x = xc + shift[f]
            y, (lo, hi) = b[f]['best'], b[f]['cl68']
            if lo <= ymin:                         # the interval reaches zero: an upper limit, a cap and an arrow
                cap = min(hi, ymax / 1.25)
                if hi < ymax:
                    top.plot([x - 0.022, x + 0.022], [cap, cap], color=COLOR[f], lw=1.1, zorder=5)
                top.annotate('', xy=(x, cap / 2.6), xytext=(x, cap),
                             arrowprops=dict(arrowstyle='-|>', color=COLOR[f], lw=1.1, mutation_scale=7), zorder=5)
            else:
                top.errorbar([x], [y], yerr=[[y - lo], [hi - y]], color=COLOR[f], marker=MARKER[f], **bar)
    for e in (4.0, 5.0, 6.0):
        top.axvline(e, color='0.6', lw=0.7, ls=':', zorder=1)
    top.set_yscale('log')
    top.set_ylim(ymin, ymax)
    top.set_xlim(3, 7)
    top.set_xticks([3, 4, 5, 6, 7])
    top.set_xticklabels([rf'$10^{{{t}}}$' for t in (3, 4, 5, 6, 7)])
    top.xaxis.set_minor_locator(plt.MultipleLocator(1 / 3))
    top.tick_params(which='both', direction='in', top=True, right=True, labelsize=10)
    top.set_xlabel(r'Neutrino energy, $E_\nu$ [GeV]', fontsize=11, labelpad=1)
    top.set_ylabel(r'Neutrino flux, $E_\nu^2 \Phi_\alpha$ [GeV cm$^{-2}$ s$^{-1}$ sr$^{-1}$]', fontsize=10)
    leg = top.legend([Line2D([], [], color=COLOR[f], marker=MARKER[f], markersize=4, lw=1.3) for f in FLAVORS]
                     + [Line2D([], [], color='0.75', lw=2.0)], [TEX[f] for f in FLAVORS] + ['Assumed flux'],
                     loc='upper right', ncol=4, columnspacing=1.0, title_fontsize=9, title=TITLE[flux], frameon=True,
                     fancybox=False, edgecolor='k', fontsize=9, handlelength=1.6, borderpad=0.4)
    leg.get_frame().set_linewidth(0.6)
    ic_label = r'IceCube combined fit (2026), all flavors$\,/\,3$'
    if flux.startswith('cooling'):                 # the label along the band's upper edge
        i0, i1 = np.searchsorted(eb, 3.0e5), np.searchsorted(eb, 2.0e6)
        p0 = top.transData.transform((np.log10(eb[i0]), hi_b[i0]))
        p1 = top.transData.transform((np.log10(eb[i1]), hi_b[i1]))
        ang = np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))
        top.annotate(ic_label, xy=(np.log10(eb[i0]), hi_b[i0]), xytext=(2, 3), textcoords='offset points',
                     rotation=ang, rotation_mode='anchor', ha='left', va='bottom', fontsize=7.5, color='0.4')
    elif flux.startswith('lorentz'):               # below the band, a leader up to it
        i0 = np.searchsorted(eb, 4.0e4)
        top.annotate(ic_label.replace(', all', ',\nall'), xy=(np.log10(eb[i0]), lo_b[i0]), xytext=(4.3, 4.0e-9),
                     textcoords='data', ha='left', va='center', fontsize=7.5, color='0.4', linespacing=1.2,
                     arrowprops=dict(arrowstyle='-', color='0.5', lw=0.6, shrinkA=1, shrinkB=0))
    else:                                          # in clear space, a leader to the band
        i0 = np.searchsorted(eb, 2.2e5)
        top.annotate(ic_label.replace(', all', ',\nall'), xy=(np.log10(eb[i0]), hi_b[i0]), xytext=(5.0, 3.6e-8),
                     textcoords='data', ha='left', va='center', fontsize=7.5, color='0.4', linespacing=1.2,
                     arrowprops=dict(arrowstyle='-', color='0.5', lw=0.6, shrinkA=1, shrinkB=0))
    top.text(0.015, 0.04, 'Measured by IceCube, KM3NeT, Baikal-GVD, P-ONE,\nTRIDENT, NEON, HUNT, and IceCube-Gen2, '
             '68\\% C.L.', transform=top.transAxes, ha='left', va='bottom', fontsize=9, linespacing=1.3)

    # bottom: one triangle per decade
    for k, ax in enumerate(tris):
        if k == 0 and not first:
            ax.axis('off')
            continue
        dec = style.DECADES[k]
        triangle_axes(ax, labels=(k == (0 if first else 1)))
        scans = {}
        for s, _ in style.SETS:
            pts, d, t = data.triangle(flux, s, dec)
            scans[s] = triangulation(pts, t), d
            region(ax, *scans[s], style.REGION_COLOR[s])
        for f, m, c, lb in allmarks:               # inside all eight's region, the dark one: a white edge
            v8 = value_at(*scans['all_eight'], f)
            on_dark = np.isfinite(v8) and v8 < LEVEL_2D
            ax.plot(*tri_xy(f[0], f[1]), ls='none', marker=m, markerfacecolor=c,
                    markeredgecolor='white' if on_dark else 'k', markeredgewidth=0.7,
                    markersize={'*': 6.5, 'D': 3.8}.get(m, 4.5), zorder=6)
        ax.text(0.5, 0.95, style.DECADE_TEX[dec], ha='center', va='bottom', fontsize=9)
    if first:
        tris[0].text(0.13, 0.035, 'All regions\n68\\% C.L.', ha='left', va='bottom', fontsize=5.8, color='white',
                     linespacing=1.15, zorder=7)
    for e in extra:
        tris[2 if first else 1].annotate(e['text'], xy=tri_xy(e['f'][0], e['f'][1]), xytext=e['xytext'],
                                         textcoords='data', ha=e['ha'], va=e['va'], fontsize=7, linespacing=1.2,
                                         zorder=7, arrowprops=dict(arrowstyle='-', color='0.3', lw=0.6, shrinkA=1,
                                                                   shrinkB=3.5, relpos=e['relpos']))
    h_sets = [Patch(facecolor=style.REGION_COLOR[s], edgecolor='none') for s, _ in style.SETS]
    l_sets = [name for _, name in style.SETS]
    h_src = [Line2D([], [], ls='none', marker=m, markerfacecolor=c, markeredgecolor='k', markeredgewidth=0.6,
                    markersize=5) for _, m, c, _ in marks]
    l_src = [lb for *_, lb in marks]
    kw = dict(frameon=True, fancybox=False, edgecolor='k', fontsize=7, handlelength=1.2, borderpad=0.4,
              labelspacing=0.35, columnspacing=1.2)
    if first:
        kw.update(fontsize=6.6, handlelength=1.0, handletextpad=0.5)
        k_sets = fig.legend(h_sets, l_sets, loc='lower left', bbox_to_anchor=(left, 0.03 / H, right - left, 0),
                            mode='expand', ncol=3, borderaxespad=0.0, **{**kw, 'fontsize': 8.5, 'handlelength': 1.4})
        x_gap = left + 2 * width
        y_top = fig.transFigure.inverted().transform(tris[1].transData.transform((0.5, np.sqrt(3) / 2)))[1]
        kw_src = dict(kw) if len(marks) == 3 else {**kw, 'fontsize': 6.1, 'labelspacing': 0.2, 'borderpad': 0.3}
        k_src = fig.legend(h_src, l_src, loc='upper center', bbox_to_anchor=(x_gap, y_top), ncol=1,
                           borderaxespad=0.0, **kw_src)
        keys = [k_sets, k_src]
    else:
        l_sets[0] = l_sets[0].replace('KM3NeT + ', 'KM3NeT\n+ ')
        keys = [tris[0].legend(h_sets, l_sets, loc='upper left', bbox_to_anchor=(0.0, 0.95), **kw),
                tris[0].legend(h_src, l_src, loc='lower left', bbox_to_anchor=(0.0, 0.05), **kw)]
        tris[0].add_artist(keys[0])
    for lg in keys:
        lg.get_frame().set_linewidth(0.6)
    return fig


# ---- Fig. 2 -----------------------------------------------------------------------------------------------------------
STRIPS = [[('sequence_n_pi_mud', r'$n$ decay $\to$ $\pi$ decay $\to$ $\mu$-damped'),
           ('neutron_decay_bump', r'Bump from $n$ decay at 1.4~PeV'),
           ('cooling_B1e5G', r'Cooling of muons and pions, $B = 10^5$~G')],
          [('decay_tau_m_1e3', r'Decay of $\nu_2$ and $\nu_3$, $\tau / m = 10^3$~s~eV$^{-1}$'),
           ('lorentz_violation_d4', r'Lorentz violation, $d = 4$, $E_{\rm LIV} = 200$~TeV')]]


def compositions_figure(strips=STRIPS):
    """One strip per assumed flux: energy left to right, the three flavor fractions at Earth stacked to fill it; dashed
    white lines at the thirds. One column wide."""
    fs = dict(label=9, tick=8, title=8, key=8)
    n = sum(len(g) for g in strips)
    h_strip, h_title, h_gap, h_group = 0.33, 0.16, 0.04, 0.09
    top_pad, bottom_pad = 0.27, 0.38
    H = top_pad + bottom_pad + n * (h_strip + h_title + h_gap) + (len(strips) - 1) * h_group
    h_strip += 0.3 * H / n
    H *= 1.3
    fig = plt.figure(figsize=(style.COLUMN, H))
    left, right = 0.12, 0.975
    y = H - top_pad
    axes = []
    for g, cases in enumerate(strips):
        if g:
            y -= h_group
        for flux, label in cases:
            y -= h_title
            ax = fig.add_axes([left, (y - h_strip) / H, right - left, h_strip / H])
            E, fr = data.composition_at_earth(flux)
            x = np.log10(E)
            lo = np.zeros_like(x)
            for j, f in enumerate(FLAVORS):
                ax.fill_between(x, lo, lo + fr[j], color=COLOR[f], lw=0, alpha=0.88)
                lo = lo + fr[j]
            for v in (1 / 3, 2 / 3):
                ax.axhline(v, color='w', lw=0.4, ls=(0, (2.5, 2.5)), alpha=0.9)
            ax.text(0.0, 1.04, label, transform=ax.transAxes, fontsize=fs['title'], ha='left', va='bottom')
            ax.set_xlim(3, 7)
            ax.set_ylim(0, 1)
            ax.set_yticks([0, 0.5, 1])
            ax.set_yticklabels(['0', '0.5', '1'])
            ax.yaxis.set_minor_locator(plt.MultipleLocator(0.1))
            ax.set_xticks([3, 4, 5, 6, 7])
            ax.set_xticklabels([])
            ax.xaxis.set_minor_locator(plt.MultipleLocator(1 / 3))
            ax.tick_params(which='both', direction='in', labelsize=fs['tick'] - 1, width=0.5, top=True, right=True,
                           color='w', labelcolor='k', pad=2.0)
            ax.tick_params(which='major', length=3.0)
            ax.tick_params(which='minor', length=1.8)
            for s in ax.spines.values():
                s.set_linewidth(0.5)
            axes.append(ax)
            y -= h_strip + h_gap
    axes[-1].set_xticklabels([rf'$10^{{{t}}}$' for t in (3, 4, 5, 6, 7)], fontsize=fs['tick'])
    axes[-1].set_xlabel(r'Neutrino energy, $E_\nu$ [GeV]', fontsize=fs['label'], labelpad=1)
    ylab = fig.text(0.03, (bottom_pad + (H - top_pad - bottom_pad) / 2) / H,
                    r'Flavor fraction at Earth, $f_{\alpha, \oplus}$', rotation=90, ha='center', va='center',
                    fontsize=fs['label'])
    fig.canvas.draw()                              # the label 5 pt left of the widest tick label
    rend = fig.canvas.get_renderer()
    x_tl = min(t.get_window_extent(rend).x0 for ax in axes for t in ax.get_yticklabels() if t.get_text())
    w = ylab.get_window_extent(rend).width
    ylab.set_x((x_tl - 5 / 72 * fig.dpi - w / 2) / fig.bbox.width)
    leg = fig.legend([Patch(facecolor=COLOR[f], alpha=0.88) for f in FLAVORS], [TEX[f] for f in FLAVORS],
                     loc='upper left', bbox_to_anchor=(left, 1 - 0.02 / H, right - left, 0), mode='expand', ncol=3,
                     fontsize=fs['key'], frameon=True, fancybox=False, edgecolor='k', borderaxespad=0.0,
                     handlelength=1.3, handletextpad=0.5, borderpad=0.35)
    leg.get_frame().set_linewidth(0.5)
    return fig


# ---- Figs. 4, E.2 -----------------------------------------------------------------------------------------------------
CLASSES = ((1.0, r'$n$ decay'), (1 / 3, r'$\pi$ decay'), (0.0, r'$\mu$-damped'))
CHARM_CLASSES = ((1.0, r'$n$ decay'), (0.5, 'charm'), (1 / 3, r'$\pi$ decay'), (0.0, r'$\mu$-damped'))
SOURCE_TITLES = {'sequence_n_pi_mud': r'Sources change with energy: $n$ decay $\to$ $\pi$ decay $\to$ $\mu$-damped',
                 'neutron_decay_bump': r'$\pi$ decay at the sources, plus a bump from $n$ decay at 1.4~PeV',
                 'sequence_pi_charm': r'Slow-jet supernovae: $\pi$ decay $\to$ charm at 100~TeV',
                 'pion_decay_plus_charm': r'$\pi$ decay plus charm, half the flux at 1~PeV'}


def source_fraction_figure(cases=('sequence_n_pi_mud', 'neutron_decay_bump'), classes=CLASSES, cl_label=(3, None)):
    """The nu_e fraction at the sources per decade (68% C.L. thick, 95% thin, best fit open circle) for two assumed
    fluxes, the three sets side by side in each decade; the assumed f_e,S as a grey line; the source classes dashed.
    cl_label: (decade, height of the 68% label or None) of the bar beside which the C.L.s are named."""
    sf = data.load('source_nue_fraction.json')['cases']
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 2.75), sharey=True, gridspec_kw=dict(wspace=0.10))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.15, top=0.775)
    dx = (-0.15, 0.0, 0.15)
    for k, (ax, flux) in enumerate(zip(axes, cases)):
        c_ = sf[flux]
        for v, lab in classes:
            ax.axhline(v, color='0.75', lw=0.6, ls=(0, (3, 2)), zorder=0)
            if k == 0:
                below = v == 1.0
                ax.text(4.0, v - 0.015 if below else v + 0.015, lab, ha='center', va='top' if below else 'bottom',
                        fontsize=6.5, color='0.4')
        for e in (4.0, 5.0, 6.0):
            ax.axvline(e, color='0.85', lw=0.6, zorder=0)
        ax.plot(c_['assumed']['log10_E'], c_['assumed']['f_e_source'], color='0.55', lw=1.6, zorder=1)
        for (s, _), d in zip(style.SETS, dx):
            col = style.SET_COLOR[s]
            for g, dec in enumerate(style.DECADES):
                v = c_['results'][s][dec]
                xc = 3.5 + g + d
                ax.plot([xc, xc], v['cl95'], color=col, lw=1.1, solid_capstyle='butt', zorder=2)
                ax.plot([xc, xc], v['cl68'], color=col, lw=3.2, solid_capstyle='butt', zorder=3)
                ax.plot([xc], [v['best']], ls='none', marker='o', markersize=3.6, markerfacecolor='white',
                        markeredgecolor=col, markeredgewidth=1.0, zorder=4)
                if k == 0 and g == cl_label[0] and s == style.SETS[0][0]:
                    kw = dict(ha='right', va='center', fontsize=6.5, color='0.3')
                    y68 = 1.35 * 0.5 * sum(v['cl68']) if cl_label[1] is None else cl_label[1]
                    ax.text(xc - 0.05, y68, r'68\% C.L.', **kw)
                    ax.text(xc - 0.05, 0.5 * (v['cl68'][1] + v['cl95'][1]), r'95\% C.L.', **kw)
        ax.set_xlim(3, 7)
        ax.set_ylim(-0.05, 1.05)
        ax.set_xticks([3, 4, 5, 6, 7])
        ax.set_xticklabels([rf'$10^{{{t}}}$' if (t < 7 or k == 1) else '' for t in (3, 4, 5, 6, 7)])
        ax.yaxis.set_minor_locator(plt.MultipleLocator(0.05))
        style.ticks(ax)
        ax.tick_params(axis='x', which='minor', bottom=False, top=False)
        ax.tick_params(axis='x', which='major', pad=5.0)
        ax.add_patch(FancyBboxPatch((0.0, 1.035), 1.0, 0.105, boxstyle='round,pad=0,rounding_size=0.02',
                                    transform=ax.transAxes, clip_on=False, facecolor='white', edgecolor='black',
                                    lw=matplotlib.rcParams['axes.linewidth']))
        ax.text(0.5, 1.0875, SOURCE_TITLES[flux], transform=ax.transAxes, ha='center', va='center', fontsize=7.5)
    axes[0].set_ylabel(r'$\nu_e$ fraction at the sources, $f_{e,{\rm S}}$', fontsize=9)
    fig.supxlabel(r'Neutrino energy, $E_\nu$ [GeV]', fontsize=9, y=0.012)
    leg = fig.legend([Line2D([], [], color=style.SET_COLOR[s], lw=3.2) for s, _ in style.SETS],
                     [n for _, n in style.SETS], loc='lower left', bbox_to_anchor=(0.085, 0.885, 0.90, 0),
                     mode='expand', ncol=3, fontsize=7.5, frameon=True, fancybox=False, edgecolor='k',
                     borderaxespad=0.0, handlelength=1.4)
    leg.get_frame().set_linewidth(0.6)
    return fig


# ---- Fig. 7 -----------------------------------------------------------------------------------------------------------
LIMIT_PANELS = [('decay', r'Neutrino decay', r'Lower limit on $\tau/m$ of $\nu_2$, $\nu_3$ [s eV$^{-1}$]', (10, 1e5)),
                ('lorentz_violation_d4', r'Lorentz violation, $d = 4$', r'Upper limit on $\kappa_4$', (3e-36, 1e-30)),
                ('lorentz_violation_d6', r'Lorentz violation, $d = 6$', r'Upper limit on $\kappa_6$ [GeV$^{-2}$]',
                 (2e-49, 1e-41))]
# present and projected limits, for comparison: Valera et al. 2024, Table II (95%, sources free: IceCube today, seven
# telescopes in 2035, ranges over source populations); the CMB on invisible decay; IceCube 2022 (Nature Physics), one
# coefficient at a time (a different term from ours: magnitudes only)
PRESENT = {'decay': [('band', (26, 219), 'IceCube\ntoday'), ('band', (182, 2631), 'Projected,\n2035')],
           'lorentz_violation_d4': [('line', 2e-31, r'IceCube, $\mathring{c}^{(4)}_{\tau\tau}$ alone')],
           'lorentz_violation_d6': [('line', 3e-42, r'IceCube, $\mathring{c}^{(6)}_{\tau\tau}$ alone')]}


def limits_figure():
    """One panel per model; one row per set of telescopes, an arrow from the limit with one composition at all energies
    (open marker) to the limit with one composition per decade (filled). The composition at the sources free."""
    L = data.load('limits/limits.json')['limits']
    fig = plt.figure(figsize=(WIDTH, 2.55))
    gs = fig.add_gridspec(1, 3, left=0.02, right=0.985, bottom=0.2, top=0.74, wspace=0.08)
    axes = [fig.add_subplot(gs[0, k]) for k in range(3)]
    rows = {s: y for (s, _), y in zip(style.SETS, (2, 1, 0))}
    for ax, (scen, title, xlabel, xlim) in zip(axes, LIMIT_PANELS):
        for typ, v, lab in PRESENT[scen]:
            if typ == 'band':
                ax.axvspan(*v, color='0.88' if lab.startswith('IceCube') else '0.94', lw=0, zorder=0)
                ax.text(np.sqrt(v[0] * v[1]), 2.95, lab, ha='center', va='center', fontsize=6.5, color='0.35',
                        linespacing=1.1)
            else:
                ax.axvline(v, color='0.55', lw=0.9, zorder=0)
                ax.text(v / 1.35, 1.0, lab, rotation=90, ha='right', va='center', fontsize=6.5, color='0.35')
        for s, _ in style.SETS:
            c, y = style.SET_COLOR[s], rows[s]
            one = L[s][scen]['one_composition_all_energies']['sources_free']
            dec = L[s][scen]['one_composition_per_decade']['sources_free']
            ax.annotate('', xy=(dec, y), xytext=(one, y), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.3,
                        mutation_scale=8, shrinkA=3.5, shrinkB=3.5), zorder=3)
            ax.plot([one], [y], ls='none', marker='o', markersize=5.5, markerfacecolor='white', markeredgecolor=c,
                    markeredgewidth=1.3, zorder=4)
            ax.plot([dec], [y], ls='none', marker='o', markersize=5.5, color=c, zorder=4)
        if scen == 'decay':                        # the CMB, off the axis to the right
            ax.annotate(r'CMB: $10^7$--$10^8$', xy=(0.995, 0.55), xycoords='axes fraction', xytext=(-3, 0),
                        textcoords='offset points', ha='right', va='center', fontsize=6.5, color='0.35')
            ax.annotate('', xy=(1.0, 0.47), xytext=(0.80, 0.47), xycoords='axes fraction',
                        arrowprops=dict(arrowstyle='-|>', color='0.45', lw=0.8, mutation_scale=7))
        ax.set_xscale('log')
        ax.set_xlim(*xlim)
        ax.set_ylim(-0.6, 3.45)
        ax.set_yticks([])
        ax.set_title(title, fontsize=FS['title'])
        ax.set_xlabel(xlabel, fontsize=FS['label'] - 1)
        style.ticks(ax)
        ax.tick_params(axis='y', which='both', left=False, right=False, labelleft=False)
        ax.xaxis.set_major_locator(matplotlib.ticker.LogLocator(numticks=12))
        ax.xaxis.set_minor_locator(matplotlib.ticker.LogLocator(subs=np.arange(2, 10), numticks=12))
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    axes[2].xaxis.set_major_locator(matplotlib.ticker.LogLocator(numticks=5))
    h = ([Line2D([], [], ls='none', marker='o', markersize=5.5, color=style.SET_COLOR[s]) for s, _ in style.SETS]
         + [Line2D([], [], ls='none', marker='o', markersize=5.5, markerfacecolor='white', markeredgecolor='k',
                   markeredgewidth=1.1),
            Line2D([], [], ls='none', marker='o', markersize=5.5, color='k'), Patch(facecolor='0.88', edgecolor='none')])
    lab = ([n for _, n in style.SETS] + [r'One composition at all energies (1~TeV--10~PeV)',
                                       'One composition per decade', 'Present and projected limits'])
    order = [0, 3, 1, 4, 2, 5]
    leg = fig.legend([h[i] for i in order], [lab[i] for i in order], loc='lower left',
                     bbox_to_anchor=(0.02, 0.83, 0.965, 0), mode='expand', ncol=3, fontsize=FS['key'] - 0.5,
                     frameon=True, fancybox=False, edgecolor='k', borderaxespad=0.0, handletextpad=0.4)
    leg.get_frame().set_linewidth(0.6)
    return fig


# ---- Fig. 8 -----------------------------------------------------------------------------------------------------------
ECHO_ROWS = dict(today='Standard', echoes='With echoes', inelasticity='With visible\ninelasticity',
                 both='With echoes and\nvisible inelasticity')


def echoes_figure():
    """Four rows (standard; with echoes; with visible inelasticity; with both) of the four decades' triangles, each with
    the three sets' 68% C.L. regions, and pion decay with standard mixing, the assumed composition."""
    f0 = data.load('composition_per_decade/pion_decay.json')['true_composition']['0.1-1 PeV']
    fig, axs = plt.subplots(4, 4, figsize=(WIDTH, 6.15))
    fig.subplots_adjust(left=0.085, right=0.995, top=0.955, bottom=0.075, wspace=0.0, hspace=0.07)
    grids = {(s, dec): data.echoes(s, dec) for s, _ in style.SETS for dec in style.DECADES}
    for r, case in enumerate(ECHO_ROWS):
        for g, dec in enumerate(style.DECADES):
            ax = axs[r, g]
            triangle_axes(ax, labels=(r == 3 and g == 0))
            ax.set_ylim(-0.155, 0.89)
            for s, _ in style.SETS:
                fe, fmu, G = grids[s, dec]
                region(ax, *grid_triangulation(fe, fmu, G[case]), style.REGION_COLOR[s])
            ax.plot(*tri_xy(f0[0], f0[1]), ls='none', marker='o', markerfacecolor='#fa8072', markeredgecolor='k',
                    markeredgewidth=0.5, markersize=3.8, zorder=6)
            if r == 0:
                ax.text(0.5, 0.92, style.DECADE_TEX[dec], ha='center', va='bottom', fontsize=9, clip_on=False)
        axs[r, 0].text(-0.33, 0.37, ECHO_ROWS[case], rotation=90, ha='center', va='center', fontsize=9,
                       transform=axs[r, 0].transData, linespacing=1.15, clip_on=False,
                       bbox=dict(boxstyle='round,pad=0.35', fc='white', ec='k', lw=0.6))
    leg = fig.legend([Patch(facecolor=style.REGION_COLOR[s], edgecolor='none') for s, _ in style.SETS],
                     [n for _, n in style.SETS], loc='lower center', bbox_to_anchor=(0.54, 0.0), ncol=3, fontsize=8,
                     frameon=True, fancybox=False, edgecolor='k', handlelength=1.6, columnspacing=1.4)
    leg.get_frame().set_linewidth(0.6)
    return fig


# ---- Fig. B.2 ---------------------------------------------------------------------------------------------------------
def steps_figure():
    """The significance with which the composition is seen to change with energy, against the energy of a sharp step
    between two source classes; one panel per pair of classes."""
    ed = data.load('energy_dependence.json')['steps']
    fig, axes = plt.subplots(2, 3, figsize=(WIDTH, 4.3), sharex=True, sharey=True,
                             gridspec_kw=dict(left=0.08, right=0.99, bottom=0.1, top=0.94, hspace=0.3, wspace=0.08))
    titles = {'n_to_pi': r'$n$ decay to $\pi$ decay', 'pi_to_mud': r'$\pi$ decay to $\mu$-damped',
              'mub_to_mud': r'$\mu$ decay to $\mu$-damped', 'n_to_mud': r'$n$ decay to $\mu$-damped',
              'mud_to_charm': r'$\mu$-damped to charm', 'pi_to_charm': r'$\pi$ decay to charm'}
    for a, (pair, v) in zip(axes.ravel(), ed.items()):
        for s, _ in style.SETS:
            a.plot(10 ** np.array(v['log10_E_step_GeV']), v['sigma'][s], color=style.SET_COLOR[s], marker='o', ms=3,
                   lw=1.3)
        a.axhline(3, color='0.5', lw=0.6)
        a.set_title(titles[pair], loc='left', fontsize=FS['title'], pad=3)
        style.ticks(a)
    a = axes[0, 0]
    a.set_xscale('log')
    a.set_xlim(7e3, 1.4e7)
    a.set_ylim(0, 11)
    a.set_yticks([0, 2, 4, 6, 8, 10])
    a.yaxis.set_minor_locator(plt.MultipleLocator(1))
    for a in axes[1]:
        a.set_xlabel(r'Energy of the step, $E_t$ [GeV]', fontsize=FS['label'])
    for a in axes[:, 0]:
        a.set_ylabel(r'Energy dependence seen [$\sigma$]', fontsize=FS['label'])
    style.key(axes[1, 2], [Line2D([], [], color=style.SET_COLOR[s], lw=1.5) for s, _ in style.SETS],
              [n for _, n in style.SETS], 'upper right', borderaxespad=0.5)
    return fig


# ---- Fig. D.1 ---------------------------------------------------------------------------------------------------------
SCAN_PANELS = {'cooling': ('B_gauss', r'Magnetic field, $B$ [G]', True, 1e5, r'Cooling, $B = 10^5$~G assumed'),
               'neutron_decay_bump': ('strength', 'Bump strength / benchmark', False, 1.0, r'Bump from $n$ decay'),
               'decay': ('tau_over_m_s_per_eV', r'Lifetime over mass of $\nu_2$, $\nu_3$, $\tau/m$ [s eV$^{-1}$]', True,
                         None, 'Neutrino decay'),
               'lorentz_violation_d4': ('kappa_4', r'Coefficient, $\kappa_4$', True, None, r'Lorentz violation, $d = 4$'),
               'lorentz_violation_d6': ('kappa_6_per_GeV2', r'Coefficient, $\kappa_6$ [GeV$^{-2}$]', True, None,
                                        r'Lorentz violation, $d = 6$')}
ANALYSES = [('one_composition_all_energies', r'One composition at all energies (1~TeV--10~PeV)', (0, (4, 2))),
            ('one_composition_per_decade', 'One composition per decade', '-')]


def _profile_panel(ax, scen, ylabel):
    x_key, xlabel, logx, x_true, title = SCAN_PANELS[scen]
    for s, _ in style.SETS:
        d = data.limit_scan(scen, s)
        x = data.array(d[x_key])
        for a, _, ls in ANALYSES:
            ax.plot(x, np.maximum(np.nanmin(d['delta_chi2'][a], axis=1), 1e-2), color=style.SET_COLOR[s], ls=ls,
                    lw=1.3)
    ax.axhline(3.84, color='0.5', lw=0.6)
    if x_true is not None:
        ax.axvline(x_true, color='0.5', lw=0.6, ls=':')
    ax.set_yscale('log')
    ax.set_ylim(0.1, 1e3)
    if logx:
        ax.set_xscale('log')
    ax.set_xlabel(xlabel, fontsize=8.5)
    if ylabel:
        ax.set_ylabel(r'$\Delta\chi^2$, source free', fontsize=9)
    else:
        ax.tick_params(labelleft=False)
    ax.set_title(title, fontsize=8.5)
    ax.tick_params(which='both', direction='in', top=True, right=True, labelsize=7.5)


def limit_scans_figure():
    """Delta chi^2, minimized over the composition at the sources, against each model's parameter: three sets (colors),
    one composition at all energies (dashed) and one per decade (solid), the 95% C.L. line."""
    fig = plt.figure(figsize=(WIDTH, 5.0))
    gs = fig.add_gridspec(2, 6, left=0.09, right=0.985, bottom=0.09, top=0.84, wspace=0.24, hspace=0.42)
    top = [fig.add_subplot(gs[0, 1:3]), fig.add_subplot(gs[0, 3:5])]
    bottom = [fig.add_subplot(gs[1, 0:2]), fig.add_subplot(gs[1, 2:4]), fig.add_subplot(gs[1, 4:6])]
    for k, ax in enumerate(top):
        _profile_panel(ax, ('cooling', 'neutron_decay_bump')[k], ylabel=(k == 0))
    for k, ax in enumerate(bottom):
        _profile_panel(ax, ('decay', 'lorentz_violation_d4', 'lorentz_violation_d6')[k], ylabel=(k == 0))
    sets = [Line2D([], [], color=style.SET_COLOR[s], lw=2) for s, _ in style.SETS]
    an = [Line2D([], [], color='k', ls=ls, lw=1.3) for *_, ls in ANALYSES]
    h = [sets[0], an[0], Line2D([], [], color='0.5', lw=0.6, ls=':'), sets[1], an[1], sets[2],
         Line2D([], [], color='0.5', lw=0.6)]
    lab = [style.SETS[0][1], ANALYSES[0][1], 'Assumed value', style.SETS[1][1], ANALYSES[1][1], style.SETS[2][1],
           r'$\Delta\chi^2 = 3.84$ (95\% C.L.)']
    fig.canvas.draw()                              # the legend above the top row's titles, as wide as the bottom row
    rend = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    x0, x1 = bottom[0].get_position().x0, bottom[-1].get_position().x1
    ytop = max(inv.transform(ax.title.get_window_extent(rend))[1, 1] for ax in top)
    leg = fig.legend(h, lab, loc='lower left', bbox_to_anchor=(x0, ytop + 0.015, x1 - x0, 0.0), mode='expand', ncol=3,
                     frameon=True, fancybox=False, edgecolor='k', borderaxespad=0.0, fontsize=7.5)
    leg.get_frame().set_linewidth(0.6)
    return fig


# ---- Fig. G.1 ---------------------------------------------------------------------------------------------------------
def sets_figure(flux='pion_decay', decades=('10-100 TeV', '0.1-1 PeV', '1-10 PeV')):
    """The 68% C.L. half-width of each flavor fraction at Earth, per decade, for six sets of telescopes."""
    R = data.composition_per_decade(flux)['results']
    labels = {'10-100 TeV': '10--100\nTeV', '0.1-1 PeV': '0.1--1\nPeV', '1-10 PeV': '1--10\nPeV', '1-10 TeV': '1--10\nTeV'}
    fig, axs = plt.subplots(1, 3, figsize=(WIDTH, 2.75), sharey=True)
    fig.subplots_adjust(left=0.075, right=0.995, top=0.97, bottom=0.40, wspace=0.06)
    x = np.arange(len(decades))
    handles = []
    for s, lab, c, ls, m in style.SETS_ALL:
        if s not in R:
            continue
        for ax, f in zip(axs, FLAVORS):
            y = [R[s][d][f'f_{f}']['half_width_68'] for d in decades]
            ax.plot(x, y, ls=ls, color=c, lw=1.3, marker=m, ms=4.5, mec='k', mew=0.4)
        handles.append((Line2D([], [], ls=ls, color=c, lw=1.3, marker=m, ms=4.5, mec='k', mew=0.4), lab))
    for ax, f in zip(axs, FLAVORS):
        ax.set_yscale('log')
        ax.set_ylim(0.015, 0.6)
        ax.set_yticks([0.02, 0.05, 0.1, 0.2, 0.5])
        ax.set_yticklabels(['0.02', '0.05', '0.1', '0.2', '0.5'])
        ax.set_xlim(-0.35, len(decades) - 0.65)
        ax.set_xticks(x)
        ax.set_xticklabels([labels[d] for d in decades], fontsize=FS['tick'])
        ax.minorticks_on()
        style.ticks(ax)
        ax.xaxis.set_tick_params(which='minor', bottom=False, top=False)
        ax.text(0.95, 0.95, style.FRACTION[f], transform=ax.transAxes, ha='right', va='top', fontsize=FS['label'],
                bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='k', lw=0.6))
    axs[0].set_ylabel(r'68\% C.L. half-width', fontsize=FS['label'])
    fig.supxlabel(r'Neutrino energy', fontsize=FS['label'], y=0.175)
    leg = fig.legend([h for h, _ in handles], [lb for _, lb in handles], loc='lower center',
                     bbox_to_anchor=(0.54, 0.0), ncol=3, fontsize=FS['key'], frameon=True, fancybox=False,
                     edgecolor='k', handlelength=2.6, borderpad=0.4, labelspacing=0.3, columnspacing=1.2)
    leg.get_frame().set_linewidth(0.6)
    return fig


# ---- more figures -----------------------------------------------------------------------------------------------------
def flux_per_bin_figure(flux):
    """The flux of each flavor fitted bin by bin (68% C.L.), one panel per set of telescopes for which it was fitted,
    with the assumed flux."""
    import os
    sets = [(s, lab) for s, lab in [('icecube', 'IceCube')] + [(s, l) for s, l, *_ in style.SETS_ALL]
            if os.path.exists(data.DATA / 'flux_per_bin' / f'{flux}__{s}.json')]
    short = {'icecube': 'IceCube', 'icecube_km3net_gvd': 'IceCube + KM3NeT + Baikal-GVD',
             'icecube_km3net_gvd_pone_gen2': 'IceCube + KM3NeT + Baikal-GVD\n+ P-ONE + IceCube-Gen2',
             'icecube_km3net_gvd_pone_trident': 'IceCube + KM3NeT + Baikal-GVD\n+ P-ONE + TRIDENT',
             'icecube_km3net_gvd_pone_neon': 'IceCube + KM3NeT + Baikal-GVD\n+ P-ONE + NEON',
             'icecube_km3net_gvd_pone_hunt': 'IceCube + KM3NeT + Baikal-GVD\n+ P-ONE + HUNT',
             'all_eight': 'All eight'}
    n = len(sets)
    ncol = min(n, 4)
    nrow = int(np.ceil(n / ncol))
    H = 2.05 * nrow + 0.75
    fig, axes = plt.subplots(nrow, ncol, figsize=(WIDTH, H), sharex=True, sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.09, right=0.99, top=1 - 0.78 / H, bottom=0.42 / H, wspace=0.06, hspace=0.42)
    E, phi, _ = data.assumed_flux(flux)
    keep = (E >= 1e3) & (E <= 1e7)
    shift = dict(e=-0.065, mu=0.0, tau=0.065)
    for ax, (s, lab) in zip(axes.flat, sets):
        for k, f in enumerate(FLAVORS):
            ax.plot(np.log10(E[keep]), E[keep] ** 2 * phi[k, keep], color=LIGHT[f], lw=1.6, zorder=1)
        for b in data.flux_per_bin(flux, s):
            xc = 0.5 * (b['log10_E_lo'] + b['log10_E_hi'])
            for f in FLAVORS:
                y, (lo, hi) = b[f]['best'], b[f]['cl68']
                if lo <= 1e-10:                    # the interval reaches zero: a cap and a short arrow down
                    cap = min(hi, 4e-7 / 1.25)
                    ax.plot([xc + shift[f] - 0.03, xc + shift[f] + 0.03], [cap, cap], color=COLOR[f], lw=0.8, zorder=3)
                    ax.annotate('', xy=(xc + shift[f], cap / 2.6), xytext=(xc + shift[f], cap), zorder=3,
                                arrowprops=dict(arrowstyle='-|>', color=COLOR[f], lw=0.8, mutation_scale=5))
                else:
                    ax.errorbar([xc + shift[f]], [y], yerr=[[y - lo], [hi - y]], color=COLOR[f], marker=MARKER[f],
                                ms=2.5, elinewidth=0.9, lw=0, zorder=3)
        ax.set_yscale('log')
        ax.set_ylim(1e-10, 4e-7)
        ax.set_xlim(3, 7)
        ax.set_xticks([3, 4, 5, 6, 7])
        last = ax in axes[:, -1] or ax is axes.flat[n - 1]           # the right end labelled in the last column
        ax.set_xticklabels([rf'$10^{{{t}}}$' if (t < 7 or last) else '' for t in (3, 4, 5, 6, 7)])
        style.ticks(ax, 7.5)
        ax.set_title(short[s], fontsize=6.5, pad=3, linespacing=1.1)
    for ax in axes.flat[n:]:
        ax.axis('off')
    fig.supxlabel(r'Neutrino energy, $E_\nu$ [GeV]', fontsize=9, y=0.0)
    fig.supylabel(r'$E_\nu^2 \Phi_\alpha$ [GeV cm$^{-2}$ s$^{-1}$ sr$^{-1}$]', fontsize=9, x=0.0)
    fig.legend([Line2D([], [], color=COLOR[f], marker=MARKER[f], ms=3, lw=1.0) for f in FLAVORS]
               + [Line2D([], [], color='0.75', lw=1.6)], [TEX[f] for f in FLAVORS] + ['Assumed flux'],
               loc='upper center', ncol=4, fontsize=7.5, frameon=True, fancybox=False, edgecolor='k',
               bbox_to_anchor=(0.54, 1.0), title=TITLE.get(flux, flux) + r', 68\% C.L.',
               title_fontsize=7.5).get_frame().set_linewidth(0.6)
    return fig


SHORT_TITLE = {'pion_decay': r'$\pi$ decay', 'cooling_B1e3G': r'Cooling, $B = 10^3$~G',
               'cooling_B1e4G': r'Cooling, $B = 10^4$~G', 'cooling_B1e5G': r'Cooling, $B = 10^5$~G',
               'nue_bump': r'$\pi$ decay $+$ $\nu_e$ bump', 'neutron_decay_bump': r'$\pi$ decay $+$ $n$-decay bump',
               'decay_tau_m_1e3': r'Decay, $\tau/m = 10^3$~s~eV$^{-1}$', 'decay_tau_m_316': r'Decay, $\tau/m = 316$~s~eV$^{-1}$',
               'lorentz_violation_d4': r'Lorentz violation, $d = 4$', 'lorentz_violation_d6': r'Lorentz violation, $d = 6$',
               'sequence_n_pi_mud': r'$n \to \pi \to \mu$-damped, smooth',
               'sequence_n_pi_mud_sharp': r'$n \to \pi \to \mu$-damped, sharp',
               'sequence_pi_charm': r'$\pi$ decay $\to$ charm', 'pion_decay_plus_charm': r'$\pi$ decay $+$ charm'}


def assumed_fluxes_figure(fluxes):
    """E^2 times the flux of each flavor at Earth for each assumed flux, one panel each, with IceCube's measured flux."""
    n = len(fluxes)
    ncol = 3
    nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(WIDTH, 1.75 * nrow + 0.4), sharex=True, sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.09, right=0.99, top=1 - 0.35 / (1.75 * nrow + 0.4), bottom=0.45 / (1.75 * nrow + 0.4),
                        wspace=0.06, hspace=0.4)
    eb, lo, hi = data.icecube_band()
    for ax, flux in zip(axes.flat, fluxes):
        E, phi, _ = data.assumed_flux(flux)
        ax.fill_between(np.log10(eb), lo, hi, color=IC_BAND, lw=0)
        for k, f in enumerate(FLAVORS):
            ax.plot(np.log10(E), E ** 2 * phi[k], color=COLOR[f], lw=1.2)
        ax.set_yscale('log')
        ax.set_ylim(1e-10, 2e-7)
        ax.set_xlim(2, 8)
        ax.set_xticks([2, 4, 6, 8])
        last = ax in axes[:, -1] or ax is axes.flat[n - 1]
        ax.set_xticklabels([rf'$10^{{{t}}}$' if (t < 8 or last) else '' for t in (2, 4, 6, 8)])
        for e in (3.0, 7.0):
            ax.axvline(e, color='0.6', lw=0.6, ls=':')
        style.ticks(ax, 7.5)
        ax.set_title(SHORT_TITLE.get(flux, flux), fontsize=7, pad=2)
    for ax in axes.flat[n:]:
        ax.axis('off')
    fig.supxlabel(r'Neutrino energy, $E_\nu$ [GeV]', fontsize=9, y=0.0)
    fig.supylabel(r'$E_\nu^2 \Phi_\alpha$ [GeV cm$^{-2}$ s$^{-1}$ sr$^{-1}$]', fontsize=9, x=0.0)
    fig.legend([Line2D([], [], color=COLOR[f], lw=1.2) for f in FLAVORS] + [Patch(color=IC_BAND)],
               [TEX[f] for f in FLAVORS] + [r'IceCube (2026), all flavors$\,/\,3$, 68\% C.L.'], loc='upper center',
               ncol=4, fontsize=7.5, frameon=True, fancybox=False, edgecolor='k',
               bbox_to_anchor=(0.54, 1.0)).get_frame().set_linewidth(0.6)
    return fig
