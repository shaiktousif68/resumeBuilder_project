import os
import sys
import unittest

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.parser import ResumeParser


class TestResumeParser(unittest.TestCase):
    """Test cases for the ResumeParser service."""

    def setUp(self):
        self.parser = ResumeParser()

    def test_clean_text(self):
        """Test text cleaning."""
        text = "Hello   World\n\n\nThis is a test.\n"
        cleaned = self.parser._clean_text(text)
        self.assertIn("Hello World", cleaned)
        self.assertNotIn("\n\n\n", cleaned)

    def test_extract_contact_info_email(self):
        """Test email extraction."""
        text = "John Doe\njohn.doe@example.com\n123 Main St"
        contact = self.parser._extract_contact_info(text)
        self.assertEqual(contact['email'], 'john.doe@example.com')

    def test_extract_contact_info_phone(self):
        """Test phone extraction."""
        text = "Contact: (555) 123-4567"
        contact = self.parser._extract_contact_info(text)
        self.assertIsNotNone(contact['phone'])

    def test_extract_contact_info_linkedin(self):
        """Test LinkedIn URL extraction."""
        text = "linkedin.com/in/johndoe"
        contact = self.parser._extract_contact_info(text)
        self.assertIsNotNone(contact['linkedin'])

    def test_detect_sections(self):
        """Test section detection."""
        text = (
            "John Doe\n"
            "Summary\n"
            "Experienced software developer with 5 years of experience.\n"
            "\n"
            "Experience\n"
            "Senior Developer at TechCorp (2020-2023)\n"
            "\n"
            "Education\n"
            "B.S. in Computer Science\n"
            "\n"
            "Skills\n"
            "Python, JavaScript, SQL\n"
        )
        sections = self.parser._detect_sections(text)
        self.assertIn('summary', sections)
        self.assertIn('experience', sections)
        self.assertIn('education', sections)
        self.assertIn('skills', sections)

    def test_extract_education(self):
        """Test education extraction."""
        text = (
            "Education\n"
            "B.S. in Computer Science\n"
            "University of Technology\n"
            "2015-2019\n"
        )
        education = self.parser._extract_education(text)
        self.assertTrue(len(education) > 0)
        self.assertIn('degree', education[0])

    def test_extract_skills_section(self):
        """Test skills extraction from skills section."""
        text = "Skills\nPython, JavaScript, SQL, React\n"
        skills = self.parser._extract_skills_section(text)
        self.assertIn('Python', skills)
        self.assertIn('JavaScript', skills)

    def test_extract_summary(self):
        """Test summary extraction."""
        text = "Summary\nExperienced developer with expertise in Python and web development.\n"
        summary = self.parser._extract_summary(text)
        self.assertIsNotNone(summary)
        self.assertIn('developer', summary)

    def test_extract_year(self):
        """Test year extraction."""
        self.assertEqual(self.parser._extract_year("Graduated in 2019"), '2019')
        self.assertIsNone(self.parser._extract_year("No year here"))

    def test_extract_date_range(self):
        """Test date range extraction."""
        text = "Jan 2020 - Present"
        date_range = self.parser._extract_date_range(text)
        self.assertIsNotNone(date_range)
        self.assertEqual(date_range['start'], 'Jan 2020')
        self.assertEqual(date_range['end'], 'Present')

    def test_parse_empty_text(self):
        """Test parsing empty text."""
        text = ""
        cleaned = self.parser._clean_text(text)
        self.assertEqual(cleaned, '')

    def test_parse_invalid_file_type(self):
        """Test parsing with invalid file type."""
        with self.assertRaises(ValueError):
            self.parser.parse("test.txt", "txt")


if __name__ == '__main__':
    unittest.main()