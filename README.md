# Measuring the energy evolution of the flavor composition of high-energy astrophysical neutrinos

The figures of the paper, more figures, the numbers behind every one of them, and the code that draws them. By Mauricio Bustamante (Niels Bohr Institute, University of Copenhagen), Qinrui Liu (Simon Fraser University; McDonald Institute) and Aaron C. Vincent (Queen's University; McDonald Institute). The paper: arXiv link to come.

The flavor composition of high-energy astrophysical neutrinos, the fractions of nu_e, nu_mu and nu_tau, can change with energy: from the sources (neutron decays, pion decays, pion decays whose muons lose energy) or from new physics on the way to Earth (neutrino decay, Lorentz violation). The paper forecasts how well IceCube, KM3NeT, Baikal-GVD and five planned telescopes (P-ONE, IceCube-Gen2, TRIDENT, NEON, HUNT) could measure the composition separately in each decade of energy between 1 TeV and 10 PeV, and what that would say about the sources and new physics.

Unless a file says otherwise: Asimov data from the assumed flux; IceCube 25 years (its MESE showers and double cascades and its through-going tracks), every other telescope 10 years; pion decay at the sources with IceCube's 2026 broken power law as the reference flux; standard mixing at NuFIT 6.1's best fit, normal ordering. The paper's three sets of telescopes: IceCube + KM3NeT + Baikal-GVD (the existing telescopes), plus P-ONE and IceCube-Gen2, plus TRIDENT, NEON and HUNT (all eight).

## How to use it

* **To look at a figure**: open its PDF in `figures/` (the paper's in `figures/paper/`, numbered as in the paper; the others in a folder per topic).
* **To use the numbers**: every file in `data/` is a JSON file with a one-line `description`, `notes` that say how to read it (units, conventions, confidence levels), and its numbers. In Python: `from plotting import data; data.describe("composition_per_decade/pion_decay.json")`, then `data.load(...)`.
* **To redraw the figures**: `pip install -r requirements.txt` (Python 3.12 tested), with a LaTeX installation on the path (the figures' text is typeset by LaTeX), then open a notebook in `notebooks/` and run all its cells, or run `python make_figures.py` to redraw every figure. Each notebook explains each of its figures: what it shows, how to read it, and which data files it uses.

## The repository

```
README.md          this file
LICENSE            the license (GNU GPL v3)
requirements.txt   the Python packages the notebooks need
make_figures.py    runs every notebook, redrawing every figure
notebooks/         one notebook per topic, each figure explained
plotting/          the plotting code the notebooks share, and the figures' style
figures/           the figures (PDF): paper/ and one folder per topic
data/              the numbers behind every figure and table (JSON)
```

## Figures

### The paper's figures (`figures/paper/`)

| File | Description |
|---|---|
| [`fig01_sequence.pdf`](figures/paper/fig01_sequence.pdf) | **Fig. 1.** The flavor composition decade by decade for sources that change with energy: neutron decay, then pion decay, then muon-damped. |
| [`fig02_compositions.pdf`](figures/paper/fig02_compositions.pdf) | **Fig. 2.** The flavor composition at Earth against energy for five assumed fluxes. |
| [`fig03_neutron_decay_bump.pdf`](figures/paper/fig03_neutron_decay_bump.pdf) | **Fig. 3.** Pion decay plus a bump from neutron decay at 1.4 PeV. |
| [`fig04_source_nue_fraction.pdf`](figures/paper/fig04_source_nue_fraction.pdf) | **Fig. 4.** The fraction of electron neutrinos at the sources, decade by decade, for the sources of Figs. 1 and 3. |
| [`fig05_decay.pdf`](figures/paper/fig05_decay.pdf) | **Fig. 5.** Invisible decay of nu_2 and nu_3, tau/m = 1e3 s/eV. |
| [`fig06_lorentz_violation_d4.pdf`](figures/paper/fig06_lorentz_violation_d4.pdf) | **Fig. 6.** Lorentz violation, dimension 4, E_LIV = 200 TeV. |
| [`fig07_limits.pdf`](figures/paper/fig07_limits.pdf) | **Fig. 7.** Limits on neutrino decay and Lorentz violation: one composition at all energies against one per decade. |
| [`fig08_echoes_and_inelasticity.pdf`](figures/paper/fig08_echoes_and_inelasticity.pdf) | **Fig. 8.** The flavor composition with echoes and visible inelasticity added (an estimate). |
| [`figB1_lorentz_violation_d6.pdf`](figures/paper/figB1_lorentz_violation_d6.pdf) | **Fig. B.1.** Lorentz violation, dimension 6, E_LIV = 200 TeV. |
| [`figB2_energy_dependence_steps.pdf`](figures/paper/figB2_energy_dependence_steps.pdf) | **Fig. B.2.** How strongly the change with energy is seen, against the energy of a step between two source classes. |
| [`figD1_limit_scans.pdf`](figures/paper/figD1_limit_scans.pdf) | **Fig. D.1.** Delta chi^2 against the parameter of each model, the composition at the sources free. |
| [`figE1_pion_decay_to_charm.pdf`](figures/paper/figE1_pion_decay_to_charm.pdf) | **Fig. E.1.** Sources that change from pion decay to charm at 100 TeV. |
| [`figE2_source_nue_fraction_charm.pdf`](figures/paper/figE2_source_nue_fraction_charm.pdf) | **Fig. E.2.** The fraction of electron neutrinos at the sources for two cases of prompt emission from charm. |
| [`figG1_telescope_sets.pdf`](figures/paper/figG1_telescope_sets.pdf) | **Fig. G.1.** The precision of each flavor fraction, per decade, for six sets of telescopes. |

### `figures/decade_by_decade/`

As Fig. 1, for more assumed fluxes.

| File |
|---|
| [`cooling_B1e5G.pdf`](figures/decade_by_decade/cooling_B1e5G.pdf) |
| [`decay_tau_m_316.pdf`](figures/decade_by_decade/decay_tau_m_316.pdf) |
| [`nue_bump.pdf`](figures/decade_by_decade/nue_bump.pdf) |
| [`pion_decay.pdf`](figures/decade_by_decade/pion_decay.pdf) |
| [`sequence_n_pi_mud_sharp.pdf`](figures/decade_by_decade/sequence_n_pi_mud_sharp.pdf) |

### `figures/telescope_sets/`

For every assumed flux: the precision of each set of telescopes per decade (`half_widths__*`, as Fig. G.1) and the flux of each flavor bin by bin for each set that was fitted (`flux_per_bin__*`).

| File |
|---|
| [`flux_per_bin__cooling_B1e3G.pdf`](figures/telescope_sets/flux_per_bin__cooling_B1e3G.pdf) |
| [`flux_per_bin__cooling_B1e4G.pdf`](figures/telescope_sets/flux_per_bin__cooling_B1e4G.pdf) |
| [`flux_per_bin__cooling_B1e5G.pdf`](figures/telescope_sets/flux_per_bin__cooling_B1e5G.pdf) |
| [`flux_per_bin__nue_bump.pdf`](figures/telescope_sets/flux_per_bin__nue_bump.pdf) |
| [`flux_per_bin__pion_decay.pdf`](figures/telescope_sets/flux_per_bin__pion_decay.pdf) |
| [`half_widths__cooling_B1e3G.pdf`](figures/telescope_sets/half_widths__cooling_B1e3G.pdf) |
| [`half_widths__cooling_B1e4G.pdf`](figures/telescope_sets/half_widths__cooling_B1e4G.pdf) |
| [`half_widths__cooling_B1e5G.pdf`](figures/telescope_sets/half_widths__cooling_B1e5G.pdf) |
| [`half_widths__decay_tau_m_1e3.pdf`](figures/telescope_sets/half_widths__decay_tau_m_1e3.pdf) |
| [`half_widths__decay_tau_m_316.pdf`](figures/telescope_sets/half_widths__decay_tau_m_316.pdf) |
| [`half_widths__lorentz_violation_d4.pdf`](figures/telescope_sets/half_widths__lorentz_violation_d4.pdf) |
| [`half_widths__lorentz_violation_d6.pdf`](figures/telescope_sets/half_widths__lorentz_violation_d6.pdf) |
| [`half_widths__neutron_decay_bump.pdf`](figures/telescope_sets/half_widths__neutron_decay_bump.pdf) |
| [`half_widths__nue_bump.pdf`](figures/telescope_sets/half_widths__nue_bump.pdf) |
| [`half_widths__pion_decay.pdf`](figures/telescope_sets/half_widths__pion_decay.pdf) |
| [`half_widths__pion_decay_plus_charm.pdf`](figures/telescope_sets/half_widths__pion_decay_plus_charm.pdf) |
| [`half_widths__sequence_n_pi_mud.pdf`](figures/telescope_sets/half_widths__sequence_n_pi_mud.pdf) |
| [`half_widths__sequence_n_pi_mud_sharp.pdf`](figures/telescope_sets/half_widths__sequence_n_pi_mud_sharp.pdf) |
| [`half_widths__sequence_pi_charm.pdf`](figures/telescope_sets/half_widths__sequence_pi_charm.pdf) |

### `figures/inputs/`

The assumed fluxes.

| File |
|---|
| [`assumed_fluxes.pdf`](figures/inputs/assumed_fluxes.pdf) |

## Notebooks (`notebooks/`)

| File | What it draws |
|---|---|
| [`1_decade_by_decade.ipynb`](notebooks/1_decade_by_decade.ipynb) | The flux of each flavor bin by bin and the flavor composition decade by decade: Figs. 1, 3, 5, 6, B.1 and E.1, and `figures/decade_by_decade/`. |
| [`2_flavor_at_the_sources.ipynb`](notebooks/2_flavor_at_the_sources.ipynb) | The fraction of electron neutrinos at the sources: Figs. 4 and E.2. |
| [`3_new_physics_limits.ipynb`](notebooks/3_new_physics_limits.ipynb) | Limits on neutrino decay and Lorentz violation: Figs. 7 and D.1, Tables D.1-D.3. |
| [`4_energy_dependence.ipynb`](notebooks/4_energy_dependence.ipynb) | Whether the change with energy is seen: Table B.1 and Fig. B.2. |
| [`5_telescopes_and_more.ipynb`](notebooks/5_telescopes_and_more.ipynb) | The precision of every set of telescopes, echoes and visible inelasticity, the Glashow resonance, TAMBO: Figs. 8 and G.1, and `figures/telescope_sets/`. |
| [`6_inputs.ipynb`](notebooks/6_inputs.ipynb) | The assumed fluxes, the source classes and the fit to IceCube's public data: Fig. 2, Table F.1, and `figures/inputs/`. |

## Plotting code (`plotting/`)

| File | Description |
|---|---|
| [`__init__.py`](plotting/__init__.py) | Loads the package: `from plotting import data, style, triangles, figures`. |
| [`data.py`](plotting/data.py) | Reading the JSON files in `data/`. |
| [`style.py`](plotting/style.py) | Type sized for print, colors, ticks, legends, saving. |
| [`triangles.py`](plotting/triangles.py) | Flavor triangles: the triangle, compositions on it, regions of Delta chi^2. |
| [`figures.py`](plotting/figures.py) | The paper's figures and the others, one function each. |
| [`matplotlibrc`](plotting/matplotlibrc) | The figures' matplotlib style (Palatino through LaTeX). |

## Data (`data/`)

Each file's description is its own `description`; its `notes` say how to read it.

| File | Description |
|---|---|
| [`energy_dependence.json`](data/energy_dependence.json) | How strongly an energy-independent composition is excluded (the paper's Table B.1 and Fig. B.2) |
| [`glashow_resonance.json`](data/glashow_resonance.json) | Glashow showers: their number, neutrinos against antineutrinos, and what they add to the flavor composition |
| [`icecube_combined_fit_2026.json`](data/icecube_combined_fit_2026.json) | IceCube's combined fit of the diffuse flux (2026), broken power law, 68% C.L. band, per flavor (all flavors / 3) |
| [`icecube_public_data_fit.json`](data/icecube_public_data_fit.json) | The flavor composition fitted to IceCube's public data, one composition for all energies (the paper's Table F.1) |
| [`limits/limits.json`](data/limits/limits.json) | The 95% C.L. limits on neutrino decay and Lorentz violation, and how strongly a neutron-decay bump is seen (the paper's Tables D.1, D.2 and D.3) |
| [`source_compositions.json`](data/source_compositions.json) | Flavor composition at the sources of each source class and at Earth after standard oscillations |
| [`source_nue_fraction.json`](data/source_nue_fraction.json) | The fraction of electron neutrinos at the sources, decade by decade, for sources that make no tau neutrinos |
| [`tambo.json`](data/tambo.json) | TAMBO: the tau neutrinos it would detect in 10 years, and what they add between 1 and 10 PeV (an estimate) |

### `data/assumed_fluxes/` (14 files)

The assumed fluxes: the flux of each flavor at Earth against energy, one file each.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`cooling_B1e3G.json`](data/assumed_fluxes/cooling_B1e3G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G |
| [`cooling_B1e4G.json`](data/assumed_fluxes/cooling_B1e4G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G |
| [`cooling_B1e5G.json`](data/assumed_fluxes/cooling_B1e5G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G |
| [`decay_tau_m_1e3.json`](data/assumed_fluxes/decay_tau_m_1e3.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV |
| [`decay_tau_m_316.json`](data/assumed_fluxes/decay_tau_m_316.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV |
| [`lorentz_violation_d4.json`](data/assumed_fluxes/lorentz_violation_d4.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV |
| [`lorentz_violation_d6.json`](data/assumed_fluxes/lorentz_violation_d6.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV |
| [`neutron_decay_bump.json`](data/assumed_fluxes/neutron_decay_bump.json) | Pion decay plus a bump from neutron decay at 1.4 PeV |
| [`nue_bump.json`](data/assumed_fluxes/nue_bump.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case) |
| [`pion_decay.json`](data/assumed_fluxes/pion_decay.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law |
| [`pion_decay_plus_charm.json`](data/assumed_fluxes/pion_decay_plus_charm.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV |
| [`sequence_n_pi_mud.json`](data/assumed_fluxes/sequence_n_pi_mud.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide) |
| [`sequence_n_pi_mud_sharp.json`](data/assumed_fluxes/sequence_n_pi_mud_sharp.json) | As sequence_n_pi_mud, with sharp steps |
| [`sequence_pi_charm.json`](data/assumed_fluxes/sequence_pi_charm.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide) |

</details>

### `data/flavor_triangles/` (145 files)

Delta chi^2 on a grid of flavor compositions at Earth, one file per assumed flux, set of telescopes and decade (the triangles of Figs. 1, 3, 5, 6, B.1 and E.1). Files: `<assumed flux>__<telescopes>__<decade>.json`; `index.json` lists them.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`cooling_B1e5G__all_eight__0.1-1PeV.json`](data/flavor_triangles/cooling_B1e5G__all_eight__0.1-1PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`cooling_B1e5G__all_eight__1-10PeV.json`](data/flavor_triangles/cooling_B1e5G__all_eight__1-10PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`cooling_B1e5G__all_eight__1-10TeV.json`](data/flavor_triangles/cooling_B1e5G__all_eight__1-10TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`cooling_B1e5G__all_eight__10-100TeV.json`](data/flavor_triangles/cooling_B1e5G__all_eight__10-100TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`cooling_B1e5G__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd__0.1-1PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`cooling_B1e5G__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd__1-10PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`cooling_B1e5G__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd__1-10TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`cooling_B1e5G__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd__10-100TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/cooling_B1e5G__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`decay_tau_m_1e3__all_eight__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_1e3__all_eight__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`decay_tau_m_1e3__all_eight__1-10PeV.json`](data/flavor_triangles/decay_tau_m_1e3__all_eight__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`decay_tau_m_1e3__all_eight__1-10TeV.json`](data/flavor_triangles/decay_tau_m_1e3__all_eight__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`decay_tau_m_1e3__all_eight__10-100TeV.json`](data/flavor_triangles/decay_tau_m_1e3__all_eight__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/decay_tau_m_1e3__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`decay_tau_m_316__all_eight__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_316__all_eight__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`decay_tau_m_316__all_eight__1-10PeV.json`](data/flavor_triangles/decay_tau_m_316__all_eight__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`decay_tau_m_316__all_eight__1-10TeV.json`](data/flavor_triangles/decay_tau_m_316__all_eight__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`decay_tau_m_316__all_eight__10-100TeV.json`](data/flavor_triangles/decay_tau_m_316__all_eight__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`decay_tau_m_316__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`decay_tau_m_316__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`decay_tau_m_316__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`decay_tau_m_316__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`decay_tau_m_316__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`decay_tau_m_316__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`decay_tau_m_316__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`decay_tau_m_316__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/decay_tau_m_316__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`index.json`](data/flavor_triangles/index.json) | One row per file in this folder: what it holds |
| [`lorentz_violation_d4__all_eight__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d4__all_eight__0.1-1PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`lorentz_violation_d4__all_eight__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d4__all_eight__1-10PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`lorentz_violation_d4__all_eight__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d4__all_eight__1-10TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`lorentz_violation_d4__all_eight__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d4__all_eight__10-100TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`lorentz_violation_d4__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd__0.1-1PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`lorentz_violation_d4__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd__1-10PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`lorentz_violation_d4__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd__1-10TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`lorentz_violation_d4__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd__10-100TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d4__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`lorentz_violation_d6__all_eight__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d6__all_eight__0.1-1PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`lorentz_violation_d6__all_eight__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d6__all_eight__1-10PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`lorentz_violation_d6__all_eight__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d6__all_eight__1-10TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`lorentz_violation_d6__all_eight__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d6__all_eight__10-100TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`lorentz_violation_d6__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd__0.1-1PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`lorentz_violation_d6__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd__1-10PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`lorentz_violation_d6__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd__1-10TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`lorentz_violation_d6__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd__10-100TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/lorentz_violation_d6__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`neutron_decay_bump__all_eight__0.1-1PeV.json`](data/flavor_triangles/neutron_decay_bump__all_eight__0.1-1PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`neutron_decay_bump__all_eight__1-10PeV.json`](data/flavor_triangles/neutron_decay_bump__all_eight__1-10PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`neutron_decay_bump__all_eight__1-10TeV.json`](data/flavor_triangles/neutron_decay_bump__all_eight__1-10TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`neutron_decay_bump__all_eight__10-100TeV.json`](data/flavor_triangles/neutron_decay_bump__all_eight__10-100TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`neutron_decay_bump__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd__0.1-1PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`neutron_decay_bump__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd__1-10PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`neutron_decay_bump__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd__1-10TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`neutron_decay_bump__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd__10-100TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`neutron_decay_bump__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`neutron_decay_bump__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`neutron_decay_bump__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`neutron_decay_bump__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/neutron_decay_bump__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`nue_bump__all_eight__0.1-1PeV.json`](data/flavor_triangles/nue_bump__all_eight__0.1-1PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`nue_bump__all_eight__1-10PeV.json`](data/flavor_triangles/nue_bump__all_eight__1-10PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`nue_bump__all_eight__1-10TeV.json`](data/flavor_triangles/nue_bump__all_eight__1-10TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`nue_bump__all_eight__10-100TeV.json`](data/flavor_triangles/nue_bump__all_eight__10-100TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`nue_bump__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd__0.1-1PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`nue_bump__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd__1-10PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`nue_bump__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd__1-10TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`nue_bump__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd__10-100TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`nue_bump__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`nue_bump__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`nue_bump__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`nue_bump__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/nue_bump__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`pion_decay__all_eight__0.1-1PeV.json`](data/flavor_triangles/pion_decay__all_eight__0.1-1PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`pion_decay__all_eight__1-10PeV.json`](data/flavor_triangles/pion_decay__all_eight__1-10PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`pion_decay__all_eight__1-10TeV.json`](data/flavor_triangles/pion_decay__all_eight__1-10TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`pion_decay__all_eight__10-100TeV.json`](data/flavor_triangles/pion_decay__all_eight__10-100TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`pion_decay__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd__0.1-1PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`pion_decay__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd__1-10PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`pion_decay__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd__1-10TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`pion_decay__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd__10-100TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`pion_decay__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`pion_decay__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`pion_decay__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`pion_decay__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/pion_decay__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`pion_decay_plus_charm__all_eight__0.1-1PeV.json`](data/flavor_triangles/pion_decay_plus_charm__all_eight__0.1-1PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`pion_decay_plus_charm__all_eight__1-10PeV.json`](data/flavor_triangles/pion_decay_plus_charm__all_eight__1-10PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`pion_decay_plus_charm__all_eight__1-10TeV.json`](data/flavor_triangles/pion_decay_plus_charm__all_eight__1-10TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`pion_decay_plus_charm__all_eight__10-100TeV.json`](data/flavor_triangles/pion_decay_plus_charm__all_eight__10-100TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd__0.1-1PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd__1-10PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd__1-10TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd__10-100TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/pion_decay_plus_charm__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`sequence_n_pi_mud__all_eight__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud__all_eight__0.1-1PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`sequence_n_pi_mud__all_eight__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud__all_eight__1-10PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`sequence_n_pi_mud__all_eight__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud__all_eight__1-10TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`sequence_n_pi_mud__all_eight__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud__all_eight__10-100TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd__0.1-1PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd__1-10PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd__1-10TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd__10-100TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`sequence_n_pi_mud_sharp__all_eight__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__all_eight__0.1-1PeV.json) | As sequence_n_pi_mud, with sharp steps; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`sequence_n_pi_mud_sharp__all_eight__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__all_eight__1-10PeV.json) | As sequence_n_pi_mud, with sharp steps; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`sequence_n_pi_mud_sharp__all_eight__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__all_eight__1-10TeV.json) | As sequence_n_pi_mud, with sharp steps; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`sequence_n_pi_mud_sharp__all_eight__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__all_eight__10-100TeV.json) | As sequence_n_pi_mud, with sharp steps; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd__0.1-1PeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd__1-10PeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd__1-10TeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd__10-100TeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/sequence_n_pi_mud_sharp__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | As sequence_n_pi_mud, with sharp steps; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |
| [`sequence_pi_charm__all_eight__0.1-1PeV.json`](data/flavor_triangles/sequence_pi_charm__all_eight__0.1-1PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV |
| [`sequence_pi_charm__all_eight__1-10PeV.json`](data/flavor_triangles/sequence_pi_charm__all_eight__1-10PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV |
| [`sequence_pi_charm__all_eight__1-10TeV.json`](data/flavor_triangles/sequence_pi_charm__all_eight__1-10TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV |
| [`sequence_pi_charm__all_eight__10-100TeV.json`](data/flavor_triangles/sequence_pi_charm__all_eight__10-100TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV |
| [`sequence_pi_charm__icecube_km3net_gvd__0.1-1PeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd__0.1-1PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV |
| [`sequence_pi_charm__icecube_km3net_gvd__1-10PeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd__1-10PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 1-10 PeV |
| [`sequence_pi_charm__icecube_km3net_gvd__1-10TeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd__1-10TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 1-10 TeV |
| [`sequence_pi_charm__icecube_km3net_gvd__10-100TeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd__10-100TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD; 10-100 TeV |
| [`sequence_pi_charm__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV |
| [`sequence_pi_charm__icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd_pone_gen2__1-10PeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV |
| [`sequence_pi_charm__icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd_pone_gen2__1-10TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV |
| [`sequence_pi_charm__icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/flavor_triangles/sequence_pi_charm__icecube_km3net_gvd_pone_gen2__10-100TeV.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV |

</details>

### `data/flux_per_bin/` (43 files)

The flux of each flavor fitted bin by bin, one file per assumed flux and set of telescopes. Files: `<assumed flux>__<telescopes>.json`.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`cooling_B1e3G__all_eight.json`](data/flux_per_bin/cooling_B1e3G__all_eight.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube.json`](data/flux_per_bin/cooling_B1e3G__icecube.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube_km3net_gvd.json`](data/flux_per_bin/cooling_B1e3G__icecube_km3net_gvd.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube + KM3NeT + Baikal-GVD; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube_km3net_gvd_pone_gen2.json`](data/flux_per_bin/cooling_B1e3G__icecube_km3net_gvd_pone_gen2.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube_km3net_gvd_pone_hunt.json`](data/flux_per_bin/cooling_B1e3G__icecube_km3net_gvd_pone_hunt.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube_km3net_gvd_pone_neon.json`](data/flux_per_bin/cooling_B1e3G__icecube_km3net_gvd_pone_neon.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + NEON; the flux of each flavor, bin by bin |
| [`cooling_B1e3G__icecube_km3net_gvd_pone_trident.json`](data/flux_per_bin/cooling_B1e3G__icecube_km3net_gvd_pone_trident.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + TRIDENT; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__all_eight.json`](data/flux_per_bin/cooling_B1e4G__all_eight.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube.json`](data/flux_per_bin/cooling_B1e4G__icecube.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube_km3net_gvd.json`](data/flux_per_bin/cooling_B1e4G__icecube_km3net_gvd.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube + KM3NeT + Baikal-GVD; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube_km3net_gvd_pone_gen2.json`](data/flux_per_bin/cooling_B1e4G__icecube_km3net_gvd_pone_gen2.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube_km3net_gvd_pone_hunt.json`](data/flux_per_bin/cooling_B1e4G__icecube_km3net_gvd_pone_hunt.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube_km3net_gvd_pone_neon.json`](data/flux_per_bin/cooling_B1e4G__icecube_km3net_gvd_pone_neon.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + NEON; the flux of each flavor, bin by bin |
| [`cooling_B1e4G__icecube_km3net_gvd_pone_trident.json`](data/flux_per_bin/cooling_B1e4G__icecube_km3net_gvd_pone_trident.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + TRIDENT; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__all_eight.json`](data/flux_per_bin/cooling_B1e5G__all_eight.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube.json`](data/flux_per_bin/cooling_B1e5G__icecube.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube_km3net_gvd.json`](data/flux_per_bin/cooling_B1e5G__icecube_km3net_gvd.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_gen2.json`](data/flux_per_bin/cooling_B1e5G__icecube_km3net_gvd_pone_gen2.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_hunt.json`](data/flux_per_bin/cooling_B1e5G__icecube_km3net_gvd_pone_hunt.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + HUNT; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_neon.json`](data/flux_per_bin/cooling_B1e5G__icecube_km3net_gvd_pone_neon.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + NEON; the flux of each flavor, bin by bin |
| [`cooling_B1e5G__icecube_km3net_gvd_pone_trident.json`](data/flux_per_bin/cooling_B1e5G__icecube_km3net_gvd_pone_trident.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + TRIDENT; the flux of each flavor, bin by bin |
| [`decay_tau_m_1e3__all_eight.json`](data/flux_per_bin/decay_tau_m_1e3__all_eight.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`decay_tau_m_316__all_eight.json`](data/flux_per_bin/decay_tau_m_316__all_eight.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`lorentz_violation_d4__all_eight.json`](data/flux_per_bin/lorentz_violation_d4__all_eight.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`lorentz_violation_d6__all_eight.json`](data/flux_per_bin/lorentz_violation_d6__all_eight.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`neutron_decay_bump__all_eight.json`](data/flux_per_bin/neutron_decay_bump__all_eight.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`nue_bump__all_eight.json`](data/flux_per_bin/nue_bump__all_eight.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`nue_bump__icecube.json`](data/flux_per_bin/nue_bump__icecube.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube; the flux of each flavor, bin by bin |
| [`nue_bump__icecube_km3net_gvd.json`](data/flux_per_bin/nue_bump__icecube_km3net_gvd.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD; the flux of each flavor, bin by bin |
| [`nue_bump__icecube_km3net_gvd_pone_gen2.json`](data/flux_per_bin/nue_bump__icecube_km3net_gvd_pone_gen2.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; the flux of each flavor, bin by bin |
| [`nue_bump__icecube_km3net_gvd_pone_hunt.json`](data/flux_per_bin/nue_bump__icecube_km3net_gvd_pone_hunt.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + HUNT; the flux of each flavor, bin by bin |
| [`nue_bump__icecube_km3net_gvd_pone_neon.json`](data/flux_per_bin/nue_bump__icecube_km3net_gvd_pone_neon.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + NEON; the flux of each flavor, bin by bin |
| [`nue_bump__icecube_km3net_gvd_pone_trident.json`](data/flux_per_bin/nue_bump__icecube_km3net_gvd_pone_trident.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); IceCube + KM3NeT + Baikal-GVD + P-ONE + TRIDENT; the flux of each flavor, bin by bin |
| [`pion_decay__all_eight.json`](data/flux_per_bin/pion_decay__all_eight.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`pion_decay__icecube.json`](data/flux_per_bin/pion_decay__icecube.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube; the flux of each flavor, bin by bin |
| [`pion_decay__icecube_km3net_gvd.json`](data/flux_per_bin/pion_decay__icecube_km3net_gvd.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD; the flux of each flavor, bin by bin |
| [`pion_decay__icecube_km3net_gvd_pone_gen2.json`](data/flux_per_bin/pion_decay__icecube_km3net_gvd_pone_gen2.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; the flux of each flavor, bin by bin |
| [`pion_decay__icecube_km3net_gvd_pone_hunt.json`](data/flux_per_bin/pion_decay__icecube_km3net_gvd_pone_hunt.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + HUNT; the flux of each flavor, bin by bin |
| [`pion_decay__icecube_km3net_gvd_pone_neon.json`](data/flux_per_bin/pion_decay__icecube_km3net_gvd_pone_neon.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + NEON; the flux of each flavor, bin by bin |
| [`pion_decay__icecube_km3net_gvd_pone_trident.json`](data/flux_per_bin/pion_decay__icecube_km3net_gvd_pone_trident.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; IceCube + KM3NeT + Baikal-GVD + P-ONE + TRIDENT; the flux of each flavor, bin by bin |
| [`sequence_n_pi_mud__all_eight.json`](data/flux_per_bin/sequence_n_pi_mud__all_eight.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`sequence_n_pi_mud_sharp__all_eight.json`](data/flux_per_bin/sequence_n_pi_mud_sharp__all_eight.json) | As sequence_n_pi_mud, with sharp steps; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |
| [`sequence_pi_charm__all_eight.json`](data/flux_per_bin/sequence_pi_charm__all_eight.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; the flux of each flavor, bin by bin |

</details>

### `data/composition_per_decade/` (14 files)

The flavor composition decade by decade, intervals for every set of telescopes, one file per assumed flux.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`cooling_B1e3G.json`](data/composition_per_decade/cooling_B1e3G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e3 G; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`cooling_B1e4G.json`](data/composition_per_decade/cooling_B1e4G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e4 G; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`cooling_B1e5G.json`](data/composition_per_decade/cooling_B1e5G.json) | Pions and muons cool by synchrotron losses in a magnetic field B = 1e5 G; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`decay_tau_m_1e3.json`](data/composition_per_decade/decay_tau_m_1e3.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 1e3 s/eV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`decay_tau_m_316.json`](data/composition_per_decade/decay_tau_m_316.json) | Invisible decay of nu_2 and nu_3, lifetime over mass tau/m = 316 s/eV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`lorentz_violation_d4.json`](data/composition_per_decade/lorentz_violation_d4.json) | Lorentz violation, dimension 4, flavor-diagonal, E_LIV = 200 TeV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`lorentz_violation_d6.json`](data/composition_per_decade/lorentz_violation_d6.json) | Lorentz violation, dimension 6, flavor-diagonal, E_LIV = 200 TeV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`neutron_decay_bump.json`](data/composition_per_decade/neutron_decay_bump.json) | Pion decay plus a bump from neutron decay at 1.4 PeV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`nue_bump.json`](data/composition_per_decade/nue_bump.json) | Pion decay plus a bump at 1.4 PeV made of electron neutrinos only at Earth (a test case); the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`pion_decay.json`](data/composition_per_decade/pion_decay.json) | Pion decay at the sources at all energies; IceCube's 2026 broken power law; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`pion_decay_plus_charm.json`](data/composition_per_decade/pion_decay_plus_charm.json) | Pion decay plus prompt emission from charm, half the flux at 1 PeV; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`sequence_n_pi_mud.json`](data/composition_per_decade/sequence_n_pi_mud.json) | Sources change with energy: neutron decay, then pion decay at 100 TeV, then muon-damped at 1 PeV (smooth steps, 0.6 decades wide); the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`sequence_n_pi_mud_sharp.json`](data/composition_per_decade/sequence_n_pi_mud_sharp.json) | As sequence_n_pi_mud, with sharp steps; the flavor composition at Earth, decade by decade, for every set of telescopes |
| [`sequence_pi_charm.json`](data/composition_per_decade/sequence_pi_charm.json) | Sources change with energy: pion decay, then charm at 100 TeV (smooth step, 0.6 decades wide); the flavor composition at Earth, decade by decade, for every set of telescopes |

</details>

### `data/limits/scans/` (27 files)

Delta chi^2 against each model's parameter and the sources' nu_e fraction, one file per model and set of telescopes. Files: `<model>__<telescopes>.json`.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`cooling__all_eight.json`](data/limits/scans/cooling__all_eight.json) | Synchrotron cooling of pions and muons; assumed B = 1e5 G; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`cooling__icecube_km3net_gvd.json`](data/limits/scans/cooling__icecube_km3net_gvd.json) | Synchrotron cooling of pions and muons; assumed B = 1e5 G; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`cooling__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/cooling__icecube_km3net_gvd_pone_gen2.json) | Synchrotron cooling of pions and muons; assumed B = 1e5 G; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`decay__all_eight.json`](data/limits/scans/decay__all_eight.json) | Invisible decay of nu_2 and nu_3; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`decay__icecube_km3net_gvd.json`](data/limits/scans/decay__icecube_km3net_gvd.json) | Invisible decay of nu_2 and nu_3; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`decay__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/decay__icecube_km3net_gvd_pone_gen2.json) | Invisible decay of nu_2 and nu_3; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4__all_eight.json`](data/limits/scans/lorentz_violation_d4__all_eight.json) | Lorentz violation, d = 4, flavor-diagonal; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d4__icecube_km3net_gvd.json) | Lorentz violation, d = 4, flavor-diagonal; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d4__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 4, flavor-diagonal; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_emu__all_eight.json`](data/limits/scans/lorentz_violation_d4_emu__all_eight.json) | Lorentz violation, d = 4, mixing nu_e with nu_mu; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_emu__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d4_emu__icecube_km3net_gvd.json) | Lorentz violation, d = 4, mixing nu_e with nu_mu; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_emu__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d4_emu__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 4, mixing nu_e with nu_mu; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_etau__all_eight.json`](data/limits/scans/lorentz_violation_d4_etau__all_eight.json) | Lorentz violation, d = 4, mixing nu_e with nu_tau; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_etau__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d4_etau__icecube_km3net_gvd.json) | Lorentz violation, d = 4, mixing nu_e with nu_tau; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d4_etau__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d4_etau__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 4, mixing nu_e with nu_tau; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6__all_eight.json`](data/limits/scans/lorentz_violation_d6__all_eight.json) | Lorentz violation, d = 6, flavor-diagonal; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d6__icecube_km3net_gvd.json) | Lorentz violation, d = 6, flavor-diagonal; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d6__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 6, flavor-diagonal; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_emu__all_eight.json`](data/limits/scans/lorentz_violation_d6_emu__all_eight.json) | Lorentz violation, d = 6, mixing nu_e with nu_mu; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_emu__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d6_emu__icecube_km3net_gvd.json) | Lorentz violation, d = 6, mixing nu_e with nu_mu; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_emu__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d6_emu__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 6, mixing nu_e with nu_mu; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_etau__all_eight.json`](data/limits/scans/lorentz_violation_d6_etau__all_eight.json) | Lorentz violation, d = 6, mixing nu_e with nu_tau; assumed: none; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_etau__icecube_km3net_gvd.json`](data/limits/scans/lorentz_violation_d6_etau__icecube_km3net_gvd.json) | Lorentz violation, d = 6, mixing nu_e with nu_tau; assumed: none; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`lorentz_violation_d6_etau__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/lorentz_violation_d6_etau__icecube_km3net_gvd_pone_gen2.json) | Lorentz violation, d = 6, mixing nu_e with nu_tau; assumed: none; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`neutron_decay_bump__all_eight.json`](data/limits/scans/neutron_decay_bump__all_eight.json) | Bump from neutron decay; assumed strength 1; All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`neutron_decay_bump__icecube_km3net_gvd.json`](data/limits/scans/neutron_decay_bump__icecube_km3net_gvd.json) | Bump from neutron decay; assumed strength 1; IceCube + KM3NeT + Baikal-GVD; Delta chi^2 against the parameter and the sources' nu_e fraction |
| [`neutron_decay_bump__icecube_km3net_gvd_pone_gen2.json`](data/limits/scans/neutron_decay_bump__icecube_km3net_gvd_pone_gen2.json) | Bump from neutron decay; assumed strength 1; IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; Delta chi^2 against the parameter and the sources' nu_e fraction |

</details>

### `data/echoes_and_inelasticity/` (12 files)

The flavor composition with echoes and visible inelasticity added, one file per set of telescopes and decade.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`all_eight__0.1-1PeV.json`](data/echoes_and_inelasticity/all_eight__0.1-1PeV.json) | All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 0.1-1 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`all_eight__1-10PeV.json`](data/echoes_and_inelasticity/all_eight__1-10PeV.json) | All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`all_eight__1-10TeV.json`](data/echoes_and_inelasticity/all_eight__1-10TeV.json) | All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 1-10 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`all_eight__10-100TeV.json`](data/echoes_and_inelasticity/all_eight__10-100TeV.json) | All eight: IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2 + TRIDENT + NEON + HUNT; 10-100 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd__0.1-1PeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd__0.1-1PeV.json) | IceCube + KM3NeT + Baikal-GVD; 0.1-1 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd__1-10PeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd__1-10PeV.json) | IceCube + KM3NeT + Baikal-GVD; 1-10 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd__1-10TeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd__1-10TeV.json) | IceCube + KM3NeT + Baikal-GVD; 1-10 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd__10-100TeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd__10-100TeV.json) | IceCube + KM3NeT + Baikal-GVD; 10-100 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd_pone_gen2__0.1-1PeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd_pone_gen2__0.1-1PeV.json) | IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 0.1-1 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd_pone_gen2__1-10PeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd_pone_gen2__1-10PeV.json) | IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 PeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd_pone_gen2__1-10TeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd_pone_gen2__1-10TeV.json) | IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 1-10 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |
| [`icecube_km3net_gvd_pone_gen2__10-100TeV.json`](data/echoes_and_inelasticity/icecube_km3net_gvd_pone_gen2__10-100TeV.json) | IceCube + KM3NeT + Baikal-GVD + P-ONE + IceCube-Gen2; 10-100 TeV; the flavor composition with echoes and visible inelasticity added (an estimate) |

</details>

## Citing

If you use these results, please cite the paper (reference to come).

## License

GNU General Public License v3; see `LICENSE`.
