# Declarative Fleet Automation (Terraform + Ansible)

> **Case Study:** [https://irongatelab.com/blog/declarative-fleet-automation-ansible-terraform/](https://irongatelab.com/blog/declarative-fleet-automation-ansible-terraform/)  
> **Author:** Michael Samuelson ([linkedin.com/in/mikeyitguy](https://www.linkedin.com/in/mikeyitguy/))

Zero-Touch Node Onboarding, Firewall Hardening & CA Trust Convergence

![Architecture Diagram](docs/architecture.png)

## Repository Layout
- `deploy/ansible/node_baseline.yml` — Core sanitized reference implementation
- `docs/architecture.png` — High-level architecture diagram
- `tests/` — Unit tests executed in GitHub Actions CI
- `.github/workflows/ci.yml` — Automated verification pipeline

## Run Tests
```bash
python -m unittest discover -s tests -v
```
