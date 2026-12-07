# AS-025: WeirdZone v4: Breaking the Bright-Star Wall in Gaia DR4

**Author:** Sean Russell, Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia  
**Paper:** https://slopdealer.com/research/papers/as-025/

## Overview
This open-data reproducibility bundle accompanies **AS-025 (WeirdZone v4)**, a 100-model GPU heteroscedastic and hurdle neural ensemble trained across **150,267** faint-sky Gaia DR4 stars (`G = 13.5` to `19.5`, `125,594` clean Milky Way sources after upfront Day-4 artifact vetoes, `102,858` unbiased faint baseline and white-dwarf cooling-track training stars).

### Key Results Verified in This Bundle
- **Mutual Explaining-Away Discovery & Ablation (`data/as025_blind_15_controls_ablation.csv`):** Cross-feeding modalities (`M_k | C, M_{-k}`) allowed X-ray and astrometric anomalies to explain away `AR Sco`'s `1.38 mag` pulsations (`Z_M3 = 0.74`) and held `0.1%` FPR blind recovery to `1/15`. Conditioning strictly on core HR and sightline state (`M_k | C`) with independent hurdle survival heads boosted `AR Sco` to `Z_M3 = 5.01` (`99.97th` pct), vaulted `Gaia-BH21` (`G = 18.30`, WD + 10.2 M_sun BH) from `S_joint = 0.00` to `5.22` (`100.00th` pct), and placed `6/15` blind real exotic controls (`Gaia-BH21`, `D6-1`, `Gaia-BH3`, `AR Sco`, `D6-2`, `D6-3`) in the top `0.03%` (`>= 99.97th` percentile, `1,300x` enrichment).
- **7-Archetype Synthetic Injection Stress Test (`data/as025_synthetic_7class_benchmark.csv`):** `100.0%` recovery at both `1%` and `0.1%` FPR on faint single-channel dark black holes (`1_DarkBH_1ch_AMF`), `100.0%` (`82.4%` at `0.1%` FPR) on dust-collision outbursts, `99.8%` on hypervelocity runaway white dwarfs, `99.6%` on symbiotic/accreting binaries, `98.6%` on white-dwarf pulsars, and `0.0%` false-positive leakage at `0.1%` FPR (`0.4%` at `1%` FPR) on injected `AS-023` `G`-only close-pair artifact traps.
- **Two All-Sky Coherent Faint-Sky Weird Islands (`data/as025_faint_sky_weird_islands.csv`):** Residual-space UMAP+HDBSCAN recovers `1,959` clean high-surprise faint stars across all four Galactic quadrants (`Island 1`: `895` stars, `96.9%` anonymous dark-companion orbit manifold; `Island 0`: `1,064` stars, high-amplitude variable/pulsar/runaway manifold).
- **12 Visually Verified Anonymous Faint-Sky Discoveries (`data/as025_gold_discoveries_showcase.csv`):** Audited across Gaia DR3, 10" Gaia DR4 neighbors, SIMBAD, 10-year NEOWISE-R, 7.5-year ZTF DR23, and Legacy Survey DR10 / Pan-STARRS DR1 cutouts (`figures/cutouts/`), spanning coupled optical+IR dusty dippers (`DR4 423837444477904256`, `DR4 407895621082626944`), a `2.8-mag` fading M-dwarf (`DR4 283776529426355328`), a sub-MS void disk+orbit+variability monster (`DR4 3214320405835578240`), kicked halo dark-companion binaries (`DR4 870618977895158656` at `384 km/s`, `DR4 6045674374774499456`, `DR4 5425224258185959680`), and long-period faint M-dwarf neutron-star/mass-gap candidates (`DR4 2820326936759269760`, `DR4 2852194430161948544`, `DR4 2825991173989127168`).

## Verification
Run the standalone zero-dependency Python 3 verifier:
```bash
python verify_as025_pack.py
```
Expected output: `16/16 PASS`.
