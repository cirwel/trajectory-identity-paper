"""Unit tests running the stdlib v2.0 postmortem reproduction suite."""

import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "reproduce_postmortem",
    ROOT / "analysis/v2_postmortem/reproduce_postmortem.py",
)
POSTMORTEM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(POSTMORTEM)


class PostmortemReproTests(unittest.TestCase):
    def test_zero_discrepancies_across_all_postmortem_checks(self):
        summary = POSTMORTEM.run_all_checks(verbose=False)
        self.assertEqual(summary["discrepancies"], 0, summary["discrepancy_messages"])
        self.assertEqual(
            summary["unitares_postmortem"]["theoretical_alpha_saturated_ceiling"],
            0.635294,
        )
        self.assertAlmostEqual(summary["anima_postmortem"]["nov_2026_similarity"], 0.655303, places=5)
        self.assertAlmostEqual(summary["anima_postmortem"]["jul_2026_similarity"], 0.615214, places=5)

        pilot = summary["pilot_deconfounding"]
        self.assertEqual(pilot["full_published_global_scaler"]["acc_4way"], "59/83 (71.1%)")
        self.assertEqual(pilot["full_published_global_scaler"]["acc_sw_in_4way"], "24/40 (60.0%)")
        self.assertEqual(
            pilot["full_published_global_scaler"]["weighting_sw_hits_of_40"],
            {"equal": 24, "inv_within_var": 23, "sqrt_F": 15, "linear_F": 13},
        )
        self.assertEqual(pilot["full_strict_train_scaler"]["state25_4way"], "61/83 (73.5%)")
        self.assertEqual(pilot["full_strict_train_scaler"]["state25_sw_in_4way"], "23/40 (57.5%)")
        self.assertEqual(pilot["full_strict_train_scaler"]["cadence4_4way"], "82/83 (98.8%)")
        self.assertEqual(pilot["full_strict_train_scaler"]["behavioral_3way_state25"], "27/40 (67.5%)")
        self.assertEqual(pilot["full_strict_train_scaler"]["behavioral_3way_cadence4"], "39/40 (97.5%)")
        self.assertEqual(pilot["single_era_E3_strict"]["state25_4way"], "36/50 (72.0%)")
        self.assertEqual(pilot["single_era_E3_strict"]["state25_sw_in_4way"], "12/26 (46.2%)")
        self.assertEqual(pilot["single_era_E3_strict"]["cadence4_4way"], "50/50 (100.0%)")
        self.assertEqual(
            pilot["matched_83_E3_test_by_train_era"]["pre_E3_B1_train_106"]["state25_sw_in_4way"],
            "15/40 (37.5%)",
        )
        self.assertEqual(
            pilot["matched_83_E3_test_by_train_era"]["pre_E3_B1_train_106"]["cadence4_4way"],
            "82/83 (98.8%)",
        )
        self.assertEqual(
            pilot["matched_83_E3_test_by_train_era"]["in_era_E3_train_77"]["state25_sw_in_4way"],
            "20/40 (50.0%)",
        )
        self.assertEqual(pilot["cross_era_B1_to_E3_transfer"]["state25_4way"], "92/160 (57.5%)")
        self.assertEqual(pilot["cross_era_B1_to_E3_transfer"]["state25_sw_in_4way"], "30/81 (37.0%)")
        self.assertEqual(pilot["cross_era_B1_to_E3_transfer"]["cadence4_4way"], "146/160 (91.2%)")


if __name__ == "__main__":
    unittest.main()
