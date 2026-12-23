import unittest
from scripts.refresh import stable_release, node_lts

class SelectionTests(unittest.TestCase):
    def test_stable_tauri_only(self):
        def r(tag, **extra):
            return {"tag_name": tag, "published_at": "2026-12-01T00:00:00Z", **extra}
        data = [r("tauri-v3.0.0-alpha.1"), r("tauri-driver-v9.0.0"), r("tauri-v2.9.0"),
                r("tauri-v2.10.0"), r("tauri-v3.0.0", prerelease=True), r("tauri-v9.0.0", draft=True)]
        self.assertEqual(stable_release(data, r"tauri-v\d+\.\d+\.\d+")["tag_name"], "tauri-v2.10.0")
    def test_no_stable_release_fails(self):
        with self.assertRaises(ValueError):
            stable_release([{"tag_name": "v3.0.0-rc.1"}], r"v\d+\.\d+\.\d+")
    def test_lts_not_alpha(self):
        data = [{"version": "v27.0.0-alpha.1", "lts": False}, {"version": "v24.24.0", "lts": "Krypton"},
                {"version": "v26.15.1", "lts": "Lithium"}, {"version": "v28.0.0", "lts": False}]
        self.assertEqual(node_lts(data)["version"], "v26.15.1")
