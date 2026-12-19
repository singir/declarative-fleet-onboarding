import unittest
from pathlib import Path
import yaml


class TestOnboarding(unittest.TestCase):
    def test_playbook_uses_node_baseline_role(self) -> None:
        plays = yaml.safe_load(Path("deploy/ansible/node_baseline.yml").read_text(encoding="utf-8"))
        self.assertEqual(len(plays), 1)
        self.assertIn("node_baseline", plays[0].get("roles", []))
        self.assertNotIn("tasks", plays[0])

    def test_ufw_allows_ssh_before_default_deny(self) -> None:
        tasks = yaml.safe_load(Path("deploy/ansible/roles/node_baseline/tasks/main.yml").read_text(encoding="utf-8"))
        ssh_idx = next(
            (i for i, t in enumerate(tasks) if t.get("community.general.ufw", {}).get("port") in ("22", 22) and t["community.general.ufw"].get("rule") == "allow"),
            -1,
        )
        deny_idx = next(
            (i for i, t in enumerate(tasks) if t.get("community.general.ufw", {}).get("policy") == "deny"),
            -1,
        )
        self.assertGreaterEqual(ssh_idx, 0, "Missing UFW allow TCP/22 task")
        self.assertGreater(deny_idx, ssh_idx, "UFW allow TCP/22 must execute before default deny")

    def test_terraform_files_present_and_nonempty(self) -> None:
        for fn in ("main.tf", "variables.tf", "outputs.tf"):
            p = Path("deploy/terraform") / fn
            self.assertTrue(p.is_file() and p.stat().st_size > 0, f"Missing/empty {p}")


if __name__ == "__main__":
    unittest.main()
