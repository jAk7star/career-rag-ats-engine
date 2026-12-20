import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_master_profile_valid_json_and_required_keys():
    data = json.loads((ROOT / "data" / "master_profile.json").read_text(encoding="utf-8"))
    for key in ("candidate", "education", "projects", "certifications"):
        assert key in data, f"Missing required key: {key}"
    assert isinstance(data["projects"], list) and len(data["projects"]) >= 5


def test_projects_have_name_technologies_and_description():
    data = json.loads((ROOT / "data" / "master_profile.json").read_text(encoding="utf-8"))
    for project in data["projects"]:
        assert project.get("name"), "Project missing name"
        assert isinstance(project.get("technologies"), list) and project["technologies"]
        assert project.get("description"), f"Project {project['name']} missing description"


def test_example_profile_valid_json():
    data = json.loads((ROOT / "data" / "master_profile.example.json").read_text(encoding="utf-8"))
    assert "candidate" in data and "projects" in data
