import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSET = ROOT / "docs" / "STUDIO-ASSET-HANDOFF.md"
UNREAL = ROOT / "docs" / "STUDIO-UNREAL-INTEGRATION-CONTRACT.md"
PROTOCOL = ROOT / "docs" / "STUDIO-AGENT-PROTOCOL.md"


class StudioProductionContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.asset = ASSET.read_text(encoding="utf-8")
        cls.unreal = UNREAL.read_text(encoding="utf-8")
        cls.protocol = PROTOCOL.read_text(encoding="utf-8")

    def test_asset_contract_has_provenance_integrity_and_commercial_rights(self):
        for term in ("sha-256", "license", "provenance", "manifest.json", "founder review"):
            self.assertIn(term, self.asset.lower())

    def test_asset_contract_separates_interchange_from_engine_validation(self):
        for term in ("unreal import verified", "mobile profiled", "not_run", "not unreal validation"):
            self.assertIn(term, self.asset.lower())

    def test_asset_contract_excludes_unapproved_paid_tools_and_content(self):
        self.assertIn("no comfyui", self.asset.lower())
        self.assertIn("without explicit approval", self.asset.lower())
        self.assertIn("unknown licensing blocks commercial inclusion", self.asset.lower())

    def test_unreal_contract_distinguishes_build_and_device_stages(self):
        for term in ("source review", "editor open", "compile", "android package", "device smoke test", "not_run", "blocked"):
            self.assertIn(term, self.unreal.lower())

    def test_unreal_contract_keeps_server_authority_and_mobile_requirements(self):
        for term in ("server owns damage validation", "touch controls", "thermal", "latency", "physical device"):
            self.assertIn(term, self.unreal.lower())

    def test_cloud_work_is_not_reported_as_local_runtime_validation(self):
        self.assertIn("Do not mark local tasks complete based on cloud reasoning", self.protocol)


if __name__ == "__main__":
    unittest.main()
