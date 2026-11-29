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
            summary["pilot_deconfounding"]["full_published_global_scaler"]["acc_4way"],
            "59/83 (71.1%)",
        )
        self.assertEqual(
            summary["pilot_deconfounding"]["full_strict_train_scaler"]["cadence4_4way"],
            "82/83 (98.8%)",
        )
        self.assertEqual(
            summary["pilot_deconfounding"]["single_era_E3_strict"]["cadence4_4way"],
            "50/50 (100.0%)",
        )


if __name__ == "__main__":
    unittest.main()
