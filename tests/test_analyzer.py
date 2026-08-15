from src.data_loader import load_roles
from src.skill_analyzer import analyze_skills, parse_skills


def test_parse_skills_normalizes_input():
    assert parse_skills(" Python, SQL , pandas") == {"python", "sql", "pandas"}


def test_analysis_detects_matching_and_missing_skills():
    result = analyze_skills("Data Scientist", "Python, SQL, Pandas", load_roles())
    assert result["readiness_score"] == 40
    assert result["matched_skills"] == ["Python", "SQL", "Pandas"]
    assert "Machine Learning" in result["missing_skills"]
