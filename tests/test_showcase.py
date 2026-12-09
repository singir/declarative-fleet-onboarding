import unittest
from pathlib import Path
import yaml


class TestIacLayout(unittest.TestCase):
    def test_playbook_valid_yaml(self) -> None:
        plays = yaml.safe_load(Path("deploy/ansible/node_baseline.yml").read_text(encoding="utf-8"))
        self.assertEqual(len(plays), 1)
        self.assertEqual(plays[0]["hosts"], "all")


if __name__ == "__main__":
    unittest.main()
