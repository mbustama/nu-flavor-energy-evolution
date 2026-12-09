"""Reading the data behind the figures (the JSON files in data/).

Every JSON file holds a 'description' (one line), 'notes' (how to read it: units, conventions) and its numbers.
`load()` reads any of them; `describe()` prints what a file holds; the other functions are shortcuts for the files the
notebooks use most and return numpy arrays (None in a file becomes NaN).
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent          # the repository's top folder
DATA = ROOT / 'data'
FLAVORS = ('e', 'mu', 'tau')


def load(relpath):
    """The JSON file data/<relpath> as a dictionary."""
    return json.loads((DATA / relpath).read_text())


def describe(relpath):
    """Print what data/<relpath> holds: its description, its notes and its keys."""
    d = load(relpath)
    print(d['description'])
    for n in d['notes']:
        print(' -', n)
    print('Keys:', ', '.join(k for k in d if k not in ('description', 'notes')))


def array(x):
    """A list (of lists) with None as a float array with NaN."""
    return np.array(x, dtype=float)


def assumed_flux(flux):
    """One assumed flux (data/assumed_fluxes/<flux>.json): (E [GeV], Phi (3, nE) per flavor [GeV^-1 cm^-2 s^-1
    sr^-1], annotations)."""
    d = load(f'assumed_fluxes/{flux}.json')
    return array(d['energy_GeV']), np.array([array(d['flux'][f]) for f in FLAVORS]), d['annotations']


def composition_at_earth(flux, lo=1e3, hi=1e7):
    """The assumed flux's flavor composition at Earth between lo and hi GeV: (E, f (3, nE))."""
    E, phi, _ = assumed_flux(flux)
    keep = (E >= lo) & (E <= hi)
    return E[keep], phi[:, keep] / phi[:, keep].sum(axis=0)


def triangle(flux, telescopes, decade):
    """One flavor triangle (data/flavor_triangles/): (points (n, 3) of (f_e, f_mu, f_tau), Delta chi^2 (n,),
    triangles (m, 3)). decade: '1-10TeV', '10-100TeV', '0.1-1PeV' or '1-10PeV' (or as in style.DECADES)."""
    dec = decade.replace(' ', '')
    d = load(f'flavor_triangles/{flux}__{telescopes}__{dec}.json')
    return np.c_[d['f_e'], d['f_mu'], d['f_tau']], array(d['delta_chi2']), np.array(d['triangles'], int)


def flux_per_bin(flux, telescopes='all_eight'):
    """The flux of each flavor fitted bin by bin (data/flux_per_bin/): the list of bins, each a dict with log10_E_lo,
    log10_E_hi and, per flavor, E^2 Phi best, cl68, cl95 [GeV cm^-2 s^-1 sr^-1]."""
    return load(f'flux_per_bin/{flux}__{telescopes}.json')['bins']


def composition_per_decade(flux):
    """The composition per decade for every set of telescopes (data/composition_per_decade/<flux>.json): the dict
    results[telescopes][decade]['f_e' | 'f_mu' | 'f_tau'] -> best, cl68, cl95, half_width_68."""
    return load(f'composition_per_decade/{flux}.json')


def icecube_band():
    """IceCube's combined fit (2026), 68% band per flavor: (E [GeV], E^2 Phi low, high)."""
    d = load('icecube_combined_fit_2026.json')
    return array(d['energy_GeV']), array(d['E2_flux_lo']), array(d['E2_flux_hi'])


def source_compositions():
    """The source classes at the sources and at Earth, the mixing, and two limits at Earth (complete decay, no
    mixing)."""
    return load('source_compositions.json')


def limit_scan(scenario, telescopes):
    """One limit scan (data/limits/scans/): the dictionary, with delta_chi2[analysis] as arrays (parameter x f_e,S)."""
    d = load(f'limits/scans/{scenario}__{telescopes}.json')
    d['delta_chi2'] = {a: array(v) for a, v in d['delta_chi2'].items()}
    return d


def echoes(telescopes, decade):
    """The flavor composition with echoes and visible inelasticity (data/echoes_and_inelasticity/): (f_e axis, f_mu
    axis, {case: Delta chi^2 grid (n_e, n_mu)}), cases 'today' (standard), 'echoes', 'inelasticity', 'both'."""
    d = load(f'echoes_and_inelasticity/{telescopes}__{decade.replace(" ", "")}.json')
    return array(d['f_e']), array(d['f_mu']), {c: array(g) for c, g in d['delta_chi2'].items()}
