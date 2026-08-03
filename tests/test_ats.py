import os
import sys
import unittest

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.ats_calculator import ATSCalculator
from services.skill_extractor import SkillExtractor
from services.grammar_checker import GrammarChecker
from services.section_detector import SectionDetector


class TestATSCalculator(unittest.TestCase):
    """Test cases for the ATSCalculator service."""

    def setUp(self):
        self.calculator = ATSCalculator()

    def test_calculate_empty_text(self):
        """Test calculation with empty text."""
        result = self.calculator.calculate('')
        self.assertEqual(result['overall_score'], 0)
        self.assertEqual(result['scores']['keywords'], 0)

    def test_calculate_with_text(self):
        """Test calculation with sample text."""
        text = (
            "John Doe\n"
            "john.doe@example.com\n"
            "Experienced software developer with 5 years of experience in Python, "
            "JavaScript, and cloud computing. Led development of multiple projects. "
            "Improved performance by 30%. Managed a team of 5 developers.\n"
            "Skills: Python, JavaScript, SQL, React, AWS, Docker\n"
            "Education: B.S. in Computer Science\n"
        )
        result = self.calculator.calculate(text)
        self.assertGreater(result['overall_score'], 0)
        self.assertLessEqual(result['overall_score'], 100)
        self.assertIn('scores', result)
        self.assertIn('breakdown', result)
        self.assertIn('strengths', result)
        self.assertIn('improvements', result)

    def test_keyword_score(self):
        """Test keyword score calculation."""
        text = "Python JavaScript SQL AWS Docker React"
        score = self.calculator._calculate_keyword_score(text)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_format_score(self):
        """Test format score calculation."""
        text = "john@example.com (555) 123-4567\n" + "word " * 300
        score = self.calculator._calculate_format_score(text)
        self.assertGreater(score, 50)
        self.assertLessEqual(score, 100)

    def test_content_score(self):
        """Test content score calculation."""
        text = "Developed and managed projects. Improved performance by 30%."
        sections = {'experience': {'content': 'Some experience content'}}
        score = self.calculator._calculate_content_score(text, sections)
        self.assertGreater(score, 30)
        self.assertLessEqual(score, 100)

    def test_grammar_score(self):
        """Test grammar score calculation."""
        grammar_results = {
            'errors': [],
            'total_checks': 100
        }
        score = self.calculator._calculate_grammar_score(grammar_results)
        self.assertEqual(score, 100)

        grammar_results = {
            'errors': [{'type': 'spelling'}],
            'total_checks': 100
        }
        score = self.calculator._calculate_grammar_score(grammar_results)
        self.assertLess(score, 100)

    def test_section_score(self):
        """Test section score calculation."""
        sections = {
            'summary': {'content': 'Summary content'},
            'experience': {'content': 'Experience content'},
            'education': {'content': 'Education content'},
            'skills': {'content': 'Skills content'}
        }
        score = self.calculator._calculate_section_score(sections)
        self.assertEqual(score, 60)

    def test_experience_score(self):
        """Test experience score calculation."""
        text = "5 years of experience. Senior Developer at TechCorp."
        sections = {'experience': {'content': 'Worked as a developer'}}
        score = self.calculator._calculate_experience_score(text, sections)
        self.assertGreater(score, 30)
        self.assertLessEqual(score, 100)

    def test_education_score(self):
        """Test education score calculation."""
        text = "B.S. in Computer Science. Certified AWS Solutions Architect."
        sections = {'education': {'content': 'University of Technology'}}
        score = self.calculator._calculate_education_score(text, sections)
        self.assertGreater(score, 30)
        self.assertLessEqual(score, 100)

    def test_skills_score(self):
        """Test skills score calculation."""
        skills = [
            {'name': 'Python', 'frequency': 3, 'is_highlighted': True},
            {'name': 'JavaScript', 'frequency': 2, 'is_highlighted': True},
            {'name': 'SQL', 'frequency': 1, 'is_highlighted': False},
            {'name': 'React', 'frequency': 1, 'is_highlighted': False},
            {'name': 'AWS', 'frequency': 1, 'is_highlighted': False}
        ]
        score = self.calculator._calculate_skills_score(skills)
        self.assertGreater(score, 40)
        self.assertLessEqual(score, 100)

    def test_find_missing_keywords(self):
        """Test missing keyword detection."""
        text = "Python JavaScript"
        missing = self.calculator._find_missing_keywords(text)
        self.assertTrue(len(missing) > 0)
        self.assertNotIn('python', missing)
        self.assertNotIn('javascript', missing)

    def test_find_weak_sections(self):
        """Test weak section detection."""
        sections = {
            'summary': {'content': 'Short'},
            'experience': {'content': 'Some experience content here'}
        }
        weak = self.calculator._find_weak_sections(sections)
        self.assertTrue(len(weak) > 0)

    def test_find_strengths(self):
        """Test strength identification."""
        strengths = self.calculator._find_strengths(90, 90, 90, 90, 90, 90)
        self.assertTrue(len(strengths) > 0)

    def test_generate_summary(self):
        """Test summary generation."""
        summary = self.calculator._generate_summary(90, ['Strength'], [])
        self.assertEqual(summary['rating'], 'Excellent')

        summary = self.calculator._generate_summary(60, [], ['Improvement'])
        self.assertEqual(summary['rating'], 'Fair')

        summary = self.calculator._generate_summary(30, [], ['Improvement'])
        self.assertEqual(summary['rating'], 'Needs Improvement')


class TestSkillExtractor(unittest.TestCase):
    """Test cases for the SkillExtractor service."""

    def setUp(self):
        self.extractor = SkillExtractor()

    def test_extract_empty_text(self):
        """Test extraction from empty text."""
        skills = self.extractor.extract('')
        self.assertEqual(skills, [])

    def test_extract_technical_skills(self):
        """Test technical skill extraction."""
        text = "I have experience with Python, JavaScript, and SQL."
        skills = self.extractor.extract(text)
        skill_names = [s['name'].lower() for s in skills]
        self.assertIn('python', skill_names)
        self.assertIn('javascript', skill_names)
        self.assertIn('sql', skill_names)

    def test_extract_from_skills_section(self):
        """Test extraction from skills section."""
        text = "Skills\nPython, React, Docker, Kubernetes\n"
        skills = self.extractor.extract(text)
        skill_names = [s['name'].lower() for s in skills]
        self.assertIn('python', skill_names)
        self.assertIn('react', skill_names)

    def test_skill_frequency(self):
        """Test skill frequency counting."""
        text = "Python is great. I use Python daily. Python is my favorite."
        skills = self.extractor.extract(text)
        python_skill = next((s for s in skills if s['name'].lower() == 'python'), None)
        self.assertIsNotNone(python_skill)
        self.assertGreaterEqual(python_skill['frequency'], 3)

    def test_categorize_skill(self):
        """Test skill categorization."""
        self.assertEqual(self.extractor._categorize_skill('python'), 'technical')
        self.assertEqual(self.extractor._categorize_skill('leadership'), 'soft')
        self.assertEqual(self.extractor._categorize_skill('jira'), 'tool')


class TestGrammarChecker(unittest.TestCase):
    """Test cases for the GrammarChecker service."""

    def setUp(self):
        self.checker = GrammarChecker()

    def test_check_empty_text(self):
        """Test checking empty text."""
        result = self.checker.check('')
        self.assertEqual(result['score'], 100)
        self.assertEqual(result['errors'], [])

    def test_check_clean_text(self):
        """Test checking clean text."""
        text = "This is a well-written resume with no errors."
        result = self.checker.check(text)
        self.assertGreaterEqual(result['score'], 80)

    def test_check_spelling_errors(self):
        """Test spelling error detection."""
        text = "I have experiance in software developement."
        result = self.checker.check(text)
        self.assertTrue(len(result['errors']) > 0)

    def test_check_spacing(self):
        """Test spacing error detection."""
        text = "This sentence has missing space after period.Next sentence."
        result = self.checker.check(text)
        spacing_errors = [e for e in result['errors'] if e['type'] == 'spacing']
        self.assertTrue(len(spacing_errors) > 0)

    def test_check_repeated_words(self):
        """Test repeated word detection."""
        text = "This is is a repeated word test."
        result = self.checker.check(text)
        repetition_errors = [e for e in result['errors'] if e['type'] == 'repetition']
        self.assertTrue(len(repetition_errors) > 0)


class TestSectionDetector(unittest.TestCase):
    """Test cases for the SectionDetector service."""

    def setUp(self):
        self.detector = SectionDetector()

    def test_detect_empty_text(self):
        """Test detection from empty text."""
        sections = self.detector.detect('')
        self.assertEqual(sections, {})

    def test_detect_sections(self):
        """Test section detection."""
        text = (
            "Summary\n"
            "Experienced developer.\n"
            "Experience\n"
            "Worked at TechCorp.\n"
            "Education\n"
            "B.S. in CS.\n"
            "Skills\n"
            "Python, JavaScript\n"
        )
        sections = self.detector.detect(text)
        self.assertIn('summary', sections)
        self.assertIn('experience', sections)
        self.assertIn('education', sections)
        self.assertIn('skills', sections)

    def test_detect_uppercase_headers(self):
        """Test detection of uppercase headers."""
        text = "SUMMARY\nExperienced developer.\nEXPERIENCE\nWorked at TechCorp.\n"
        sections = self.detector.detect(text)
        self.assertIn('summary', sections)
        self.assertIn('experience', sections)

    def test_get_section_summary(self):
        """Test section summary generation."""
        sections = {'summary': {'content': 'Test'}}
        summary = self.detector.get_section_summary(sections)
        self.assertEqual(summary['total_sections'], 1)
        self.assertIn('summary', summary['present'])


if __name__ == '__main__':
    unittest.main()