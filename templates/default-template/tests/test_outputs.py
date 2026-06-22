"""Deterministic verification for the task. Map every assertion to instruction.md."""

from pathlib import Path


def test_required_outputs_exist():
  assert Path("/app/output").exists()
