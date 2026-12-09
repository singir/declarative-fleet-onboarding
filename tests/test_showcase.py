import unittest
from pathlib import Path
import yaml


class TestIacLayout(unittest.TestCase):
    def test_playbook_and_role_valid_yaml(self) -> None:
        plays = yaml.safe_load(Path("deploy/ansible/node_baseline.yml").read_text(encoding="utf-8"))
        self.assertEqual(plays[0]["hosts"], "all")
        tasks = yaml.safe_load(Path("deploy/ansible/roles/node_baseline/tasks/main.yml").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(tasks), 3)

    def test_terraform_files_present(self) -> None:
        for fname in ("main.tf", "variables.tf", "outputs.tf"):
            self.assertTrue((Path("deploy/terraform") / fname).is_file())


if __name__ == "__main__":
    unittest.main()
