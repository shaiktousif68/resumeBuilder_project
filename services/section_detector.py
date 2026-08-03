import re


class SectionDetector:
    """Detect and classify sections in resume text."""

    SECTION_KEYWORDS = {
        'summary': ['summary', 'profile', 'objective', 'about me', 'professional summary', 'career objective'],
        'experience': ['experience', 'work experience', 'employment', 'professional experience', 'work history', 'career history'],
        'education': ['education', 'academic', 'academics', 'qualifications', 'educational background', 'academic background'],
        'skills': ['skills', 'technical skills', 'core competencies', 'technologies', 'expertise', 'technical expertise'],
        'projects': ['projects', 'personal projects', 'academic projects', 'key projects', 'project experience'],
        'certifications': ['certifications', 'certificates', 'licenses', 'licensure', 'professional certifications'],
        'awards': ['awards', 'honors', 'achievements', 'accomplishments', 'honours'],
        'languages': ['languages', 'language proficiency', 'language skills'],
        'interests': ['interests', 'hobbies', 'activities', 'extracurricular'],
        'references': ['references', 'referees', 'professional references'],
        'publications': ['publications', 'papers', 'research', 'research publications'],
        'volunteer': ['volunteer', 'volunteering', 'volunteer experience', 'community service']
    }

    def detect(self, text):
        """Detect sections in resume text."""
        if not text:
            return {}

        lines = text.split('\n')
        sections = {}
        current_section = None
        section_start = 0

        for i, line in enumerate(lines):
            line_stripped = line.strip()
            line_lower = line_stripped.lower()

            # Check if this line is a section header
            detected = self._detect_section_header(line_stripped, line_lower)

            if detected:
                # Save previous section
                if current_section:
                    content = '\n'.join(lines[section_start:i]).strip()
                    sections[current_section]['content'] = content
                    sections[current_section]['end_line'] = i - 1

                # Start new section
                current_section = detected['name']
                sections[current_section] = {
                    'header': line_stripped,
                    'start_line': i,
                    'end_line': None,
                    'content': '',
                    'confidence': detected['confidence'],
                    'matched_keyword': detected['keyword']
                }
                section_start = i + 1

        # Save last section
        if current_section and current_section in sections:
            content = '\n'.join(lines[section_start:]).strip()
            sections[current_section]['content'] = content
            sections[current_section]['end_line'] = len(lines) - 1

        # Remove empty sections
        sections = {k: v for k, v in sections.items() if v['content'] or v['header']}

        # Add metadata
        for name, section in sections.items():
            section['word_count'] = len(section['content'].split())
            section['line_count'] = (section['end_line'] - section['start_line'] + 1) if section['end_line'] else 0

        return sections

    def _detect_section_header(self, line, line_lower):
        """Detect if a line is a section header."""
        # Skip very long lines
        if len(line) > 60:
            return None

        # Check for exact matches or prefix matches
        for section_name, keywords in self.SECTION_KEYWORDS.items():
            for keyword in keywords:
                # Exact match
                if line_lower == keyword:
                    return {
                        'name': section_name,
                        'confidence': 1.0,
                        'keyword': keyword
                    }

                # Header with colon (e.g., "Experience:")
                if line_lower.startswith(keyword + ':'):
                    return {
                        'name': section_name,
                        'confidence': 0.95,
                        'keyword': keyword
                    }

                # Uppercase or title case header
                if (line.isupper() or line.istitle()) and keyword in line_lower:
                    # Check it's not part of a longer word
                    if re.search(r'\b' + re.escape(keyword) + r'\b', line_lower):
                        return {
                            'name': section_name,
                            'confidence': 0.85,
                            'keyword': keyword
                        }

        # Check for numbered headers (e.g., "1. Experience")
        numbered_match = re.match(r'^\d+[.)]\s+(.+)$', line_lower)
        if numbered_match:
            header_text = numbered_match.group(1).strip()
            for section_name, keywords in self.SECTION_KEYWORDS.items():
                for keyword in keywords:
                    if header_text == keyword or header_text.startswith(keyword + ':'):
                        return {
                            'name': section_name,
                            'confidence': 0.9,
                            'keyword': keyword
                        }

        # Check for decorative headers (e.g., "=== EXPERIENCE ===")
        decorative_match = re.match(r'^[=\-*_#]+\s*(.+?)\s*[=\-*_#]+$', line_lower)
        if decorative_match:
            header_text = decorative_match.group(1).strip()
            for section_name, keywords in self.SECTION_KEYWORDS.items():
                for keyword in keywords:
                    if header_text == keyword:
                        return {
                            'name': section_name,
                            'confidence': 0.9,
                            'keyword': keyword
                        }

        return None

    def get_section_summary(self, sections):
        """Generate a summary of detected sections."""
        if not sections:
            return {
                'total_sections': 0,
                'present': [],
                'missing': list(self.SECTION_KEYWORDS.keys()),
                'message': 'No sections detected in the resume.'
            }

        present = list(sections.keys())
        missing = [s for s in self.SECTION_KEYWORDS.keys() if s not in sections]

        return {
            'total_sections': len(present),
            'present': present,
            'missing': missing,
            'message': f'Detected {len(present)} sections. Missing: {", ".join(missing) if missing else "None"}'
        }