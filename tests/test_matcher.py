import unittest

from matcher import compare, extract_skills


class ExtractSkillsTests(unittest.TestCase):
    def test_aliases_are_normalised(self) -> None:
        skills = extract_skills("Built ML models with sklearn, RESTful APIs and GenAI.")
        self.assertEqual(
            skills,
            {"Machine Learning", "scikit-learn", "REST APIs", "Generative AI"},
        )

    def test_java_is_not_confused_with_javascript(self) -> None:
        self.assertEqual(extract_skills("JavaScript developer"), {"JavaScript"})


class CompareTests(unittest.TestCase):
    def test_score_and_missing_skills(self) -> None:
        result = compare(
            "Python, SQL, Flask and Git",
            "Python, SQL, Docker and REST APIs required",
        )
        self.assertEqual(result.score_percent, 50.0)
        self.assertEqual(result.matched_skills, ["Python", "SQL"])
        self.assertEqual(result.missing_skills, ["Docker", "REST APIs"])

    def test_no_detected_job_skills_scores_zero(self) -> None:
        self.assertEqual(compare("Python", "Great communication").score_percent, 0.0)


if __name__ == "__main__":
    unittest.main()
