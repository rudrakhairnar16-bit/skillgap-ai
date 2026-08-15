from __future__ import annotations

import re

import pandas as pd


def normalize_skill(skill: str) -> str:
    return re.sub(r"\s+", " ", skill.strip().lower())


def parse_skills(skills: str | list[str]) -> set[str]:
    values = skills.split(",") if isinstance(skills, str) else skills
    return {normalize_skill(skill) for skill in values if normalize_skill(skill)}


def analyze_skills(role: str, current_skills: str | list[str], roles: pd.DataFrame) -> dict:
    """Compare a student's skills with weighted requirements for one role."""
    role_rows = roles[roles["role"].str.casefold() == role.casefold()].copy()
    if role_rows.empty:
        raise ValueError(f"Unknown role: {role}")
    student_skills = parse_skills(current_skills)
    role_rows["normalized_skill"] = role_rows["skill"].map(normalize_skill)
    matched = role_rows[role_rows["normalized_skill"].isin(student_skills)]
    missing = role_rows[~role_rows["normalized_skill"].isin(student_skills)]
    readiness = round(100 * matched["weight"].sum() / role_rows["weight"].sum())
    priority = missing.sort_values("weight", ascending=False)[["skill", "importance"]].reset_index(drop=True)
    return {"role": role, "student_skills": sorted(student_skills), "matched_skills": matched["skill"].tolist(), "missing_skills": missing["skill"].tolist(), "priority_skills": priority, "readiness_score": readiness}
