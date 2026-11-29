from pathlib import Path
import tomllib


def test_manifest_uses_supported_contract():
    root = Path(__file__).parents[1]
    agent = tomllib.loads((root / "agent.toml").read_text(encoding="utf-8"))["agent"]
    assert agent["interface_version"] == "1.0"
    assert agent["id"] == "dalil"
    assert (root / "personality.md").is_file()
    assert (root / "lore.md").is_file()

