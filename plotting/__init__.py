"""Plotting code for the figures of "Measuring the energy evolution of the flavor composition of high-energy
astrophysical neutrinos".

    from plotting import data, style, triangles, figures

data: reading the JSON files in data/; style: type, colors, ticks, legends, saving; triangles: flavor triangles;
figures: the paper's figures, one function each. Importing the package loads the figures' style
(plotting/matplotlibrc: Palatino through LaTeX).
"""
from . import data, style, triangles, figures  # noqa: F401
