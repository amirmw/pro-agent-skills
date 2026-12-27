import tempfile
import unittest
from pathlib import Path

from skillsctl import discover_skills, install_skills, main


class ProAgentSkillsTests(unittest.TestCase):
    def test_all_skills_pass_validation(self) -> None:
        skills, errors = discover_skills()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(len(skills), 12)

    def test_install_subset_and_all_to_temp_dir(self) -> None:
        skills, _ = discover_skills()
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            paths = install_skills(skills, dest_root=dest, selected=["offline-llm-architect", "persian-rtl-formatter"])
            self.assertEqual(len(paths), 2)
            self.assertTrue((dest / "offline-llm-architect" / "SKILL.md").is_file())
            self.assertTrue((dest / "persian-rtl-formatter" / "SKILL.md").is_file())

    def test_cli_validate_and_dry_run_install(self) -> None:
        self.assertEqual(main(["validate"]), 0)
        with tempfile.TemporaryDirectory() as tmp:
            rc = main(["install", "--dir", tmp, "--skill", "appsec-prelaunch-audit", "--dry-run"])
            self.assertEqual(rc, 0)
            self.assertFalse((Path(tmp) / "appsec-prelaunch-audit").exists())


if __name__ == "__main__":
    unittest.main()
