"""
Iluikali / ASTRA — Synthetic Telemetry Simulator & Rule-Based Scoring Engine
Simulates a 100-day progressive microgravity mission profile and computes
an Autonomic Fatigue Index (AFI) plus bone-turnover risk flags.

Reference threshold ranges inspired by NASA OSDR (OSD-571, OSD-575) literature.
Note: This prototype generates synthetic data for dashboard validation;
it does not ingest raw clinical sensor streams.
"""

import numpy as np
import pandas as pd

# Physiological reference constants
HRV_BASELINE_MS = 60.0
CORTISOL_CEILING_NG_ML = 20.0
OSTEOCALCIN_CRITICAL_NG_ML = 13.0
SMOOTHING_WINDOW_DAYS = 5


def simulate_mission_telemetry(n_days: int = 100, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic progressive degradation telemetry across mission days."""
    rng = np.random.default_rng(seed)
    mission_days = np.arange(1, n_days + 1)

    # Cortisol (ng/mL): rises from baseline (5.0) toward chronic/acute stress (19.0)
    cortisol = np.round(
        np.clip(np.linspace(5.0, 19.0, n_days) + rng.normal(0.0, 1.0, n_days), 1.0, None),
        2,
    )

    # HRV (ms): declines from stable (55.0) to autonomic exhaustion (12.0)
    hrv = np.round(
        np.clip(np.linspace(55.0, 12.0, n_days) + rng.normal(0.0, 3.0, n_days), 5.0, None),
        2,
    )

    # Osteocalcin (ng/mL): slow-trend bone formation drop over weeks/months (22.0 -> 11.5)
    osteocalcin = np.round(
        np.clip(np.linspace(22.0, 11.5, n_days) + rng.normal(0.0, 0.4, n_days), 5.0, None),
        2,
    )

    return pd.DataFrame({
        "Mission_Day": mission_days,
        "Cortisol_ng_mL": cortisol,
        "HRV_ms": hrv,
        "Osteocalcin_ng_mL": osteocalcin,
    })


def compute_afi(hrv_ms: pd.Series, cortisol_ng_ml: pd.Series) -> pd.Series:
    """
    Compute Autonomic Fatigue Index (0-100%): 60% HRV depletion + 40% Cortisol load.
    Components are clipped individually to [0, 1] so healthy HRV (>60 ms)
    does not mask elevated cortisol.
    """
    hrv_load = np.clip(1.0 - (hrv_ms / HRV_BASELINE_MS), 0.0, 1.0)
    cortisol_load = np.clip(cortisol_ng_ml / CORTISOL_CEILING_NG_ML, 0.0, 1.0)
    return np.round((hrv_load * 0.6 + cortisol_load * 0.4) * 100.0, 2)


def classify_telemetry(
    df: pd.DataFrame, window: int = SMOOTHING_WINDOW_DAYS
) -> pd.DataFrame:
    """Apply rolling smoothing and decoupled fatigue/bone-loss thresholds."""
    result = df.copy()
    result["AFI_Raw_Pct"] = compute_afi(result["HRV_ms"], result["Cortisol_ng_mL"])
    result["AFI_Rolling_Pct"] = np.round(
        result["AFI_Raw_Pct"].rolling(window=window, min_periods=1).mean(), 2
    )
    result["Osteocalcin_Rolling_ng_mL"] = np.round(
        result["Osteocalcin_ng_mL"].rolling(window=window, min_periods=1).mean(), 2
    )

    result["Fatigue_Status"] = np.select(
        [result["AFI_Rolling_Pct"] >= 80.0, result["AFI_Rolling_Pct"] >= 60.0],
        ["CRITICAL_FATIGUE", "WARNING_FATIGUE"],
        default="NOMINAL_GREEN",
    )

    result["Bone_Turnover_Status"] = np.where(
        result["Osteocalcin_Rolling_ng_mL"] < OSTEOCALCIN_CRITICAL_NG_ML,
        "CRITICAL_BONE_LOSS",
        "NOMINAL_GREEN",
    )

    result["Overall_Alert_Status"] = np.select(
        [
            (result["Fatigue_Status"] == "CRITICAL_FATIGUE")
            | (result["Bone_Turnover_Status"] == "CRITICAL_BONE_LOSS"),
            result["Fatigue_Status"] == "WARNING_FATIGUE",
        ],
        ["CRITICAL_ALERT", "WARNING_FATIGUE"],
        default="NOMINAL_GREEN",
    )

    return result


def main() -> None:
    raw_df = simulate_mission_telemetry(n_days=100, seed=42)
    processed_df = classify_telemetry(raw_df)
    output_file = "ASTRA_Bioprocessed_Data.csv"
    processed_df.to_csv(output_file, index=False)
    print(f"Telemetry simulation exported to {output_file} ({len(processed_df)} rows).")


if __name__ == "__main__":
    main()
