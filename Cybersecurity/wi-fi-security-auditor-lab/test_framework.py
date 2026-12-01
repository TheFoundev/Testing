#!/usr/bin/env python3
"""Unit and safe integration tests for the Wi-Fi lab helper."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from command_reference import CommandReferenceDB
from dependency_checker import check_all_dependencies
from help_system import explain_module, get_framework_help
from lab_config import LabConfigManager
from report_generator import generate_html_report, generate_json_report, generate_markdown_report
from result_analyzer import analyze_airodump_csv, analyze_wash_output
from session_manager import SessionManager


class TestWiFiLabFramework(unittest.TestCase):
    def test_dependency_checker_checks_path_without_running_tools(self):
        summary = check_all_dependencies([sys.executable, "unlikely-missing-wifi-tool-xyz"])
        self.assertEqual(summary["total_tools"], 2)
        self.assertEqual(summary["installed_count"], 1)
        self.assertEqual(summary["missing_count"], 1)

    def test_interface_report_shape_is_passive(self):
        from interface_info import get_detailed_interface_info
        info = get_detailed_interface_info()
        self.assertIn("sysfs_interfaces", info)

    def test_config_roundtrip_uses_given_temp_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lab.json"
            mgr = LabConfigManager(str(path))
            mgr.set_param("interface", "mon0")
            self.assertEqual(LabConfigManager(str(path)).get_param("interface"), "mon0")

    def test_session_note_and_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            mgr = SessionManager(tmp)
            session_id = mgr.create_session("test session")
            note = Path(mgr.add_note("safe title", "content"))
            self.assertTrue(note.is_file())
            self.assertTrue(session_id.startswith("test-session_"))
            with self.assertRaises(ValueError):
                mgr.save_raw_output("../escape.txt", "blocked")

    def test_note_title_cannot_escape_notes_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            mgr = SessionManager(tmp)
            mgr.create_session("notes")
            path = Path(mgr.add_note("../../outside", "safe"))
            self.assertEqual(path.parent.name, "notes")

    def test_command_reference_loads_real_local_json(self):
        db = CommandReferenceDB()
        self.assertGreater(len(db.get_all_commands()), 0)
        self.assertTrue(db.search_commands("airodump"))
        self.assertIsNotNone(db.get_command_by_id("CMD-001"))

    def test_wash_parser_counts_networks(self):
        text = "BSSID Channel RSSI WPS Version WPS Locked ESSID\nAA:BB:CC:DD:EE:FF 6 -50 1.0 Yes LabAP\n"
        result = analyze_wash_output(text)
        self.assertEqual(result["total_wps_aps"], 1)
        self.assertEqual(result["locked_aps_count"], 1)

    def test_airodump_parser_reads_ap_and_client_sections(self):
        text = ("BSSID, First, Last, channel, Speed, Privacy, Cipher, Authentication, Power, Beacons, IV, LAN, ID-length, ESSID\n"
                "00:11:22:33:44:55, t, t, 11, 54, WPA2, CCMP, PSK, -42, 10, 100, 0, 7, LabAP\n"
                "Station MAC, First, Last, Power, packets, BSSID, Probed ESSIDs\n"
                "AA:BB:CC:DD:EE:FF, t, t, -55, 10, 00:11:22:33:44:55, LabAP\n")
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "sample.csv"; f.write_text(text, encoding="utf-8")
            result = analyze_airodump_csv(str(f))
        self.assertEqual(result["total_aps"], 1)
        self.assertEqual(result["total_clients"], 1)

    def test_reports_escape_untrusted_html_and_write_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = {"session_id": "<script>x</script>", "config": {"x": "<img src=x onerror=1>"}, "notes": []}
            html_path = Path(tmp) / "report.html"; json_path = Path(tmp) / "report.json"; md_path = Path(tmp) / "report.md"
            generate_html_report(data, str(html_path)); generate_json_report(data, str(json_path)); generate_markdown_report(data, str(md_path))
            html = html_path.read_text(encoding="utf-8")
            self.assertNotIn("<script>x</script>", html)
            self.assertEqual(json.loads(json_path.read_text(encoding="utf-8")), data)
            self.assertIn("Wi-Fi Security Educational Lab Report", md_path.read_text(encoding="utf-8"))

    def test_help_describes_existing_flat_modules(self):
        self.assertIn("Wi-Fi Security Educational Lab Framework", get_framework_help())
        self.assertIn("Checks whether required Linux binaries", explain_module("dependency_checker"))


if __name__ == "__main__":
    unittest.main()

