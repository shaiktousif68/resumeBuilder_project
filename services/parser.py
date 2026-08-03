import re
import os
from PyPDF2 import PdfReader
from docx import Document


class ResumeParser:
    """Parse resume files (PDF/DOCX) and extract text and structured data."""

    def parse(self, file_path, file_type):
        """Parse a resume file and return (text, structured_data)."""
        if file_type == 'pdf':
            text = self._parse_pdf(file_path)
        elif file_type == 'docx':
            text = self._parse_docx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")

        # Clean and normalize text
        text = self._clean_text(text)

        # Extract structured data
        structured_data = self._extract_structured_data(text)

        return text, structured_data

    def _parse_pdf(self, file_path):
        """Extract text from PDF file."""
        try:
            reader = PdfReader(file_path)
            text_parts = []
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
            return '\n'.join(text_parts)
        except Exception as e:
            raise ValueError(f"Failed to parse PDF: {str(e)}")

    def _parse_docx(self, file_path):
        """Extract text from DOCX file."""
        try:
            doc = Document(file_path)
            text_parts = []

            # Extract paragraphs
            for para in doc.paragraphs:
                if para.text.strip():
                    text_parts.append(para.text)

            # Extract tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = ' | '.join(cell.text.strip() for cell in row.cells if cell.text.strip())
                    if row_text:
                        text_parts.append(row_text)

            return '\n'.join(text_parts)
        except Exception as e:
            raise ValueError(f"Failed to parse DOCX: {str(e)}")

    def _clean_text(self, text):
        """Clean and normalize extracted text."""
        if not text:
            return ''

        # Replace multiple newlines with single newline
        text = re.sub(r'\n\s*\n', '\n', text)

        # Replace multiple spaces with single space
        text = re.sub(r'[ \t]+', ' ', text)

        # Remove null bytes and other control characters
        text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', text)

        # Fix spacing after punctuation
        text = re.sub(r'([.,!?;:])(?=\S)', r'\1 ', text)

        return text.strip()

    def _extract_structured_data(self, text):
        """Extract structured data from resume text."""
        data = {
            'contact_info': self._extract_contact_info(text),
            'sections': self._detect_sections(text),
            'education': self._extract_education(text),
            'experience': self._extract_experience(text),
            'skills': self._extract_skills_section(text),
            'summary': self._extract_summary(text)
        }
        return data

    def _extract_contact_info(self, text):
        """Extract contact information from text."""
        contact = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None,
            'location': None
        }

        # Email pattern
        email_pattern = r'[\w.+-]+@[\w-]+\.[\w.-]+'
        email_match = re.search(email_pattern, text)
        if email_match:
            contact['email'] = email_match.group(0)

        # Phone pattern (handles various formats)
        phone_pattern = r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phone_match = re.search(phone_pattern, text)
        if phone_match:
            contact['phone'] = phone_match.group(0)

        # LinkedIn pattern
        linkedin_pattern = r'(?:https?://)?(?:www\.)?linkedin\.com/in/[\w-]+/?'
        linkedin_match = re.search(linkedin_pattern, text, re.IGNORECASE)
        if linkedin_match:
            contact['linkedin'] = linkedin_match.group(0)

        # GitHub pattern
        github_pattern = r'(?:https?://)?(?:www\.)?github\.com/[\w-]+/?'
        github_match = re.search(github_pattern, text, re.IGNORECASE)
        if github_match:
            contact['github'] = github_match.group(0)

        # Location pattern (City, State/Country)
        location_pattern = r'\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*,\s*(?:[A-Z]{2}|[A-Z][a-z]+)\b'
        location_match = re.search(location_pattern, text)
        if location_match:
            contact['location'] = location_match.group(0)

        return contact

    def _detect_sections(self, text):
        """Detect resume sections."""
        section_keywords = {
            'summary': ['summary', 'profile', 'objective', 'about me', 'professional summary'],
            'experience': ['experience', 'work experience', 'employment', 'professional experience', 'work history'],
            'education': ['education', 'academic', 'academics', 'qualifications', 'educational background'],
            'skills': ['skills', 'technical skills', 'core competencies', 'technologies', 'expertise'],
            'projects': ['projects', 'personal projects', 'academic projects', 'key projects'],
            'certifications': ['certifications', 'certificates', 'licenses', 'licensure'],
            'awards': ['awards', 'honors', 'achievements', 'accomplishments'],
            'languages': ['languages', 'language proficiency'],
            'interests': ['interests', 'hobbies', 'activities'],
            'references': ['references', 'referees']
        }

        sections = {}
        lines = text.split('\n')
        current_section = None

        for i, line in enumerate(lines):
            line_lower = line.strip().lower()
            is_header = False

            # Check if line matches a section header
            for section, keywords in section_keywords.items():
                for keyword in keywords:
                    # Match section headers (short lines, often uppercase or title case)
                    if (line_lower == keyword or
                        line_lower.startswith(keyword + ':') or
                        (len(line.strip()) < 40 and keyword in line_lower and
                         (line.isupper() or line.istitle()))):
                        current_section = section
                        sections[section] = {
                            'header': line.strip(),
                            'line_number': i,
                            'content': []
                        }
                        is_header = True
                        break
                if is_header:
                    break

            # Add content to current section (skip header lines)
            if current_section and line.strip() and current_section in sections and not is_header:
                sections[current_section]['content'].append(line.strip())

        # Convert content lists to text
        for section in sections:
            sections[section]['content'] = '\n'.join(sections[section]['content'])

        return sections

    def _extract_education(self, text):
        """Extract education information."""
        education = []
        degree_patterns = [
            r'\b(?:B\.?S\.?|B\.?A\.?|M\.?S\.?|M\.?A\.?|Ph\.?D\.?|MBA|B\.?Tech\.?|M\.?Tech\.?)\b',
            r'\b(?:Bachelor|Master|Doctorate|Associate)\s+(?:of|in|of Science|of Arts|of Engineering)\b',
            r'\b(?:BSc|BA|MSc|MA|PhD|MBA|BEng|MEng)\b'
        ]

        lines = text.split('\n')
        for i, line in enumerate(lines):
            for pattern in degree_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    education.append({
                        'degree': line.strip(),
                        'institution': lines[i + 1].strip() if i + 1 < len(lines) else None,
                        'year': self._extract_year(line)
                    })
                    break

        return education

    def _extract_experience(self, text):
        """Extract work experience information."""
        experience = []
        lines = text.split('\n')

        for i, line in enumerate(lines):
            # Look for job titles with company names
            if re.search(r'\b(?:Engineer|Developer|Manager|Analyst|Designer|Consultant|Lead|Director|Intern)\b',
                         line, re.IGNORECASE):
                experience.append({
                    'title': line.strip(),
                    'company': lines[i + 1].strip() if i + 1 < len(lines) else None,
                    'dates': self._extract_date_range(line + ' ' + (lines[i + 1] if i + 1 < len(lines) else '')),
                    'description': []
                })

        return experience

    def _extract_skills_section(self, text):
        """Extract skills from the skills section."""
        skills = []
        lines = text.split('\n')
        in_skills = False

        for line in lines:
            line_lower = line.strip().lower()
            if any(keyword in line_lower for keyword in ['skills', 'technologies', 'expertise', 'competencies']):
                in_skills = True
                continue
            if in_skills:
                if line.strip() and len(line.strip()) < 200:
                    # Split by common delimiters
                    parts = re.split(r'[,|•·]', line)
                    for part in parts:
                        skill = part.strip()
                        if skill and len(skill) > 1:
                            skills.append(skill)
                elif line.strip() and len(line.strip()) >= 200:
                    in_skills = False

        return skills

    def _extract_summary(self, text):
        """Extract professional summary."""
        lines = text.split('\n')
        for i, line in enumerate(lines):
            line_lower = line.strip().lower()
            if any(keyword in line_lower for keyword in ['summary', 'profile', 'objective']):
                # Collect following lines as summary
                summary_lines = []
                for next_line in lines[i + 1:i + 5]:
                    if next_line.strip() and not self._is_section_header(next_line):
                        summary_lines.append(next_line.strip())
                    else:
                        break
                return ' '.join(summary_lines)
        return None

    def _is_section_header(self, line):
        """Check if a line looks like a section header."""
        section_keywords = [
            'experience', 'education', 'skills', 'projects', 'certifications',
            'awards', 'languages', 'interests', 'references', 'summary', 'profile'
        ]
        line_lower = line.strip().lower()
        return any(keyword in line_lower for keyword in section_keywords) and len(line.strip()) < 40

    def _extract_year(self, text):
        """Extract a year from text."""
        year_match = re.search(r'\b(19|20)\d{2}\b', text)
        return year_match.group(0) if year_match else None

    def _extract_date_range(self, text):
        """Extract a date range from text."""
        date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d{4}|\d{4})\s*(?:-|–|to)\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d{4}|Present|Current|\d{4})'
        match = re.search(date_pattern, text, re.IGNORECASE)
        if match:
            return {
                'start': match.group(1),
                'end': match.group(2)
            }
        return None