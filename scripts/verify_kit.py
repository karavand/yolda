from pathlib import Path
import tomllib
import zipfile

root = Path(__file__).resolve().parents[1]
agents = sorted((root / ".codex/agents").glob("*.toml"))
skills = sorted((root / ".agents/skills").glob("*/SKILL.md"))
assert len(agents) == len(skills) == 6
for path in agents:
    config = tomllib.loads(path.read_text())
    assert config["name"] == path.stem and config["developer_instructions"]
for path in skills:
    assert path.read_text().startswith(f"---\nname: {path.parent.name}\n")
required = ("AGENTS.md", "docs/PLAYBOOK.md", "docs/SERVICES.md",
            "docs/DELIVERY.md", "templates/Jenkinsfile")
for relative in required:
    assert (root / relative).stat().st_size > 0, relative
for path in sorted(root.rglob("*.zip")):
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None, path
        if path.name == "yolda-github-skills.zip":
            assert sum(n.count("/") == 3 and n.endswith("/SKILL.md")
                       for n in archive.namelist()) == 35
print("OK: 6 agent roles, 6 Yolda skills, required docs and source archives")
