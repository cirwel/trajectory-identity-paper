#!/usr/bin/env python3
"""Self-contained stdlib reproduction suite for Trajectory Identity v2.0.

Verifies four empirical and algebraic results using the Python standard library
only (no numpy, scipy, pandas, sklearn, database, or network access):

  1. Artifact integrity: SHA-256 digests of the de-identified window export
     (resident_windows_deidentified.csv) and numeric snapshot bundle
     (frozen_artifacts.json), plus the archived single-agent summary
     (scripts/analysis_v0.11.1_results.json).
  2. Governance-side instrument postmortem (UNITARES): exact weight
     renormalization when preferences["vector"] is absent (0.85 -> 1.00),
     component aliasing (6 nominal terms over 2 distinct quantities),
     double-epsilon Bhattacharyya saturation on 20-step ODE histories, and the
     54/85 = 0.635294 theoretical asymptote (~0.633 age attractor) sitting
     above the 0.60 lineage threshold across the interior resident regime
     (plus the 0.577286 corner-to-corner V_env counterfactual).
  3. Embodied-side instrument postmortem (Anima/Lumen): 4-of-5 component drop
     against the 2026-02-22 genesis (including belief-vector length mismatch
     11 vs 13 under schema growth and missing numpy covariance), 12-decimal
     invariance of the 2026-08-14 Eta weight fix, the 0.2554 Euclidean drift
     threshold implied by exp(-2*d) < 0.60, and the naive diagonal-covariance
     promotion failure mode.
  4. Multi-agent pilot audit (271 windows of W=150 check-ins): exact integer
     reproduction of the v0.14 nearest-centroid accuracies and weighting
     reversal, quantification of global-vs-train standardization, era-boundary
     decomposition (B1_ambiguous / B1_to_E3 / crosses_E3 / E3), cross-era vs
     within-E3 evaluation, and comparison against a 4-feature wall-clock
     inter-arrival cadence baseline that reads zero EISV or phi coordinates.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Dict, List, Optional, Sequence, Tuple


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

EXPECTED_SHA256 = {
    "resident_windows_deidentified.csv": "bd7aa9b47535ce8cf370b72e5e16808b48fb104efeb21e73f00a703d54da9d1a",
    "frozen_artifacts.json": "ba4a5ef445c3d809c356efb084d588bfe9f249f9372baa0ea7f3b7853884d8b1",
}
EXPECTED_ROOT_SHA256 = {
    "scripts/analysis_v0.11.1_results.json": "77eee913839e001a7beedaa60aab63587016f1824a194aeb689aa9e9a0125e43",
}

ORDER = ("Lumen", "Sentinel", "Watcher", "Vigil")
SOFTWARE = ("Sentinel", "Watcher", "Vigil")
DIMS = ("E", "I", "S", "V", "PHI")
STATE_FEATURES = (
    [f"mean_{d}" for d in DIMS]
    + [f"std_{d}" for d in DIMS]
    + [f"ar1_{d}" for d in DIMS]
    + [f"corr_{DIMS[a]}_{DIMS[b]}" for a in range(5) for b in range(a + 1, 5)]
)
CADENCE_FEATURES = ["log_dt_p50", "log_dt_iqr80", "log_dt_mean", "log_dt_std"]

VIABILITY_BOUNDS = {
    "E": (0.1, 0.9),
    "I": (0.3, 1.0),
    "S": (0.0, 0.6),
    "V": (-0.2, 0.15),
}


# ---------------------------------------------------------------------------
# Exact production linear algebra & similarity primitives (stdlib only)
# ---------------------------------------------------------------------------


def _det(m: List[List[float]]) -> float:
    n = len(m)
    mat = [row[:] for row in m]
    det = 1.0
    for i in range(n):
        if abs(mat[i][i]) < 1e-12:
            for j in range(i + 1, n):
                if abs(mat[j][i]) > 1e-12:
                    mat[i], mat[j] = mat[j], mat[i]
                    det *= -1
                    break
            else:
                return 0.0
        det *= mat[i][i]
        for j in range(i + 1, n):
            factor = mat[j][i] / mat[i][i]
            for k in range(i, n):
                mat[j][k] -= factor * mat[i][k]
    return det


def _inv(m: List[List[float]]) -> Optional[List[List[float]]]:
    n = len(m)
    aug = [m[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        max_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if max_row != col:
            aug[col], aug[max_row] = aug[max_row], aug[col]
        pivot = aug[col][col]
        if abs(pivot) < 1e-12:
            return None
        for j in range(2 * n):
            aug[col][j] /= pivot
        for row in range(n):
            if row != col:
                factor = aug[row][col]
                for j in range(2 * n):
                    aug[row][j] -= factor * aug[col][j]
    return [[aug[i][j + n] for j in range(n)] for i in range(n)]


def bhattacharyya_similarity(
    mu1: Sequence[float],
    cov1: List[List[float]],
    mu2: Sequence[float],
    cov2: List[List[float]],
    eps: float = 1e-6,
) -> float:
    """Exact replica of unitares/anima_mcp bhattacharyya_similarity()."""
    n = len(mu1)
    s_avg = [
        [(cov1[i][j] + cov2[i][j]) / 2.0 + (eps if i == j else 0.0) for j in range(n)]
        for i in range(n)
    ]
    s1_reg = [[cov1[i][j] + (eps if i == j else 0.0) for j in range(n)] for i in range(n)]
    s2_reg = [[cov2[i][j] + (eps if i == j else 0.0) for j in range(n)] for i in range(n)]

    det_avg = _det(s_avg)
    det1 = _det(s1_reg)
    det2 = _det(s2_reg)
    if det_avg <= 0 or det1 <= 0 or det2 <= 0:
        dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(mu1, mu2)))
        return math.exp(-dist * 2.0)

    inv_avg = _inv(s_avg)
    if inv_avg is None:
        dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(mu1, mu2)))
        return math.exp(-dist * 2.0)

    diff = [a - b for a, b in zip(mu1, mu2)]
    mahal = sum(diff[i] * inv_avg[i][j] * diff[j] for i in range(n) for j in range(n)) / 8.0
    det_term = 0.5 * math.log(det_avg / math.sqrt(det1 * det2))
    return max(0.0, min(1.0, math.exp(-(mahal + det_term))))


def cosine_similarity(v1: Sequence[float], v2: Sequence[float]) -> Optional[float]:
    if len(v1) != len(v2) or not v1:
        return None
    dot = sum(a * b for a, b in zip(v1, v2))
    n1 = math.sqrt(sum(a * a for a in v1))
    n2 = math.sqrt(sum(b * b for b in v2))
    if n1 == 0.0 or n2 == 0.0:
        return None
    return dot / (n1 * n2)


def viability_margin(set_point: Sequence[float]) -> float:
    keys = ("E", "I", "S", "V")
    margins = []
    for x, k in zip(set_point, keys):
        lo, hi = VIABILITY_BOUNDS[k]
        margins.append(max(0.0, min(x - lo, hi - x) / (hi - lo)))
    return sum(margins) / len(margins)


def unitares_similarity(
    mu1: Sequence[float],
    cov1_raw: List[List[float]],
    mu2: Sequence[float],
    cov2_raw: List[List[float]],
    tau1: float = 3.0,
    tau2: float = 3.0,
    valence1: float = 1.0,
    valence2: float = 1.0,
    producer_eps: float = 1e-6,
) -> Dict[str, float]:
    """Exact replica of unitares behavioral_trajectory + TrajectorySignature.similarity()."""
    # Producer adds 1e-6 to diagonal in _compute_covariance_4x4 (behavioral_trajectory.py:269)
    c1 = [[cov1_raw[r][c] + (producer_eps if r == c else 0.0) for c in range(4)] for r in range(4)]
    c2 = [[cov2_raw[r][c] + (producer_eps if r == c else 0.0) for c in range(4)] for r in range(4)]

    # Pi drops because _compute_preferences emits no "vector" key.
    cos_b = cosine_similarity(mu1, mu2)
    assert cos_b is not None
    sim_beta = (cos_b + 1.0) / 2.0
    # Consumer adds eps=1e-6 a second time inside bhattacharyya_similarity.
    sim_alpha = bhattacharyya_similarity(mu1, c1, mu2, c2, eps=1e-6)
    sim_rho = math.exp(-abs(math.log(tau1 / tau2)))
    sim_delta = max(0.0, 1.0 - abs(valence1 - valence2) / 2.0)

    # Eta: 0.4 * Bhattacharyya(set_point, basin_shape) + 0.3 * sim_rho + 0.3 * margin_sim
    m1, m2 = viability_margin(mu1), viability_margin(mu2)
    sim_eta = (0.4 * sim_alpha + 0.3 * sim_rho + 0.3 * (1.0 - abs(m1 - m2))) / 1.0

    # Active weights sum to 0.85 (Pi=0.15 skipped)
    weighted = 0.15 * sim_beta + 0.25 * sim_alpha + 0.20 * sim_rho + 0.10 * sim_delta + 0.15 * sim_eta
    total = weighted / 0.85
    return {
        "beta": sim_beta,
        "alpha": sim_alpha,
        "rho": sim_rho,
        "delta": sim_delta,
        "eta": sim_eta,
        "composite": total,
    }


def anima_similarity(sig1: dict, sig2: dict, include_eta_six_weight: bool = False) -> Tuple[float, List[str]]:
    """Exact replica of anima_mcp TrajectorySignature.similarity() (pre- and post-3ac59e6)."""
    weights_map = (
        {"preferences": 0.15, "beliefs": 0.15, "attractor": 0.25, "recovery": 0.20, "relational": 0.10, "eta": 0.15}
        if include_eta_six_weight
        else {"preferences": 0.18, "beliefs": 0.18, "attractor": 0.30, "recovery": 0.22, "relational": 0.12}
    )
    scores: List[float] = []
    weights: List[float] = []
    active: List[str] = []

    pv1, pv2 = sig1.get("preferences_vector"), sig2.get("preferences_vector")
    if pv1 and pv2:
        cs = cosine_similarity(pv1, pv2)
        if cs is not None:
            scores.append((cs + 1.0) / 2.0)
            weights.append(weights_map["preferences"])
            active.append("Pi")

    bv1, bv2 = sig1.get("beliefs_values"), sig2.get("beliefs_values")
    if bv1 and bv2:
        cs = cosine_similarity(bv1, bv2)
        if cs is not None:
            scores.append((cs + 1.0) / 2.0)
            weights.append(weights_map["beliefs"])
            active.append("Beta")

    c1, c2 = sig1.get("attractor_center"), sig2.get("attractor_center")
    if c1 and c2:
        cov1, cov2 = sig1.get("attractor_covariance"), sig2.get("attractor_covariance")
        if cov1 and cov2 and len(cov1) == len(c1) and len(cov2) == len(c2):
            asim = bhattacharyya_similarity(c1, cov1, c2, cov2, eps=1e-6)
        else:
            dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(c1, c2)))
            asim = math.exp(-dist * 2.0)
        scores.append(asim)
        weights.append(weights_map["attractor"])
        active.append("Alpha")

    t1, t2 = sig1.get("recovery_tau_estimate"), sig2.get("recovery_tau_estimate")
    if t1 and t2 and t1 > 0 and t2 > 0:
        scores.append(math.exp(-abs(math.log(t1 / t2))))
        weights.append(weights_map["recovery"])
        active.append("Rho")

    rv1, rv2 = sig1.get("relational_valence_tendency"), sig2.get("relational_valence_tendency")
    if rv1 is not None and rv2 is not None:
        scores.append(1.0 - abs(rv1 - rv2) / 2.0)
        weights.append(weights_map["relational"])
        active.append("Delta")

    if include_eta_six_weight and sig1.get("homeostatic") and sig2.get("homeostatic"):
        # Pre-3ac59e6 sixth term; never fires when genesis homeostatic is null.
        active.append("Eta")

    if not scores:
        return 0.5, active
    return sum(s * w for s, w in zip(scores, weights)) / sum(weights), active


# ---------------------------------------------------------------------------
# Multi-agent pilot classifiers & ANOVA F-statistic (stdlib only)
# ---------------------------------------------------------------------------


def anova_f_stats(X_tr: List[List[float]], y_tr: List[str], classes: Sequence[str]) -> List[float]:
    """Exact one-way ANOVA F-statistic matching sklearn.feature_selection.f_classif."""
    n_samples = len(X_tr)
    n_features = len(X_tr[0])
    present_classes = [c for c in classes if any(y == c for y in y_tr)]
    k = len(present_classes)
    f_vals: List[float] = []
    for j in range(n_features):
        col = [row[j] for row in X_tr]
        grand = sum(col) / n_samples
        ss_bn = 0.0
        ss_wn = 0.0
        for c in present_classes:
            grp = [row[j] for row, y in zip(X_tr, y_tr) if y == c]
            m_c = sum(grp) / len(grp)
            ss_bn += len(grp) * (m_c - grand) ** 2
            ss_wn += sum((v - m_c) ** 2 for v in grp)
        ms_bn = ss_bn / max(1, k - 1)
        ms_wn = ss_wn / max(1, n_samples - k)
        f_vals.append(ms_bn / ms_wn if ms_wn > 0 else 0.0)
    return f_vals


def fit_scaler(rows: List[List[float]]) -> Tuple[List[float], List[float]]:
    d = len(rows[0])
    n = len(rows)
    means = [sum(r[j] for r in rows) / n for j in range(d)]
    stds = [math.sqrt(sum((r[j] - means[j]) ** 2 for r in rows) / n) or 1.0 for j in range(d)]
    return means, stds


def apply_scaler(rows: List[List[float]], means: List[float], stds: List[float]) -> List[List[float]]:
    return [[(r[j] - means[j]) / stds[j] for j in range(len(means))] for r in rows]


def temporal_split_indices(records: List[dict], classes: Sequence[str], frac: float = 0.70) -> Tuple[List[int], List[int]]:
    tr: List[int] = []
    te: List[int] = []
    for c in classes:
        idx = [i for i, r in enumerate(records) if r["agent_class"] == c]
        idx.sort(key=lambda i: records[i]["window_seq"])
        cut = int(len(idx) * frac)
        tr.extend(idx[:cut])
        te.extend(idx[cut:])
    return tr, te


def nearest_centroid_predict(
    Z_tr: List[List[float]],
    y_tr: List[str],
    Z_te: List[List[float]],
    classes: Sequence[str],
    weights: Optional[List[float]] = None,
) -> List[str]:
    d = len(Z_tr[0])
    w = [1.0] * d if weights is None else weights
    w_sum = sum(w)
    if w_sum > 0:
        w = [v / w_sum * d for v in w]
    centroids: Dict[str, List[float]] = {}
    for c in classes:
        grp = [row for row, y in zip(Z_tr, y_tr) if y == c]
        if grp:
            centroids[c] = [sum(r[j] for r in grp) / len(grp) for j in range(d)]
    preds: List[str] = []
    for row in Z_te:
        best_c = min(
            centroids,
            key=lambda c: math.sqrt(sum(((row[j] - centroids[c][j]) ** 2) * w[j] for j in range(d))),
        )
        preds.append(best_c)
    return preds


def run_all_checks(verbose: bool = True) -> dict:
    discrepancies: List[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            discrepancies.append(msg)

    # ------------------------------------------------------------------
    # 1. File SHA-256 verification & single-agent archived baseline check
    # ------------------------------------------------------------------
    for fname, expected in EXPECTED_SHA256.items():
        actual = hashlib.sha256((HERE / fname).read_bytes()).hexdigest()
        check(actual == expected, f"SHA-256 mismatch on {fname}: {actual} != {expected}")
    for relpath, expected in EXPECTED_ROOT_SHA256.items():
        actual = hashlib.sha256((ROOT / relpath).read_bytes()).hexdigest()
        check(actual == expected, f"SHA-256 mismatch on {relpath}: {actual} != {expected}")

    frozen = json.loads((HERE / "frozen_artifacts.json").read_text())
    single_agent_all = json.loads((ROOT / "scripts/analysis_v0.11.1_results.json").read_text())
    single_agent = single_agent_all["original_window"]
    single_agent_ext = single_agent_all["extended_full"]
    check(single_agent["variance"]["n_observations"] == 226305, "Lumen 65d observation count != 226305")
    check(single_agent["variance"]["n_windows"] == 452, "Lumen 65d window count != 452")
    check(single_agent_ext["variance"]["n_observations"] == 238643, "Lumen 120d observation count != 238643")
    check(single_agent_ext["variance"]["n_windows"] == 477, "Lumen 120d window count != 477")
    for dim, v in single_agent["variance"]["var_of_mu"].items():
        check(v < 0.015, f"Lumen {dim} 65d var_of_mu >= 0.015: {v}")
    for dim, v in single_agent_ext["variance"]["var_of_mu"].items():
        check(v < 0.015, f"Lumen {dim} 120d var_of_mu >= 0.015: {v}")
    check(0.60 < single_agent["ar1"]["clarity"] < 0.65, f"Lumen clarity AR(1) unexpected: {single_agent['ar1']['clarity']}")
    for dim in ("warmth", "stability", "presence"):
        phi_ar1 = single_agent["ar1"][dim]
        check(0.93 < phi_ar1 < 0.99, f"Lumen {dim} AR(1) unexpected: {phi_ar1}")

    lumen_q = frozen["lumen_65d_anima_quantiles"]
    check(lumen_q["n_observations"] == 226305 and lumen_q["n_windows_500"] == 452, "Lumen quantile bundle counts mismatch")
    expected_q = {
        "warmth": (0.4129, 0.4200, 0.2670, 0.5340, 0.4184),
        "clarity": (0.8174, 0.8530, 0.7000, 0.9100, 0.8388),
        "stability": (0.8907, 0.9120, 0.7773, 1.0000, 0.9147),
        "presence": (0.8326, 0.8990, 0.6630, 0.9410, 0.9009),
    }
    for dim, (exp_m, exp_p50, exp_p10, exp_p90, exp_wp50) in expected_q.items():
        dq = lumen_q["dimensions"][dim]
        check(
            abs(dq["mean"] - exp_m) < 1e-4
            and abs(dq["p50"] - exp_p50) < 1e-4
            and abs(dq["p10"] - exp_p10) < 1e-4
            and abs(dq["p90"] - exp_p90) < 1e-4
            and abs(dq["window_mean_p50"] - exp_wp50) < 1e-4,
            f"Lumen 65d quantiles mismatch on {dim}: {dq}",
        )

    # ------------------------------------------------------------------
    # 2. UNITARES Governance Instrument Postmortem
    # ------------------------------------------------------------------
    theoretical_ceiling = 0.54 / 0.85  # (0.15*1 + 0.25*0 + 0.20*1 + 0.10*1 + 0.15*0.6) / 0.85
    check(abs(theoretical_ceiling - 54.0 / 85.0) < 1e-12, "Theoretical 54/85 ceiling arithmetic mismatch")

    # Physical-source ODE 20-step variance p50 is ~4e-9 (ledger row 9 amendment)
    cov_ode = [[4e-9 if r == c else 0.0 for c in range(4)] for r in range(4)]
    mu0 = [0.745, 0.800, 0.180, -0.055]
    sweep = {}
    for d in (0.0, 0.002, 0.010, 0.020, 0.100):
        # Equal displacement along (E, I, S, V) with Euclidean norm d
        step = d / 2.0
        mu_t = [mu0[0] + step, mu0[1] - step, mu0[2] + step, mu0[3] - step]
        sweep[d] = unitares_similarity(mu0, cov_ode, mu_t, cov_ode)

    check(abs(sweep[0.0]["composite"] - 1.0) < 1e-12, "Zero-drift UNITARES composite != 1.0")
    check(0.77 < sweep[0.002]["alpha"] < 0.79, f"Alpha at d=2e-3 unexpected: {sweep[0.002]['alpha']}")
    check(sweep[0.020]["alpha"] < 1e-10, f"Alpha at d=2e-2 not saturated: {sweep[0.020]['alpha']}")
    check(sweep[0.100]["alpha"] < 1e-250, f"Alpha at d=0.10 not saturated: {sweep[0.100]['alpha']}")
    check(0.630 < sweep[0.020]["composite"] < 0.6353, f"Composite at d=2e-2 outside ~0.633 band: {sweep[0.020]['composite']}")
    check(sweep[0.020]["composite"] > 0.60, "Interior saturated composite did not stay above 0.60 lineage threshold")

    # Extreme corner-to-corner V_env counterfactual: sim_beta drop (0.6713) pulls composite to 0.577286 < 0.60
    corner = unitares_similarity(
        [0.89, 0.31, 0.01, -0.19],
        cov_ode,
        [0.11, 0.99, 0.59, 0.14],
        cov_ode,
    )
    check(abs(corner["beta"] - 0.671300) < 1e-4, f"Corner-to-corner sim_beta mismatch: {corner['beta']}")
    check(abs(corner["composite"] - 0.577286) < 1e-5, f"Corner-to-corner V_env composite mismatch: {corner['composite']}")

    res_scores = [r["similarity"] for r in frozen["governance_side_census_2026_07_30"]["resident_mature_scores"]]
    spread = max(res_scores) - min(res_scores)
    check(abs(spread - 0.009494) < 1e-5, f"Resident score spread mismatch: {spread}")
    check(all(abs(s - theoretical_ceiling) < 0.008 for s in res_scores), "Resident scores outside 0.008 of 54/85 ceiling")

    # ------------------------------------------------------------------
    # 3. Embodied / Pi-side (Anima/Lumen) Instrument Postmortem
    # ------------------------------------------------------------------
    pi_gen = frozen["pi_side_lumen_snapshots"]["genesis_2026_02_22"]
    pi_cur = frozen["pi_side_lumen_snapshots"]["current_2026_11_27"]
    pi_jul = frozen["pi_side_lumen_snapshots"]["ledger_row12_2026_07_30"]

    sim_pre, active_pre = anima_similarity(pi_gen, pi_cur, include_eta_six_weight=True)
    sim_post, active_post = anima_similarity(pi_gen, pi_cur, include_eta_six_weight=False)
    check(active_pre == ["Alpha"] and active_post == ["Alpha"], f"Expected only Alpha active, got {active_post}")
    check(abs(sim_pre - sim_post) < 1e-12, f"Pre/post 3ac59e6 differed: {sim_pre} vs {sim_post}")
    check(abs(sim_post - 0.655303) < 1e-6, f"Nov 2026 Lumen similarity mismatch: {sim_post}")
    check(len(pi_gen["beliefs_values"]) == 11 and len(pi_cur["beliefs_values"]) == 13, "Belief schema mismatch 11 vs 13 not present")

    jul_recomputed = math.exp(-2.0 * pi_jul["euclid_center_drift"])
    check(abs(jul_recomputed - pi_jul["reported_lineage_similarity"]) < 1e-6, "Row 12 exp(-2*d) mismatch")
    crit_euclid = -0.5 * math.log(0.60)  # 0.2554128...
    check(abs(crit_euclid - 0.2554128) < 1e-6, "Critical Euclidean distance mismatch")

    # Counterfactual: promoting genesis variance list to a 4x4 diagonal covariance matrix
    diag_cov = [
        [pi_gen["attractor_variance_diagonal_only"][r] if r == c else 0.0 for c in range(4)]
        for r in range(4)
    ]
    pi_gen_promoted = dict(pi_gen, attractor_covariance=diag_cov)
    sim_promoted, _ = anima_similarity(pi_gen_promoted, pi_cur, include_eta_six_weight=False)
    check(sim_promoted < 1e-6, f"Diagonal covariance promotion did not collapse score: {sim_promoted}")

    # ------------------------------------------------------------------
    # 4. Multi-Agent Pilot Audit: Era Crossing, Leakage, and Cadence Baseline
    # ------------------------------------------------------------------
    records: List[dict] = []
    with (HERE / "resident_windows_deidentified.csv").open() as f:
        for row in csv.DictReader(f):
            records.append({
                "agent_class": row["agent_class"],
                "sensor_class": row["sensor_class"],
                "window_seq": int(row["window_seq"]),
                "era_regime": row["era_regime"],
                "state25": [float(row[k]) for k in STATE_FEATURES],
                "cadence4": [float(row[k]) for k in CADENCE_FEATURES],
            })
    check(len(records) == 271, f"Expected 271 windows, got {len(records)}")

    # 4a. Exact reproduction of published v0.14 (global StandardScaler, 4 classes, W=150)
    tr_idx, te_idx = temporal_split_indices(records, ORDER, 0.70)
    check(len(tr_idx) == 188 and len(te_idx) == 83, f"Split counts {len(tr_idx)}/{len(te_idx)} != 188/83")

    all_s25 = [r["state25"] for r in records]
    g_mean, g_std = fit_scaler(all_s25)
    Z_global = apply_scaler(all_s25, g_mean, g_std)
    Z_tr_g = [Z_global[i] for i in tr_idx]
    Z_te_g = [Z_global[i] for i in te_idx]
    y_tr = [records[i]["agent_class"] for i in tr_idx]
    y_te = [records[i]["agent_class"] for i in te_idx]

    pred_eq_g = nearest_centroid_predict(Z_tr_g, y_tr, Z_te_g, ORDER)
    hits_4way_g = sum(1 for y, p in zip(y_te, pred_eq_g) if y == p)
    sw_pairs_g = [(y, p) for y, p in zip(y_te, pred_eq_g) if y in SOFTWARE]
    hits_sw_g = sum(1 for y, p in sw_pairs_g if y == p)
    check(hits_4way_g == 59 and len(y_te) == 83, f"Published 4-way hits {hits_4way_g}/83 != 59/83")
    check(hits_sw_g == 24 and len(sw_pairs_g) == 40, f"Published software hits {hits_sw_g}/40 != 24/40")

    # Weighting reversal (published global scaler + train-fit F and inv-within-var)
    f_stats = anova_f_stats(Z_tr_g, y_tr, ORDER)
    inv_wvar = []
    for j in range(25):
        cls_vars = []
        for c in ORDER:
            vals = [row[j] for row, y in zip(Z_tr_g, y_tr) if y == c]
            m = sum(vals) / len(vals)
            cls_vars.append(sum((x - m) ** 2 for x in vals) / len(vals))
        inv_wvar.append(1.0 / max(sum(cls_vars) / len(cls_vars), 1e-6))

    pred_inv = nearest_centroid_predict(Z_tr_g, y_tr, Z_te_g, ORDER, inv_wvar)
    pred_sqrtf = nearest_centroid_predict(Z_tr_g, y_tr, Z_te_g, ORDER, [math.sqrt(v) for v in f_stats])
    pred_f = nearest_centroid_predict(Z_tr_g, y_tr, Z_te_g, ORDER, f_stats)
    sw_inv = sum(1 for y, p in zip(y_te, pred_inv) if y in SOFTWARE and y == p)
    sw_sqrtf = sum(1 for y, p in zip(y_te, pred_sqrtf) if y in SOFTWARE and y == p)
    sw_f = sum(1 for y, p in zip(y_te, pred_f) if y in SOFTWARE and y == p)
    check((sw_inv, sw_sqrtf, sw_f) == (23, 15, 13), f"Weighting hits {(sw_inv, sw_sqrtf, sw_f)} != (23, 15, 13)")

    # 4b. Strict train-only standardization + cadence4 boring baseline (4-way and 3-way behavioral)
    t_mean, t_std = fit_scaler([records[i]["state25"] for i in tr_idx])
    Z_tr_strict = apply_scaler([records[i]["state25"] for i in tr_idx], t_mean, t_std)
    Z_te_strict = apply_scaler([records[i]["state25"] for i in te_idx], t_mean, t_std)
    pred_strict = nearest_centroid_predict(Z_tr_strict, y_tr, Z_te_strict, ORDER)
    hits_4way_strict = sum(1 for y, p in zip(y_te, pred_strict) if y == p)
    hits_sw_in_4way_strict = sum(1 for y, p in zip(y_te, pred_strict) if y in SOFTWARE and y == p)
    check(hits_4way_strict == 61 and hits_sw_in_4way_strict == 23, f"Strict 4-way {hits_4way_strict}/83, sw {hits_sw_in_4way_strict}/40")

    c_mean, c_std = fit_scaler([records[i]["cadence4"] for i in tr_idx])
    C_tr = apply_scaler([records[i]["cadence4"] for i in tr_idx], c_mean, c_std)
    C_te = apply_scaler([records[i]["cadence4"] for i in te_idx], c_mean, c_std)
    pred_cad4 = nearest_centroid_predict(C_tr, y_tr, C_te, ORDER)
    hits_cad_4way = sum(1 for y, p in zip(y_te, pred_cad4) if y == p)
    check(hits_cad_4way == 82, f"Cadence 4-way hits {hits_cad_4way}/83 != 82/83")

    # Behavioral-only 3-class (Sentinel, Watcher, Vigil — excluding physical-sensor Lumen)
    sw_records = [r for r in records if r["sensor_class"] == "behavioral"]
    sw_tr_i, sw_te_i = temporal_split_indices(sw_records, SOFTWARE, 0.70)
    sw_s_m, sw_s_sd = fit_scaler([sw_records[i]["state25"] for i in sw_tr_i])
    sw_pred_s = nearest_centroid_predict(
        apply_scaler([sw_records[i]["state25"] for i in sw_tr_i], sw_s_m, sw_s_sd),
        [sw_records[i]["agent_class"] for i in sw_tr_i],
        apply_scaler([sw_records[i]["state25"] for i in sw_te_i], sw_s_m, sw_s_sd),
        SOFTWARE,
    )
    sw_y_te = [sw_records[i]["agent_class"] for i in sw_te_i]
    hits_3way_state = sum(1 for y, p in zip(sw_y_te, sw_pred_s) if y == p)

    sw_c_m, sw_c_sd = fit_scaler([sw_records[i]["cadence4"] for i in sw_tr_i])
    sw_pred_c = nearest_centroid_predict(
        apply_scaler([sw_records[i]["cadence4"] for i in sw_tr_i], sw_c_m, sw_c_sd),
        [sw_records[i]["agent_class"] for i in sw_tr_i],
        apply_scaler([sw_records[i]["cadence4"] for i in sw_te_i], sw_c_m, sw_c_sd),
        SOFTWARE,
    )
    hits_3way_cad = sum(1 for y, p in zip(sw_y_te, sw_pred_c) if y == p)
    check(hits_3way_state == 27 and hits_3way_cad == 39, f"3-way behavioral hits state={hits_3way_state}/40, cad={hits_3way_cad}/40")

    # 4c. Era-boundary audit & single-era E3 slice + cross-era transfer (B1_to_E3 -> E3)
    era_counts: Dict[str, int] = {}
    for r in records:
        era_counts[r["era_regime"]] = era_counts.get(r["era_regime"], 0) + 1
    check(
        era_counts == {"B1_ambiguous": 1, "B1_to_E3": 106, "crosses_E3": 4, "E3": 160},
        f"Unexpected era breakdown: {era_counts}",
    )
    tr_pre_e3 = sum(1 for i in tr_idx if records[i]["era_regime"] != "E3")
    te_in_e3 = sum(1 for i in te_idx if records[i]["era_regime"] == "E3")
    check(tr_pre_e3 == 111 and te_in_e3 == 83, f"Train pre-E3={tr_pre_e3}/188, Test E3={te_in_e3}/83")

    # Single-era E3-only evaluation (160 windows: per-class int(n*0.7) -> 110 train / 50 test)
    e3_records = [r for r in records if r["era_regime"] == "E3"]
    e3_tr_i, e3_te_i = temporal_split_indices(e3_records, ORDER, 0.70)
    check(len(e3_tr_i) == 110 and len(e3_te_i) == 50, f"E3 split counts {len(e3_tr_i)}/{len(e3_te_i)} != 110/50")
    e3_y_tr = [e3_records[i]["agent_class"] for i in e3_tr_i]
    e3_y_te = [e3_records[i]["agent_class"] for i in e3_te_i]
    e3_s_m, e3_s_sd = fit_scaler([e3_records[i]["state25"] for i in e3_tr_i])
    e3_pred_s = nearest_centroid_predict(
        apply_scaler([e3_records[i]["state25"] for i in e3_tr_i], e3_s_m, e3_s_sd),
        e3_y_tr,
        apply_scaler([e3_records[i]["state25"] for i in e3_te_i], e3_s_m, e3_s_sd),
        ORDER,
    )
    e3_hits_4way = sum(1 for y, p in zip(e3_y_te, e3_pred_s) if y == p)
    e3_sw_total = sum(1 for y in e3_y_te if y in SOFTWARE)
    e3_hits_sw_in_4way = sum(1 for y, p in zip(e3_y_te, e3_pred_s) if y in SOFTWARE and y == p)
    check(
        e3_hits_4way == 36 and e3_sw_total == 26 and e3_hits_sw_in_4way == 12,
        f"E3 state25 hits 4way={e3_hits_4way}/50, sw={e3_hits_sw_in_4way}/{e3_sw_total}",
    )

    e3_c_m, e3_c_sd = fit_scaler([e3_records[i]["cadence4"] for i in e3_tr_i])
    e3_pred_c = nearest_centroid_predict(
        apply_scaler([e3_records[i]["cadence4"] for i in e3_tr_i], e3_c_m, e3_c_sd),
        e3_y_tr,
        apply_scaler([e3_records[i]["cadence4"] for i in e3_te_i], e3_c_m, e3_c_sd),
        ORDER,
    )
    e3_hits_cad = sum(1 for y, p in zip(e3_y_te, e3_pred_c) if y == p)
    check(e3_hits_cad == 50, f"E3 cadence hits {e3_hits_cad}/50 != 50/50")

    # Cross-era transfer on matched 83 held-out E3 test windows (train B1_to_E3=106 vs in-era E3=77)
    b1_in_tr = [i for i in tr_idx if records[i]["era_regime"] == "B1_to_E3"]
    e3_in_tr = [i for i in tr_idx if records[i]["era_regime"] == "E3"]
    check(len(b1_in_tr) == 106 and len(e3_in_tr) == 77, f"Train era subsets {len(b1_in_tr)}/{len(e3_in_tr)} != 106/77")

    b1m_s_m, b1m_s_sd = fit_scaler([records[i]["state25"] for i in b1_in_tr])
    b1m_pred_s = nearest_centroid_predict(
        apply_scaler([records[i]["state25"] for i in b1_in_tr], b1m_s_m, b1m_s_sd),
        [records[i]["agent_class"] for i in b1_in_tr],
        apply_scaler([records[i]["state25"] for i in te_idx], b1m_s_m, b1m_s_sd),
        ORDER,
    )
    b1m_hits_4way = sum(1 for y, p in zip(y_te, b1m_pred_s) if y == p)
    b1m_hits_sw = sum(1 for y, p in zip(y_te, b1m_pred_s) if y in SOFTWARE and y == p)
    b1m_c_m, b1m_c_sd = fit_scaler([records[i]["cadence4"] for i in b1_in_tr])
    b1m_pred_c = nearest_centroid_predict(
        apply_scaler([records[i]["cadence4"] for i in b1_in_tr], b1m_c_m, b1m_c_sd),
        [records[i]["agent_class"] for i in b1_in_tr],
        apply_scaler([records[i]["cadence4"] for i in te_idx], b1m_c_m, b1m_c_sd),
        ORDER,
    )
    b1m_hits_cad = sum(1 for y, p in zip(y_te, b1m_pred_c) if y == p)
    check(
        b1m_hits_4way == 49 and b1m_hits_sw == 15 and b1m_hits_cad == 82,
        f"Matched-test cross-era hits 4way={b1m_hits_4way}/83, sw={b1m_hits_sw}/40, cad={b1m_hits_cad}/83",
    )

    e3m_s_m, e3m_s_sd = fit_scaler([records[i]["state25"] for i in e3_in_tr])
    e3m_pred_s = nearest_centroid_predict(
        apply_scaler([records[i]["state25"] for i in e3_in_tr], e3m_s_m, e3m_s_sd),
        [records[i]["agent_class"] for i in e3_in_tr],
        apply_scaler([records[i]["state25"] for i in te_idx], e3m_s_m, e3m_s_sd),
        ORDER,
    )
    e3m_hits_4way = sum(1 for y, p in zip(y_te, e3m_pred_s) if y == p)
    e3m_hits_sw = sum(1 for y, p in zip(y_te, e3m_pred_s) if y in SOFTWARE and y == p)
    e3m_c_m, e3m_c_sd = fit_scaler([records[i]["cadence4"] for i in e3_in_tr])
    e3m_pred_c = nearest_centroid_predict(
        apply_scaler([records[i]["cadence4"] for i in e3_in_tr], e3m_c_m, e3m_c_sd),
        [records[i]["agent_class"] for i in e3_in_tr],
        apply_scaler([records[i]["cadence4"] for i in te_idx], e3m_c_m, e3m_c_sd),
        ORDER,
    )
    e3m_hits_cad = sum(1 for y, p in zip(y_te, e3m_pred_c) if y == p)
    check(
        e3m_hits_4way == 50 and e3m_hits_sw == 20 and e3m_hits_cad == 82,
        f"Matched-test in-era E3 hits 4way={e3m_hits_4way}/83, sw={e3m_hits_sw}/40, cad={e3m_hits_cad}/83",
    )

    # Cross-era transfer across full eras: train strictly on B1_to_E3 (106 windows), test strictly on E3 (160 windows)
    b1_records = [r for r in records if r["era_regime"] == "B1_to_E3"]
    check(len(b1_records) == 106 and len(e3_records) == 160, f"Cross-era counts {len(b1_records)}/{len(e3_records)} != 106/160")
    b1_s_m, b1_s_sd = fit_scaler([r["state25"] for r in b1_records])
    xfer_pred_s = nearest_centroid_predict(
        apply_scaler([r["state25"] for r in b1_records], b1_s_m, b1_s_sd),
        [r["agent_class"] for r in b1_records],
        apply_scaler([r["state25"] for r in e3_records], b1_s_m, b1_s_sd),
        ORDER,
    )
    xfer_y_te = [r["agent_class"] for r in e3_records]
    xfer_hits_4way = sum(1 for y, p in zip(xfer_y_te, xfer_pred_s) if y == p)
    xfer_sw_total = sum(1 for y in xfer_y_te if y in SOFTWARE)
    xfer_hits_sw = sum(1 for y, p in zip(xfer_y_te, xfer_pred_s) if y in SOFTWARE and y == p)
    check(
        xfer_hits_4way == 92 and xfer_sw_total == 81 and xfer_hits_sw == 30,
        f"Cross-era state25 hits 4way={xfer_hits_4way}/160, sw={xfer_hits_sw}/{xfer_sw_total}",
    )

    b1_c_m, b1_c_sd = fit_scaler([r["cadence4"] for r in b1_records])
    xfer_pred_c = nearest_centroid_predict(
        apply_scaler([r["cadence4"] for r in b1_records], b1_c_m, b1_c_sd),
        [r["agent_class"] for r in b1_records],
        apply_scaler([r["cadence4"] for r in e3_records], b1_c_m, b1_c_sd),
        ORDER,
    )
    xfer_hits_cad = sum(1 for y, p in zip(xfer_y_te, xfer_pred_c) if y == p)
    check(xfer_hits_cad == 146, f"Cross-era cadence hits {xfer_hits_cad}/160 != 146/160")

    summary = {
        "discrepancies": len(discrepancies),
        "discrepancy_messages": discrepancies,
        "unitares_postmortem": {
            "theoretical_alpha_saturated_ceiling": round(theoretical_ceiling, 6),
            "sweep_alpha_d_0_002": round(sweep[0.002]["alpha"], 6),
            "sweep_alpha_d_0_020": sweep[0.020]["alpha"],
            "sweep_composite_d_0_020": round(sweep[0.020]["composite"], 6),
            "resident_mature_spread": round(spread, 6),
        },
        "anima_postmortem": {
            "active_components": active_post,
            "nov_2026_similarity": round(sim_post, 6),
            "pre_post_3ac59e6_abs_diff": abs(sim_pre - sim_post),
            "jul_2026_similarity": round(jul_recomputed, 6),
            "critical_euclid_for_0_60": round(crit_euclid, 6),
            "promoted_diagonal_covariance_similarity": sim_promoted,
        },
        "pilot_deconfounding": {
            "full_published_global_scaler": {
                "n_train": len(tr_idx),
                "n_test": len(te_idx),
                "acc_4way": f"{hits_4way_g}/{len(y_te)} ({hits_4way_g / len(y_te):.1%})",
                "acc_sw_in_4way": f"{hits_sw_g}/{len(sw_pairs_g)} ({hits_sw_g / len(sw_pairs_g):.1%})",
                "weighting_sw_hits_of_40": {
                    "equal": hits_sw_g,
                    "inv_within_var": sw_inv,
                    "sqrt_F": sw_sqrtf,
                    "linear_F": sw_f,
                },
            },
            "full_strict_train_scaler": {
                "state25_4way": f"{hits_4way_strict}/{len(y_te)} ({hits_4way_strict / len(y_te):.1%})",
                "state25_sw_in_4way": f"{hits_sw_in_4way_strict}/{len(sw_pairs_g)} ({hits_sw_in_4way_strict / len(sw_pairs_g):.1%})",
                "cadence4_4way": f"{hits_cad_4way}/{len(y_te)} ({hits_cad_4way / len(y_te):.1%})",
                "behavioral_3way_state25": f"{hits_3way_state}/{len(sw_y_te)} ({hits_3way_state / len(sw_y_te):.1%})",
                "behavioral_3way_cadence4": f"{hits_3way_cad}/{len(sw_y_te)} ({hits_3way_cad / len(sw_y_te):.1%})",
            },
            "era_breakdown_windows": era_counts,
            "single_era_E3_strict": {
                "n_train": len(e3_tr_i),
                "n_test": len(e3_te_i),
                "state25_4way": f"{e3_hits_4way}/{len(e3_y_te)} ({e3_hits_4way / len(e3_y_te):.1%})",
                "state25_sw_in_4way": f"{e3_hits_sw_in_4way}/{e3_sw_total} ({e3_hits_sw_in_4way / e3_sw_total:.1%})",
                "cadence4_4way": f"{e3_hits_cad}/{len(e3_y_te)} ({e3_hits_cad / len(e3_y_te):.1%})",
            },
            "matched_83_E3_test_by_train_era": {
                "pre_E3_B1_train_106": {
                    "state25_4way": f"{b1m_hits_4way}/{len(y_te)} ({b1m_hits_4way / len(y_te):.1%})",
                    "state25_sw_in_4way": f"{b1m_hits_sw}/{len(sw_pairs_g)} ({b1m_hits_sw / len(sw_pairs_g):.1%})",
                    "cadence4_4way": f"{b1m_hits_cad}/{len(y_te)} ({b1m_hits_cad / len(y_te):.1%})",
                },
                "in_era_E3_train_77": {
                    "state25_4way": f"{e3m_hits_4way}/{len(y_te)} ({e3m_hits_4way / len(y_te):.1%})",
                    "state25_sw_in_4way": f"{e3m_hits_sw}/{len(sw_pairs_g)} ({e3m_hits_sw / len(sw_pairs_g):.1%})",
                    "cadence4_4way": f"{e3m_hits_cad}/{len(y_te)} ({e3m_hits_cad / len(y_te):.1%})",
                },
            },
            "cross_era_B1_to_E3_transfer": {
                "n_train": len(b1_records),
                "n_test": len(e3_records),
                "state25_4way": f"{xfer_hits_4way}/{len(xfer_y_te)} ({xfer_hits_4way / len(xfer_y_te):.1%})",
                "state25_sw_in_4way": f"{xfer_hits_sw}/{xfer_sw_total} ({xfer_hits_sw / xfer_sw_total:.1%})",
                "cadence4_4way": f"{xfer_hits_cad}/{len(xfer_y_te)} ({xfer_hits_cad / len(xfer_y_te):.1%})",
            },
        },
    }

    if verbose:
        print(json.dumps(summary, indent=2))
        print(f"DISCREPANCIES: {len(discrepancies)}")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true", help="suppress JSON summary on pass")
    args = parser.parse_args()
    summary = run_all_checks(verbose=not args.quiet)
    if summary["discrepancies"] != 0:
        for msg in summary["discrepancy_messages"]:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 1
    if args.quiet:
        print("DISCREPANCIES: 0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
