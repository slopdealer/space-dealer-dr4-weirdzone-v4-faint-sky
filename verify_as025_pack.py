"""Standalone Python standard-library verifier (16 checks) for study AS-025."""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

PACK = Path(__file__).resolve().parent
DATA = PACK / "data"
FIGS = PACK / "figures"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_csv(p: Path) -> list[dict]:
    with p.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    checks = []

    def check(name: str, cond: bool, detail: str) -> None:
        checks.append((name, bool(cond), detail))
        status = "PASS" if cond else "FAIL"
        print(f"[{status}] {name}: {detail}")

    # 1. Core files exist
    req_files = [
        DATA / "as025_summary.json",
        DATA / "as025_blind_15_controls_ablation.csv",
        DATA / "as025_synthetic_7class_benchmark.csv",
        DATA / "as025_faint_sky_weird_islands.csv",
        DATA / "as025_stage5_vetted_58_discoveries.csv",
        DATA / "as025_gold_discoveries_showcase.csv",
        FIGS / "fig1_as025_benchmarks_and_ablation.png",
        FIGS / "fig2_as025_faint_sky_discoveries_forensics.png",
        PACK / "manifest.json",
    ]
    missing = [str(p.name) for p in req_files if not p.exists()]
    check("01_required_files_present", len(missing) == 0, f"missing={missing}")

    summary = json.loads((DATA / "as025_summary.json").read_text(encoding="utf-8"))
    ctrls = load_csv(DATA / "as025_blind_15_controls_ablation.csv")
    syn = load_csv(DATA / "as025_synthetic_7class_benchmark.csv")
    isl = load_csv(DATA / "as025_faint_sky_weird_islands.csv")
    s5 = load_csv(DATA / "as025_stage5_vetted_58_discoveries.csv")
    gold = load_csv(DATA / "as025_gold_discoveries_showcase.csv")

    # 2. Sample size and 100 ensemble models
    check("02_sample_and_models", summary["n_total_stars"] == 150267 and summary["n_clean_milky_way"] == 125594 and summary["n_models"] == 100,
          f"total={summary['n_total_stars']}, clean={summary['n_clean_milky_way']}, models={summary['n_models']}")

    # 3. Upfront Day-4 DR4 vetoes recorded
    vt = summary["upfront_dr4_vetoes"]
    check("03_upfront_dr4_vetoes", vt["as023_gonly_vari"] == 6642 and vt["as020_orb_alt_lt30d"] == 80 and vt["as025_scanlaw_p_le210d_amf"] == 676,
          f"AS023={vt['as023_gonly_vari']}, AS020={vt['as020_orb_alt_lt30d']}, AS025={vt['as025_scanlaw_p_le210d_amf']}")

    # 4. All 15 blind real exotic controls present & clean
    check("04_all_15_blind_controls_clean", len(ctrls) == 15 and all(r["is_clean_wz4"] == "True" for r in ctrls),
          f"n_controls={len(ctrls)}")

    # 5. Mutual Explaining-Away Ablation proof (Run 2 beats Run 1 on p99.9 & AR Sco Z_M3 & Gaia-BH21!)
    ab = summary["ablation_run1_vs_run2_15_controls"]
    check("05_explaining_away_ablation", ab["run2_corecond_rec_p999"] == 6 and ab["run1_crossmodal_rec_p999"] == 1 and ab["ar_sco_Z_M3_run2"] > 4.5 and ab["gaia_bh21_S_joint_run2"] > 5.0,
          f"p99.9: {ab['run1_crossmodal_rec_p999']}->{ab['run2_corecond_rec_p999']}, AR Sco Z_M3: {ab['ar_sco_Z_M3_run1']}->{ab['ar_sco_Z_M3_run2']}, BH21 S: {ab['gaia_bh21_S_joint_run1']}->{ab['gaia_bh21_S_joint_run2']}")

    # 6. Gaia-BH21 & D6-1/2/3 & Gaia-BH3 & AR Sco all >= 99.97th pct
    top6 = [r for r in ctrls if float(r["S_joint_pct"]) >= 99.95]
    check("06_six_controls_top_0p05pct", len(top6) == 6, f"top6={[r['control_label'] for r in top6]}")

    # 7. Synthetic 7-class benchmark rows & 100% dark BH + dust collision recovery
    syn_map = {r["archetype"]: r for r in syn}
    check("07_synthetic_darkbh_100pct", len(syn) == 7 and float(syn_map["1_DarkBH_1ch_AMF"]["recovery_Sjoint_0p1pctFPR"]) == 100.0 and float(syn_map["3_DustCollision_2ch_IR_Vari"]["recovery_Sjoint_1pctFPR"]) == 100.0,
          f"DarkBH@0.1%={syn_map['1_DarkBH_1ch_AMF']['recovery_Sjoint_0p1pctFPR']}%, Dust@1%={syn_map['3_DustCollision_2ch_IR_Vari']['recovery_Sjoint_1pctFPR']}%")

    # 8. Artifact trap AS-023 G-only 0.0% false positive rate at 0.1% FPR
    check("08_artifact_trap_zero_leakage", float(syn_map["7_ArtifactTrap_AS023_Gonly"]["recovery_Sjoint_0p1pctFPR"]) == 0.0 and float(syn_map["7_ArtifactTrap_AS023_Gonly"]["recovery_Sjoint_1pctFPR"]) <= 1.0,
          f"Trap@0.1%={syn_map['7_ArtifactTrap_AS023_Gonly']['recovery_Sjoint_0p1pctFPR']}%, Trap@1%={syn_map['7_ArtifactTrap_AS023_Gonly']['recovery_Sjoint_1pctFPR']}%")

    # 9. Two all-sky coherent Faint-Sky Weird Islands
    check("09_two_allsky_weird_islands", len(isl) == 2 and all(r["allsky_coherent"] == "True" for r in isl) and sum(int(r["n_stars"]) for r in isl) == 1959,
          f"islands={len(isl)}, total_stars={sum(int(r['n_stars']) for r in isl)}")

    # 10. Stage 5 autopsy count & isolation/anonymity counts
    n_iso = sum(1 for r in s5 if r["isolated_10as"] == "True")
    n_lowref = sum(1 for r in s5 if r["simbad_nbref_le_1"] == "True")
    lowref_matches = all((r["simbad_nbref_le_1"] == "True") == (int(float(r["simbad_nbref"])) <= 1) for r in s5)
    check("10_stage5_autopsy_counts", len(s5) == 58 and n_iso == 30 and n_lowref == 53 and lowref_matches,
          f"vetted={len(s5)}, isolated={n_iso}, SIMBAD nbref<=1={n_lowref}, flags_match={lowref_matches}")

    # 11. Gold showcase has 12 isolated discoveries, zero SIMBAD galaxies, zero P<=210 d orbits
    bad_gal = [r["source_id"] for r in gold if r.get("simbad_otype", "") == "G"]
    bad_p = [r["source_id"] for r in gold if r["nss_period"] and float(r["nss_period"]) <= 210.0]
    check("11_gold_12_clean_no_impostors", len(gold) == 12 and all(r["isolated_10as"] == "True" for r in gold) and len(bad_gal) == 0 and len(bad_p) == 0,
          f"gold={len(gold)}, bad_gal={bad_gal}, short_p={bad_p}")

    # 12. Gold coupled optical+IR dippers confirmed in NEOWISE-R & ZTF DR23
    dip1 = [r for r in gold if r["source_id"] == "423837444477904256"][0]
    dip2 = [r for r in gold if r["source_id"] == "407895621082626944"][0]
    check("12_gold_coupled_ir_optical_dippers", float(dip1["nw_w1_span"]) >= 0.65 and float(dip1["ztf_g_amp"]) >= 1.15 and float(dip2["nw_w1_span"]) >= 0.40 and float(dip2["ztf_g_amp"]) >= 0.75,
          f"4238: nw={dip1['nw_w1_span']}/ztfg={dip1['ztf_g_amp']}, 4078: nw={dip2['nw_w1_span']}/ztfg={dip2['ztf_g_amp']}")

    # 13. Gold long-period dark companions all have M2_min >= 1.10 M_sun and P > 400 d (6 of 7 above Chandrasekhar 1.45 M_sun!)
    g_orbs = [r for r in gold if r["nss_amf"]]
    check("13_gold_dark_companions_physics", len(g_orbs) == 7 and all(float(r["nss_period"]) > 400.0 and float(r["m2_dark_min_msun"]) >= 1.10 for r in g_orbs),
          f"n_orbs={len(g_orbs)}, min_P={min(float(r['nss_period']) for r in g_orbs):.1f}d, min_M2={min(float(r['m2_dark_min_msun']) for r in g_orbs):.2f}")

    # 14. Both 300-DPI figures are valid non-trivial PNGs (>150 KB)
    f1_sz = (FIGS / "fig1_as025_benchmarks_and_ablation.png").stat().st_size
    f2_sz = (FIGS / "fig2_as025_faint_sky_discoveries_forensics.png").stat().st_size
    check("14_figures_valid_png", f1_sz > 150000 and f2_sz > 150000, f"fig1={f1_sz:,}B, fig2={f2_sz:,}B")

    # 15. SHA-256 manifest integrity check across all pack files
    man = json.loads((PACK / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for rel, expected in man["files"].items():
        p = PACK / rel
        if not p.exists() or sha256_file(p) != expected:
            bad_hash.append(rel)
    check("15_sha256_manifest_integrity", len(bad_hash) == 0 and len(man["files"]) >= 10, f"verified={len(man['files'])}, mismatches={bad_hash}")

    # 16. Editorial hygiene check (zero forbidden paths/codenames in pack JSON/README)
    forbidden = ["AstroCore", "AstroGuard", "GPUceratops", "H:\\Projects", "C:\\Users", "slop_lane"]
    hits = []
    for p in [DATA / "as025_summary.json", PACK / "README.md"]:
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for kw in forbidden:
                if kw.lower() in txt.lower():
                    hits.append(f"{p.name}:{kw}")
    check("16_public_hygiene_clean", len(hits) == 0, f"hits={hits}")

    passed = sum(1 for _, ok, _ in checks if ok)
    print(f"\n=== AS-025 VERIFIER SUMMARY: {passed}/{len(checks)} PASS ===")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
