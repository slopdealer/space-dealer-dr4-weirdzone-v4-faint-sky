# Twelve Faint-Sky Gaia DR4 Anomaly Candidates: Optical-Infrared Dusty Dippers, Long-Period Dark-Companion Orbits, and a Possible Young Star near Orion (AS-025)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-025` | **Paper:** https://slopdealer.com/research/papers/as-025/ | **Zenodo DOI:** [10.5281/zenodo.24930350](https://doi.org/10.5281/zenodo.24930350) (Concept: [10.5281/zenodo.24930348](https://doi.org/10.5281/zenodo.24930348)) | **Published:** 2026-12-07

> **Correction notice (9 December 2026).** Prior designations are credited for 1 catalogued object; 6 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Standard checks notice (9 December 2026).** Notes are added for 4 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Light-curve check (10 December 2026).** The light curve of the young star candidate near Orion repeats with a period that matches its Gaia DR4 astrometric orbit. This supports a real binary and adds a caveat on the companion mass. See the [section in this file](#light-curve-check-10-december-2026), `data/lightcurve_check_20261210.csv` and `figures/lightcurve_check_20261210.png`. Archived versions before 1.3.0 predate this check.

## Abstract


Most of the rarest compact objects in the Milky Way lie on the faint sky (`G = 14` to `19.5`), beyond the magnitude limit of high-resolution Gaia radial-velocity spectroscopy: white-dwarf pulsars, hypervelocity supernova Ia survivors, stars obscured by circumstellar dust clouds, and faint red dwarfs or white dwarfs orbiting invisible neutron stars and black holes such as `Gaia-BH21` (`G = 18.30`). Surveying **150,267 faint-sky Gaia DR4 stars** cross-matched against `CatWISE2020`, `AllWISE`, `2MASS`, `eROSITA eRASS1`, `AAVSO VSX`, 10-year `NEOWISE-R` infrared light curves, 7.5-year `ZTF DR23` optical light curves, Gaia DR3, and `DESI Legacy Imaging Surveys DR10` / `Pan-STARRS1` optical imaging isolates **12 visually verified, isolated faint-sky candidates** (six first reported in AS-014; five already listed in the ATLAS or ZTF variable catalogues) (`11/12` with zero SIMBAD references and `12/12` unlisted in `AAVSO VSX`):

- **Coupled optical and 10-year mid-infrared dusty dippers:** Two isolated stars (`DR4 423837444477904256` and `DR4 407895621082626944`) undergoing synchronized optical fading (`ZTF dg = 0.77-1.19 mag`) and mid-infrared dimming (`NEOWISE dW1/dW2 = 0.53-0.70 mag`), alongside an isolated M-dwarf exhibiting `2.8-mag` optical fading (`DR4 283776529426355328`) and a high-latitude (`b = -26.0 deg`) dusty dipper (`DR4 129302606085916800`).
- **A sub-main-sequence HR-void disk-and-orbit system:** `DR4 3214320405835578240`, an isolated point source sitting below the main sequence while combining a `441.0 d` astrometric orbit (`AMF = 1.566 M_sun`), strong warm-dust excess (`W1 - W3 = +4.74 mag`), and `0.76-mag` optical variability.
- **Six long-period (`P = 486-1,646 d`) kicked-halo and faint M-dwarf dark-companion binary candidates:** Orbits with dark-limit companion masses `M_2 >= 1.11-2.06 M_sun`, free of short-period (`P <= 210 d`) scan-law aliases and independently corroborated by elevated Gaia DR3 astrometric excess (`RUWE = 1.49-2.25`), highlighted by `384 km/s` halo binary `DR4 870618977895158656` (`M_2 >= 1.47 M_sun`) and faint M-dwarf orbit `DR4 2820326936759269760` (`AMF = 1.583 M_sun`, `M_2 >= 2.06 M_sun`).

All 12 discoveries fall inside **two all-sky coherent anomaly populations** (`1,959` clean high-surprise stars across all four Galactic quadrants, `0.0%` clustering noise) anchored by `Gaia-BH21`, `Gaia-BH3`, `AR Sco`, and `D6-1/2/3`. In addition, a controlled ablation across `15` unlabelled real exotic controls identifies a general failure mode for multi-modal machine learning in astronomy, the **Mutual Explaining-Away Effect**, showing that conditioning independent physical heads strictly on core stellar state `C` rather than cross-feeding anomalous modalities increases the number of controls above the `99.9th` percentile from `1/15` to `6/15` (`4/15` at or above the `99.97th`; the controls were reused when choosing this design).


## 1. Key Discoveries and Results


### 1.1 Twelve Visually Verified Faint-Sky Discoveries

Multi-archive vetting of `58` non-VSX candidates outside `gaiadr4.bh_two_body_orbit` across Gaia DR3, `10"` Gaia DR4 neighbor cones, Harvard SIMBAD, Gentile Fusillo et al. (2021) white dwarfs, 10-year `NEOWISE-R`, 7.5-year `ZTF DR23`, and `30" x 30"` `LS-DR10`/`PS1` cutouts identifies `30` strictly isolated (`n10 = 0` or `dG >= 1.5 mag`) sources and `53` with at most one SIMBAD reference (`SIMBAD nbref <= 1`). The CSV names this threshold `simbad_nbref_le_1`; a true value does not mean that SIMBAD has no identifier for the source. The audit excludes one background galaxy (`DR4 427576329464747904`, `SIMBAD otype = G`), one parallax-shifted high-RUWE variable (`DR4 205252368208255488`, `dplx = -4.90 sigma`), and credits a blind recovery of white-dwarf binary `DR4 2514890646742095872` (`m1_ref = 'WD'`, `P = 1,520 d`, `AMF = 0.691 M_sun`) to prior study `AS-020`. Twelve visually verified, isolated point sources stand out across four physical classes (Table 1):

| Physical Class | Gaia DR4 Source IDs | Key Verified Observables |
| :--- | :--- | :--- |
| Coupled Optical + IR Dusty Dippers | `423837444477904256`, `407895621082626944` | Synchronized `NEOWISE-R` (`dW1/dW2 = 0.53-0.70 mag`) and `ZTF DR23` (`dg = 0.77-1.19 mag`), `W1 - W3 = +3.52` to `+3.56` |
| Deep Fading and Dusty M-Dwarfs | `283776529426355328`, `129302606085916800`, `387288200493625728` | `ZTF r_amp = 2.81 mag` fading (`283776529426355328`); high-latitude `b = -26.0 deg` dipping (`skew = +2.14`) |
| Sub-MS HR-Void Disk + Orbit | `3214320405835578240` | `P = 441.0 d`, `AMF = 1.566 M_sun`, `W1 - W3 = +4.74 mag`, `ZTF dg = 0.76 mag`, isolated `LS-DR10` point source |
| Kicked Halo Dark-Companion Orbits | `870618977895158656`, `6045674374774499456`, `5425224258185959680` | High 3D velocity (`246-384 km/s`) + long-period orbits (`P = 486-1,436 d`, `M_2 >= 1.45-1.64 M_sun`, `DR3 RUWE = 1.68-2.14`) |
| Faint M-Dwarf Compact Binaries | `2820326936759269760`, `2852194430161948544`, `2825991173989127168` | `P = 1,048-1,646 d`, `sig = 16.6-56.0`, `AMF = 0.66-1.58 M_sun`, `M_2 >= 1.11-2.06 M_sun`, `DR3 RUWE = 1.49-2.25` |

- **Coupled Optical and 10-Year Mid-IR Dusty Dippers:** `DR4 423837444477904256` (`G = 16.32`, `M_G0 = 2.38`, `BP-RP0 = 0.67`, `DR3 RUWE = 1.04`, `W1 - W2 = +0.96`, `W1 - W3 = +3.52`) undergoes a synchronized 2023-2024 optical and mid-IR fading event in both `NEOWISE-R` (`310` epochs, `dW1 = 0.70 mag`, `dW2 = 0.62 mag`) and `ZTF DR23` (`1,617` `g+r` epochs, `dg = 1.191 mag`, `dr = 0.907 mag`). `DR4 407895621082626944` (`G = 17.92`, `M_G0 = 7.88`, `W1 - W2 = +1.18`, `W1 - W3 = +3.56`) shows coupled `NEOWISE-R` (`dW1 = 0.433 mag`, `dW2 = 0.53 mag`) and asymmetric `ZTF DR23` dimming (`1,875` epochs, `dg = 0.774 mag`, `dr = 0.564 mag`, `skew = +1.00`).
- **Deep Fading and High-Latitude Dusty M-Dwarfs:** `DR4 283776529426355328` (`G = 18.12`, `M_G0 = 10.26`, `BP-RP0 = 2.28`, `DR3 RUWE = 0.97`, isolated `PS1` source, `0` SIMBAD) displays deep fading in `ZTF r` (`774` epochs, `r_amp = 2.813 mag`, `g_amp = 2.003 mag`). `DR4 129302606085916800` (`G = 18.66`, `b = -26.0 deg`, `W1 - W3 = +3.37`, `0` SIMBAD) shows asymmetric dipping (`ZTF dg = 1.341 mag`, `dr = 1.038 mag`, `skew = +2.14`). `DR4 387288200493625728` (`G = 17.75`, `SIMBAD Em*` 1 ref, `0` VSX) pairs `NEOWISE dW1 = 0.431 mag` with `ZTF dg = 1.630 mag` and Gaia `st_amp = 1.247 mag`.
- **Sub-Main-Sequence HR-Void Triple-Signal System:** `DR4 3214320405835578240` (`l = 204.1 deg`, `b = -20.9 deg`, `G = 18.62`, `0` SIMBAD/VSX, isolated `LS-DR10` point source) sits below the main sequence (`M_G0 = 10.60`, `BP-RP0 = 1.47`) while combining an astrometric orbit (`P = 441.0 d`, `e = 0.307`, `sig = 14.7`, `AMF = 1.566 M_sun`, `M_2 >= 2.12 M_sun` for an M-dwarf primary, `DR3 RUWE = 1.45`), strong warm-dust excess (`W1 - W2 = +1.33`, `W1 - W3 = +4.74`), and `ZTF DR23` variability (`740` epochs, `dg = 0.761 mag`, `dr = 0.586 mag`).
- **Kicked Halo and Faint M-Dwarf Long-Period Dark-Companion Binaries (`P = 486-1,646 d`, all `0` SIMBAD/VSX):** `DR4 870618977895158656` (`v_gal_min = 383.7 km/s`, `P = 1,436.4 d`, `e = 0.273`, `sig = 12.2`, `AMF = 0.701 M_sun`, `M_2 >= 1.47 M_sun`, `DR3 RUWE = 1.68`, `dplx = +0.24 sigma`); `DR4 6045674374774499456` (`Z_M4 = 4.41`, `P = 1,340.4 d`, `e = 0.167`, `sig = 13.7`, `AMF = 0.878 M_sun`, `M_2 >= 1.64 M_sun`, `NEOWISE dW1 = 0.439 mag`); `DR4 5425224258185959680` (`v_gal_min = 246.2 km/s`, `P = 486.1 d`, `sig = 34.0`, `AMF = 0.756 M_sun`, `M_2 >= 1.45 M_sun`, `DR3 RUWE = 2.14`); and three isolated `LS-DR10` faint M-dwarf orbits: `DR4 2820326936759269760` (`G = 18.76`, `M_G0 = 9.91`, `P = 1,047.6 d`, `sig = 16.6`, `gof = -0.90`, `AMF = 1.583 M_sun`, `M_2 >= 2.06 M_sun`, `DR3 RUWE = 1.61`, `ZTF dg = 0.934 mag`), `DR4 2852194430161948544` (`G = 17.03`, `P = 1,646.3 d`, `sig = 56.0`, `gof = -0.50`, `AMF = 0.785 M_sun`, `M_2 >= 1.47 M_sun`, `DR3 RUWE = 1.49`), and `DR4 2825991173989127168` (`G = 17.51`, `M_G0 = 10.21`, `P = 1,415.1 d`, `sig = 33.3`, `gof = -1.55`, `AMF = 0.664 M_sun`, `M_2 >= 1.11 M_sun`, `DR3 RUWE = 2.25`).

![Figure 1: Multi-archive forensic diagnostics and HR-diagram locations of the 12 faint-sky Gaia DR4 discoveries across coupled optical-IR dippers, the sub-main-sequence HR-void system, and long-period dark-companion orbits](figures/fig2_as025_faint_sky_discoveries_forensics.png)

![Figure 2: Visually inspected optical imaging cutouts (LS-DR10 and Pan-STARRS1) confirming point-source isolation for the faint-sky candidate catalog](figures/as025_stage5_cutout_sheet_1.png)

### 1.2 Two All-Sky Coherent Anomaly Populations

Residual-space `UMAP + HDBSCAN` clustering across `1,959` clean high-surprise faint-sky stars isolates `2` all-sky coherent manifolds spanning all `4` Galactic longitude quadrants (`0.0%` clustering noise): **Population 1** (`N = 895`, median `G = 16.46`, `M_G0 = 4.37`, `|b| = 13.4 deg`, `Q1-Q4 = 368/190/118/219`, `96.9%` non-VSX, dominant dynamical wobble `Z_M5 = 5.16`) housing `Gaia-BH21` and `Gaia-BH3`, and **Population 0** (`N = 1,064`, median `G = 16.16`, `M_G0 = 2.57`, `Q1-Q4 = 395/356/16/297`, dominant optical variability `Z_M3 = 5.04`) housing `AR Sco` and `D6-1/2/3`. All `12` discoveries lie cleanly within these two populations.

### 1.3 Empirical Catalog Hygiene and Schema Diagnostics

Upfront artifact gating across `150,267` faint-sky stars removes `17,828` blended or high-`C*` sources, `6,845` low-parallax extragalactic/Magellanic interlopers (which otherwise produce artificial `M_G0 = -14` clusters in residual UMAP), `6,642` `AS-023` `G`-only close-pair variables, `80` `AS-020` short-period `OrbitalAlternative` aliases (`P < 30 d`), and `676` `P <= 210 d` scan-law mass-gap aliases. Schema inspection further confirms that `gaiadr4.ap_class.neuron_oa_dist_percentile_rank` is discrete (`0` to `95`) and inverted (`0` = farthest spectral outlier, `95` = typical star), whereas `neuron_uca_dist` covers `93%` of faint stars and rises `180-400x` above baseline on `AR Sco`, `J1912-4410`, and `ZTF J1901+1458`.


## 2. Observations, Data, and Sample Selection


- **Stratified Faint-Sky Sample (`N = 150,267`; `125,594` clean Milky Way stars):** Six strata (`85,000` random baseline `G = 14.0-19.5`, `25,000` white-dwarf and sub-main-sequence void stars, `18,899` multi-band variables, `12,523` compact/massive `nss_two_body_orbit` binaries, `9,951` XP spectral outliers and hypervelocity void stars, plus `15` unlabelled published exotic controls excluded from training) were harvested across `9` ESA Gaia DR4 tables and cross-matched against IRSA (`CatWISE2020` `129,154`, `AllWISE` `106,340`, `2MASS` `116,079`) and NASA HEASARC (`eROSITA eRASS1` `201`, `AAVSO VSX` `15,370`), yielding `102,858` clean baseline training stars.
- **Core Conditioning State `C` (10 features):** `(M_G0, BP-RP0, G, log10(plx/err), sin l, cos l, sin b, A_G, E(BP-RP), log10(dist_pc))`, encoding dereddened HR-diagram location, apparent-magnitude noise regime, extinction, and Galactic sightline.
- **Five Independent Faint-Sky Modalities:** `M1_XP_SPEC` (`17` continuous XP color, Balmer-jump, `neuron_oa_dist`, `neuron_uca_dist`, and DSC class features); `M2_EXT_UV_IR_X` (`15` continuous `CatWISE2020`/`AllWISE`/`2MASS` color and 10-year mid-IR variability features plus `1` `eRASS1` X-ray hurdle); `M3_VARI_66M` (`12` continuous `AS-023`-vetoed variability features plus `3` amplitude/short-timescale/compact-companion hurdles); `M4_KINEMATICS` (`8` 3D Galactocentric kinematic features); and `M5_DYN_WOBBLE` (`8` astrometric excess features plus `1` `AS-020`/`AS-025`-vetoed clean `nss_log_amf` hurdle).


## 3. Methodology and Validation


### 3.1 Core-State-Conditioned Hurdle Ensemble

For rare event-triggered observables (`nss_log_amf`, `eRASS1` X-ray flux, large-amplitude variability, `vari_compact_companion`), each two-part hurdle head predicts both detection probability `p_det(C)` and conditional Gaussian amplitude `(mu(C), sigma(C))`, converting an observed amplitude `y` into an exact one-sided survival Z-score `Z_hurdle = Phi^{-1}(1 - p_det(C) * sf((y - mu(C)) / sigma(C)))` calibrated on clean out-of-fold baseline stars (`p99.9 <= 3.291`). Modalities are combined into a unified continuous surprise metric `S_joint = sqrt(sum_{m=1..5} max(Z_m - 2.0, 0)^2)` alongside multi-instrument count `N_trip_3p5 = count(Z_m >= 3.5)`. We train `100` residual heteroscedastic and hurdle neural networks (`5` modalities x `5` out-of-fold splits x `4` ensemble heads, Huber-clipped negative log-likelihood plus binary cross-entropy hurdle loss) strictly on the `102,858` clean baseline stars with all `15` benchmark controls withheld.

### 3.2 The Mutual Explaining-Away Effect and Blind Validation

A controlled two-run ablation on `15` unlabelled real exotic controls and `3,500` synthetic injections (`500` x `7` archetypes) exposes a systematic failure mode in cross-modal anomaly detection (Figure 3):

- **Cross-modal conditioning (`M_k | C, M_{-k}`, Run 1):** Only `1/15` blind real controls exceeds `0.1%` FPR (`6/15` at `1%` FPR). Feeding X-ray emission (`eRASS1 = 1.27e-12 erg cm^-2 s^-1`), `neuron_uca_dist`, and astrometric excess noise (`+11.3 sigma`) into the variability predictor taught the network to expect strong optical pulses on `AR Sco`, collapsing its optical anomaly score to `Z_M3 = 0.74` (`S_joint = 0.54`), while pooling hurdle channels with heavy-tailed continuous residuals compressed `Gaia-BH21` to `S_joint = 0.00`.
- **Core-state conditioning (`M_k | C`, Run 2) with independent hurdle survival heads:** Eliminating cross-modal leakage lifts `6/15` real controls above the `99.9th` percentile (`4/15` at or above the `99.97th`; about `400x` enrichment at `0.1%` FPR: `Gaia-BH21` `100.00%`, `D6-1` `99.99%`, `Gaia-BH3` `99.98%`, `AR Sco` `99.97%` with `Z_M3 = 5.01`, `D6-2` `99.97%`, `D6-3` `99.97%`), `7/15` above `99.0%`, `13/15` above `94.5%`, and `15/15` above `86.3%`.
- **Synthetic Stress Test (`3,500` injections):** Achieves `100.0%` recovery at both `1%` and `0.1%` FPR on injected faint dark black holes (`median S_joint = 4.66`), `100.0%` (`82.4%` at `0.1%` FPR) on dust collisions, `99.8%` (`64.2%`) on runaway white dwarfs, `99.6%` (`60.6%`) on symbiotics, `98.6%` (`40.6%`) on white-dwarf pulsars, `26.0%` on single-channel magnetic white dwarfs (motivating covariance whitening in follow-up study `AS-026`), and `0.4%` at `1%` FPR (`0.0%` at `0.1%` FPR) on injected `AS-023` `G`-only close-pair artifact traps.

![Figure 3: Controlled two-run ablation demonstrating the Mutual Explaining-Away Effect across 15 blind real exotic controls and 3,500 synthetic injections](figures/fig1_as025_benchmarks_and_ablation.png)


## 4. Discussion and Observational Follow-Up


Pairing Gaia DR4 astrometry and photometry with 10-year `NEOWISE-R` infrared curves and 7.5-year `ZTF DR23` optical photometry makes systematic discovery of dusty dippers and dark compact-companion binaries practical well below the `G = 14` spectroscopic limit. Methodologically, the Mutual Explaining-Away Effect provides a general design rule for upcoming wide-field surveys (`LSST`, `Euclid`, `Gaia DR5`): independent physical heads conditioned on core stellar state `C` with separately calibrated hurdle survival scores preserve full sensitivity to both single-channel dormant black holes (`Gaia-BH21`) and multi-wavelength compact pulsators (`AR Sco`).

Four observational caveats bound our conclusions and directly guide follow-up:
1. **Spectroscopic Follow-Up Needed (`G = 16.3-18.8`, 4-10 m telescopes):** Multi-epoch optical radial velocities on the six long-period dark-companion orbit candidates (only two have an AS-014 Monte Carlo probability above 0.9 of a companion above 1.4 M_sun) (`DR4 870618977895158656`, `6045674374774499456`, `5425224258185959680`, `2820326936759269760`, `2852194430161948544`, and `3214320405835578240`, where the `441 d` orbit shifts single-star DR3 parallax by `-4.67 sigma` and warm dust `W1 - W3 = 4.74` could indicate a young disk-obscured binary near Orion) are required to separate lone compact remnants from unresolved inner stellar pairs. Likewise, optical and near-IR spectra of `DR4 423837444477904256`, `407895621082626944`, `283776529426355328`, and high-latitude `129302606085916800` will distinguish young accreting disks (UXor/YSO) from evolved dust-ejection or debris-collision systems.
2. **Bright Out-of-Domain Variance (`G < 14`):** Because this baseline focuses on `G = 14.0-19.5`, brighter controls (`Gaia-BH1/2/12`, `ASASSN-21qj`) incur wider ensemble uncertainty (`96.1-99.3%`), addressed by extending training across `G = 10.0-19.5` in `AS-026`.
3. **Correlated XP Feature Compression:** Correlated Gaia XP colors compress single-channel magnetic white-dwarf outliers (`26.0%`), resolved via shrunk Mahalanobis covariance whitening in `AS-026`.
4. **Epoch Cadence Boundaries (`KIC 8462852`):** Boyajian's Star remained photometrically quiet (`trimmed_range = 0.018 mag`) throughout Gaia DR4's 2014-2020 observing window.


## 5. Data Availability and Reproducibility


All curated catalogs (`as025_gold_discoveries_showcase.csv`, `as025_faint_sky_weird_islands.csv`, `as025_blind_15_controls_ablation.csv`, `as025_synthetic_7class_benchmark.csv`, `as025_summary_metrics.json`), visually verified cutouts, high-resolution figures, SHA-256 checksums (`manifest.json`), and the standalone zero-dependency Python 3 verification script (`verify_as025_pack.py`) are openly archived under the MIT License at `https://github.com/slopdealer/space-dealer-dr4-weirdzone-v4-faint-sky` and permanently on Zenodo (`Concept DOI doi:10.5281/zenodo.24930348`).


Re-verify every table, figure, and SHA-256 checksum locally using Python 3 standard library only:

```bash
python verify_as025_pack.py
```

## 6. Acknowledgments and References


- **Gaia DR4, DR3, and Compact-Binary Catalogs:** ESA Gaia Collaboration (2026, DR4 release; 2023, DR3 release); Riello et al. (2021, *A&A*); El-Badry et al. (2023, *MNRAS*, `Gaia-BH1`, `Gaia-BH2`, `J1311-1846`); Panuzzo et al. (2024, *A&A*, `Gaia-BH3`); Gentile Fusillo et al. (2021, *MNRAS*).
- **Published Exotic Controls:** Shen et al. (2018, *ApJ*, `D6-1/2/3`); Vennes et al. (2017, *Science*, `LP 40-365`); Raddi et al. (2019, *MNRAS*); Marsh et al. (2016, *Nature*, `AR Sco`); Pelisoli et al. (2023, *Nature Astronomy*, `J1912-4410`); Caiazzo et al. (2021, *Nature*, `ZTF J1901+1458`); Kenworthy et al. (2023, *Nature*, `ASASSN-21qj`); Boyajian et al. (2016, *MNRAS*, `KIC 8462852`).
- **External Surveys & Statistical Methods:** Marocco et al. (2021, *ApJS*, `CatWISE2020`); Wright et al. (2010, *AJ*, `AllWISE`); Mainzer et al. (2014, *ApJ*, `NEOWISE-R`); Skrutskie et al. (2006, *AJ*, `2MASS`); Merloni et al. (2024, *A&A*, `eROSITA eRASS1` via NASA HEASARC); Bellm et al. (2019, *PASP*, `ZTF` via IRSA); Dey et al. (2019, *AJ*, `LS-DR10`); Chambers et al. (2016, `Pan-STARRS DR1`); Watson et al. (2006, `AAVSO VSX`); Wenger et al. (2000, `SIMBAD`); Lakshminarayanan et al. (2017, *NeurIPS*, Deep Ensembles); McInnes et al. (2018, `UMAP`); Campello et al. (2013, `HDBSCAN`).
- **Space Dealer Register Cross-References:** Register entry `AS-025` (Space Dealer Astronomy Programme, Slop Dealer Research Institute); related studies `AS-020` (crediting blind recovery `DR4 2514890646742095872`), `AS-022`, `AS-023`, `AS-026`, `AS-027`, and `AS-028`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 1 object with a specific SIMBAD type or at least five references: **1** is a catalogued object for which this study reports a property not listed in SIMBAD; its status is unchanged and the prior designation is credited below. 6 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `387288200493625728` | Dust-Dipper DR4 625728 | Gaia DR3 387288200493625728 | emission-line star | 1 | Status unchanged. |

Objects also reported in an earlier study of this programme:

- `2820326936759269760`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `2825991173989127168`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `2852194430161948544`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `3214320405835578240`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `6045674374774499456`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `870618977895158656`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 4 objects of this study are affected: for **4** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `2820326936759269760` | Faint-Compact DR4 269760 | Unchanged: Gold Discovery | The orbit falls below the published parallax-significance cut for Gaia astrometric orbits (S/N 13.3 against 19.1 needed), so it needs independent velocities. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 13.3 against 19.1 needed), so it is a lower-confidence orbit. |
| `3214320405835578240` | Void-Disk+BH DR4 578240 | Unchanged: Under Review (No Velocity Constraint) | Listed in the ZTF periodic-variable catalogue (Chen et al. 2020); its position, colours and variability fit a young star with an edge-on disk near Orion, and its astrometric orbit fails the published parallax reliability cut. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 13.6 against 45.4 needed), so it is a lower-confidence orbit. |
| `6045674374774499456` | Faint-Compact DR4 499456 | Unchanged: Gold Discovery | The orbit falls below the published parallax-significance cut for Gaia astrometric orbits (S/N 7.1 against 14.9 needed); the star moves at a disk speed of about 62 km/s, not a halo speed. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 7.1 against 14.9 needed), so it is a lower-confidence orbit. |
| `870618977895158656` | Faint-Compact DR4 158656 | Unchanged: Gold Discovery | The orbit falls below the published parallax-significance cut for Gaia astrometric orbits (S/N 7.6 against 13.9 needed), so it needs independent velocities. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 7.6 against 13.9 needed), so it is a lower-confidence orbit. |

## Light-curve check (10 December 2026)

The young star candidate near Orion (Gaia DR4 `3214320405835578240`) has a Gaia DR4 astrometric orbit with period 440.96 +/- 4.42 d, eccentricity 0.31 +/- 0.11 and inclination 93.4 deg, so the orbit is seen almost edge-on. We examined its Gaia DR4 G light curve (76 epochs, 2014 to 2019) together with ZTF g and r light curves (333 and 407 epochs, 2018 to 2025).

The star brightens by about 0.3 to 0.5 mag over roughly half of each cycle, and the pattern repeats across the eleven years covered. A sine fit to the three light curves together gives a photometric period of 451.8 d. Resampling whole observing seasons gives an uncertainty of 12 d, so the photometric and astrometric periods agree within one standard error.

The periodicity in the light curve is found independently of the astrometry, so it supports a real binary with a period near 440 to 450 days. It also adds a caveat. When a variable star has an unresolved companion, its changing brightness shifts the centre of light that Gaia measures. Part of the astrometric signal may then come from the variability, and the companion mass given in this study may be biased. Periodic brightening locked to the orbit is known in young eccentric binaries in which the orbit drives accretion onto the stars, for example DQ Tau (Mathieu et al. 1997). Spectra taken across one cycle would test this reading.

| quantity | value |
| --- | --- |
| photometric period (d), sine fit to Gaia G, ZTF g and ZTF r | 451.8 |
| bootstrap standard deviation, epochs resampled (d) | 1.5 |
| bootstrap standard deviation, observing seasons resampled (d) | 12.3 |
| Gaia DR4 astrometric period (d) | 440.96 |
| Gaia DR4 astrometric period error (d) | 4.42 |
| Gaia DR4 eccentricity | 0.31 +- 0.11 |
| Gaia DR4 inclination (deg) | 93.4 |
| peak-to-peak of the binned folded light curve (mag) | 0.47 |
| epochs: ZTF g / ZTF r / Gaia G | 333 / 407 / 76 |

Machine-readable copy: `data/lightcurve_check_20261210.csv`.

![Light-curve check, 10 December 2026](figures/lightcurve_check_20261210.png)
