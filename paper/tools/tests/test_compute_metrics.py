"""Synthetic gfxinfo samples only; no device or measured data required."""
import sys
import tempfile
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compute_metrics import p99_frame_ms


class FrameMetricsTests(unittest.TestCase):
    def parse(self, content):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "frames.txt").write_text(content)
            return p99_frame_ms(folder, "frames.txt")

    def test_trailing_numeric_fields_not_frame_completion(self):
        self.assertEqual(self.parse(
            "---PROFILEDATA---\nFlags,IntendedVsync,FrameCompleted,Extra\n"
            "0,1000000000,1016000000,1999000000\n---PROFILEDATA---\n"
        ), 16.0)

    def test_reordered_columns_in_second_block_and_malformed_rows(self):
        self.assertEqual(self.parse(
            "Flags,IntendedVsync,FrameCompleted,Tail\n"
            "0,1000000000,1016000000,0\n---PROFILEDATA---\n"
            "Flags,Frame_Completed,Intended_Vsync,Tail\n"
            "0,1020000000,1000000000,1\n"
            "0,invalid,1000000000,2\n0,1000000000\n"
        ), 20.0)

    def test_missing_header_does_not_guess_columns(self):
        self.assertIsNone(self.parse("0,1000000000,1016000000\n"))
