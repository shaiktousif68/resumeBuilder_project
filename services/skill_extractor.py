import re
from utils.constants import TECHNICAL_SKILLS, SOFT_SKILLS, TOOLS_SKILLS


class SkillExtractor:
    """Extract skills from resume text using pattern matching and NLP."""

    def extract(self, text):
        """Extract skills from resume text."""
        if not text:
            return []

        text_lower = text.lower()
        skills = []
        seen = set()

        # Extract from known skill lists
        self._extract_from_lists(text_lower, TECHNICAL_SKILLS, 'technical', skills, seen)
        self._extract_from_lists(text_lower, SOFT_SKILLS, 'soft', skills, seen)
        self._extract_from_lists(text_lower, TOOLS_SKILLS, 'tool', skills, seen)

        # Extract skills from skills section
        self._extract_from_skills_section(text, skills, seen)

        # Extract programming languages and frameworks
        self._extract_programming_languages(text_lower, skills, seen)

        # Sort by frequency (most mentioned first)
        skills.sort(key=lambda x: x['frequency'], reverse=True)

        return skills

    def _extract_from_lists(self, text_lower, skill_list, category, skills, seen):
        """Extract skills from predefined lists."""
        for skill in skill_list:
            skill_lower = skill.lower()
            if skill_lower in text_lower:
                frequency = text_lower.count(skill_lower)
                if skill_lower not in seen:
                    seen.add(skill_lower)
                    skills.append({
                        'name': skill,
                        'category': category,
                        'frequency': frequency,
                        'is_highlighted': frequency >= 2,
                        'proficiency': self._detect_proficiency(text_lower, skill_lower)
                    })
                else:
                    # Update frequency for existing skill
                    for s in skills:
                        if s['name'].lower() == skill_lower:
                            s['frequency'] = frequency
                            break

    def _extract_from_skills_section(self, text, skills, seen):
        """Extract skills from the skills section of the resume."""
        lines = text.split('\n')
        in_skills_section = False

        for line in lines:
            line_lower = line.strip().lower()

            # Detect skills section
            if any(keyword in line_lower for keyword in ['skills', 'technologies', 'expertise', 'competencies']):
                in_skills_section = True
                continue

            if in_skills_section:
                # Stop at next section header
                if self._is_section_header(line):
                    break

                # Split by common delimiters
                parts = re.split(r'[,|•·;]', line)
                for part in parts:
                    skill = part.strip()
                    if skill and len(skill) > 1 and len(skill) < 50:
                        skill_lower = skill.lower()
                        if skill_lower not in seen:
                            seen.add(skill_lower)
                            skills.append({
                                'name': skill,
                                'category': self._categorize_skill(skill_lower),
                                'frequency': 1,
                                'is_highlighted': False,
                                'proficiency': None
                            })

    def _extract_programming_languages(self, text_lower, skills, seen):
        """Extract programming languages and frameworks."""
        patterns = [
            r'\bpython\b', r'\bjavascript\b', r'\btypescript\b', r'\bjava\b',
            r'\bc\+\+\b', r'\bc#\b', r'\bruby\b', r'\bphp\b', r'\bswift\b',
            r'\bkotlin\b', r'\bgo\b', r'\brust\b', r'\bscala\b', r'\br\b',
            r'\bsql\b', r'\bhtml\b', r'\bcss\b', r'\bnode\.?js\b',
            r'\breact\b', r'\bangular\b', r'\bvue\.?js\b', r'\bdjango\b',
            r'\bflask\b', r'\bspring\b', r'\bexpress\b', r'\bgraphql\b',
            r'\baws\b', r'\bazure\b', r'\bgcp\b', r'\bdocker\b',
            r'\bkubernetes\b', r'\bterraform\b', r'\bjenkins\b',
            r'\bgit\b', r'\bgithub\b', r'\bgitlab\b', r'\bjira\b',
            r'\btensorflow\b', r'\bpytorch\b', r'\bkeras\b', r'\bscikit[- ]learn\b',
            r'\bpandas\b', r'\bnumpy\b', r'\bmatplotlib\b', r'\bseaborn\b',
            r'\bpower bi\b', r'\btableau\b', r'\bexcel\b', r'\bgoogle analytics\b'
        ]

        for pattern in patterns:
            match = re.search(pattern, text_lower)
            if match:
                skill_name = match.group(0).strip()
                skill_lower = skill_name.lower()
                frequency = len(re.findall(pattern, text_lower))

                if skill_lower not in seen:
                    seen.add(skill_lower)
                    skills.append({
                        'name': skill_name,
                        'category': self._categorize_skill(skill_lower),
                        'frequency': frequency,
                        'is_highlighted': frequency >= 2,
                        'proficiency': self._detect_proficiency(text_lower, skill_lower)
                    })

    def _detect_proficiency(self, text_lower, skill_lower):
        """Detect proficiency level for a skill."""
        # Look for proficiency indicators near the skill
        patterns = [
            (r'\bexpert\b', 'expert'),
            (r'\badvanced\b', 'advanced'),
            (r'\bintermediate\b', 'intermediate'),
            (r'\bbeginner\b', 'beginner'),
            (r'\bproficient\b', 'advanced'),
            (r'\bfluent\b', 'expert')
        ]

        for pattern, level in patterns:
            if re.search(pattern, text_lower):
                return level

        return None

    def _categorize_skill(self, skill_lower):
        """Categorize a skill based on its name."""
        if skill_lower in [s.lower() for s in TECHNICAL_SKILLS]:
            return 'technical'
        if skill_lower in [s.lower() for s in SOFT_SKILLS]:
            return 'soft'
        if skill_lower in [s.lower() for s in TOOLS_SKILLS]:
            return 'tool'

        # Heuristic categorization
        technical_keywords = ['python', 'java', 'javascript', 'sql', 'html', 'css',
                              'react', 'angular', 'node', 'django', 'flask', 'aws',
                              'docker', 'kubernetes', 'git', 'api', 'database']
        if any(keyword in skill_lower for keyword in technical_keywords):
            return 'technical'

        soft_keywords = ['communication', 'leadership', 'team', 'management',
                         'problem', 'analytical', 'collaboration', 'time']
        if any(keyword in skill_lower for keyword in soft_keywords):
            return 'soft'

        return 'technical'

    def _is_section_header(self, line):
        """Check if a line is a section header."""
        section_keywords = [
            'experience', 'education', 'projects', 'certifications',
            'awards', 'languages', 'interests', 'references', 'summary',
            'profile', 'objective', 'work', 'employment'
        ]
        line_lower = line.strip().lower()
        return any(keyword in line_lower for keyword in section_keywords) and len(line.strip()) < 40