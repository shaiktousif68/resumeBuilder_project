import re
from utils.constants import ATS_KEYWORDS


class ATSCalculator:
    """Calculate ATS (Applicant Tracking System) compatibility scores."""

    def calculate(self, text, sections=None, skills=None, grammar_results=None):
        """Calculate comprehensive ATS score."""
        text = text or ''
        sections = sections or {}
        skills = skills or []
        grammar_results = grammar_results or {}

        # Return zero scores for empty text
        if not text.strip():
            return {
                'overall_score': 0,
                'scores': {
                    'keywords': 0, 'format': 0, 'content': 0,
                    'grammar': 0, 'sections': 0, 'experience': 0,
                    'education': 0, 'skills': 0
                },
                'breakdown': {},
                'missing_keywords': [],
                'weak_sections': [],
                'strengths': [],
                'improvements': [],
                'summary': {
                    'rating': 'Needs Improvement',
                    'text': 'No resume text provided for analysis.',
                    'strengths_count': 0,
                    'improvements_count': 0
                }
            }

        # Calculate individual scores
        keyword_score = self._calculate_keyword_score(text)
        format_score = self._calculate_format_score(text)
        content_score = self._calculate_content_score(text, sections)
        grammar_score = self._calculate_grammar_score(grammar_results)
        section_score = self._calculate_section_score(sections)
        experience_score = self._calculate_experience_score(text, sections)
        education_score = self._calculate_education_score(text, sections)
        skills_score = self._calculate_skills_score(skills)

        # Calculate weighted overall score
        overall_score = (
            keyword_score * 0.25 +
            format_score * 0.15 +
            content_score * 0.20 +
            grammar_score * 0.10 +
            section_score * 0.10 +
            experience_score * 0.10 +
            education_score * 0.05 +
            skills_score * 0.05
        )

        # Generate breakdown
        breakdown = {
            'keywords': {
                'score': round(keyword_score, 1),
                'weight': 25,
                'description': 'Presence of industry-standard keywords'
            },
            'format': {
                'score': round(format_score, 1),
                'weight': 15,
                'description': 'Resume formatting and structure'
            },
            'content': {
                'score': round(content_score, 1),
                'weight': 20,
                'description': 'Quality and completeness of content'
            },
            'grammar': {
                'score': round(grammar_score, 1),
                'weight': 10,
                'description': 'Grammar and spelling correctness'
            },
            'sections': {
                'score': round(section_score, 1),
                'weight': 10,
                'description': 'Presence of standard resume sections'
            },
            'experience': {
                'score': round(experience_score, 1),
                'weight': 10,
                'description': 'Work experience quality and relevance'
            },
            'education': {
                'score': round(education_score, 1),
                'weight': 5,
                'description': 'Educational qualifications'
            },
            'skills': {
                'score': round(skills_score, 1),
                'weight': 5,
                'description': 'Skill coverage and relevance'
            }
        }

        # Identify missing keywords
        missing_keywords = self._find_missing_keywords(text)

        # Identify weak sections
        weak_sections = self._find_weak_sections(sections)

        # Identify strengths
        strengths = self._find_strengths(
            keyword_score, format_score, content_score,
            grammar_score, section_score, skills_score
        )

        # Generate improvements
        improvements = self._generate_improvements(
            keyword_score, format_score, content_score,
            grammar_score, section_score, experience_score,
            education_score, skills_score, missing_keywords, weak_sections
        )

        # Generate summary
        summary = self._generate_summary(overall_score, strengths, improvements)

        return {
            'overall_score': round(overall_score, 1),
            'scores': {
                'keywords': round(keyword_score, 1),
                'format': round(format_score, 1),
                'content': round(content_score, 1),
                'grammar': round(grammar_score, 1),
                'sections': round(section_score, 1),
                'experience': round(experience_score, 1),
                'education': round(education_score, 1),
                'skills': round(skills_score, 1)
            },
            'breakdown': breakdown,
            'missing_keywords': missing_keywords,
            'weak_sections': weak_sections,
            'strengths': strengths,
            'improvements': improvements,
            'summary': summary
        }

    def _calculate_keyword_score(self, text):
        """Calculate keyword match score."""
        if not text:
            return 0

        text_lower = text.lower()
        found_keywords = 0
        total_keywords = len(ATS_KEYWORDS)

        for keyword in ATS_KEYWORDS:
            if keyword.lower() in text_lower:
                found_keywords += 1

        if total_keywords == 0:
            return 0

        # Score based on percentage of keywords found
        percentage = found_keywords / total_keywords
        score = min(100, percentage * 150)  # Scale up but cap at 100

        return score

    def _calculate_format_score(self, text):
        """Calculate format score based on resume structure."""
        score = 50  # Start at 50

        # Check for contact information
        if re.search(r'[\w.+-]+@[\w-]+\.[\w.-]+', text):
            score += 10
        if re.search(r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text):
            score += 10

        # Check for proper length (300-1000 words is ideal)
        word_count = len(text.split())
        if 300 <= word_count <= 1000:
            score += 15
        elif 200 <= word_count <= 1200:
            score += 10
        elif word_count > 0:
            score += 5

        # Check for bullet points or structured lists
        if re.search(r'[•·\-*]', text):
            score += 10

        # Check for dates
        if re.search(r'\b(19|20)\d{2}\b', text):
            score += 5

        return min(100, max(0, score))

    def _calculate_content_score(self, text, sections):
        """Calculate content quality score."""
        score = 30  # Start at 30
        text_lower = text.lower()

        # Check for action verbs
        action_verbs = [
            'developed', 'managed', 'created', 'implemented', 'led', 'designed',
            'achieved', 'improved', 'increased', 'reduced', 'built', 'launched',
            'coordinated', 'organized', 'analyzed', 'optimized', 'delivered',
            'established', 'generated', 'negotiated', 'resolved', 'trained'
        ]
        action_verb_count = sum(1 for verb in action_verbs if verb in text_lower)
        score += min(20, action_verb_count * 2)

        # Check for quantifiable achievements
        if re.search(r'\d+%', text):
            score += 10
        if re.search(r'\$\d+', text):
            score += 5
        if re.search(r'\b\d+\s*(?:years?|months?)\b', text, re.IGNORECASE):
            score += 5

        # Check for section content
        if sections.get('experience', {}).get('content'):
            score += 10
        if sections.get('education', {}).get('content'):
            score += 5
        if sections.get('skills', {}).get('content'):
            score += 5
        if sections.get('summary', {}).get('content'):
            score += 5

        # Check for keywords in context
        if re.search(r'\b(?:responsible for|led|managed|developed)\b', text_lower):
            score += 5

        return min(100, max(0, score))

    def _calculate_grammar_score(self, grammar_results):
        """Calculate grammar score from grammar check results."""
        if not grammar_results:
            return 70  # Default score if grammar check unavailable

        errors = grammar_results.get('errors', [])
        total_checks = grammar_results.get('total_checks', 0)

        if total_checks == 0:
            return 70

        error_count = len(errors)
        error_rate = error_count / total_checks

        if error_rate == 0:
            return 100
        elif error_rate < 0.01:
            return 95
        elif error_rate < 0.02:
            return 90
        elif error_rate < 0.05:
            return 80
        elif error_rate < 0.10:
            return 70
        elif error_rate < 0.20:
            return 55
        else:
            return 40

    def _calculate_section_score(self, sections):
        """Calculate score based on presence of standard sections."""
        required_sections = ['summary', 'experience', 'education', 'skills']
        optional_sections = ['projects', 'certifications', 'awards', 'languages']

        score = 0
        for section in required_sections:
            if section in sections and sections[section].get('content'):
                score += 15

        for section in optional_sections:
            if section in sections and sections[section].get('content'):
                score += 5

        return min(100, score)

    def _calculate_experience_score(self, text, sections):
        """Calculate experience score."""
        score = 30  # Start at 30
        text_lower = text.lower()

        # Check for experience section
        experience_content = sections.get('experience', {}).get('content', '')
        if experience_content:
            score += 20

        # Check for years of experience
        years_match = re.search(r'(\d+)\s*(?:\+|more\s*)?years?', text_lower)
        if years_match:
            years = int(years_match.group(1))
            if years >= 5:
                score += 25
            elif years >= 3:
                score += 20
            elif years >= 1:
                score += 15
            else:
                score += 5

        # Check for leadership/management roles
        if re.search(r'\b(?:lead|senior|manager|director|head|principal)\b', text_lower):
            score += 15

        # Check for career progression indicators
        if re.search(r'\b(?:promoted|advanced|progressed)\b', text_lower):
            score += 10

        return min(100, max(0, score))

    def _calculate_education_score(self, text, sections):
        """Calculate education score."""
        score = 30  # Start at 30
        text_lower = text.lower()

        # Check for education section
        education_content = sections.get('education', {}).get('content', '')
        if education_content:
            score += 20

        # Check for degree types
        if re.search(r'\b(?:bachelor|b\.?s\.?|b\.?a\.?|b\.?tech\.?)\b', text_lower):
            score += 20
        if re.search(r'\b(?:master|m\.?s\.?|m\.?a\.?|m\.?tech\.?|mba)\b', text_lower):
            score += 20
        if re.search(r'\b(?:ph\.?d\.?|doctorate)\b', text_lower):
            score += 15

        # Check for certifications
        if re.search(r'\b(?:certified|certification|certificate)\b', text_lower):
            score += 10

        return min(100, max(0, score))

    def _calculate_skills_score(self, skills):
        """Calculate skills score."""
        if not skills:
            return 30

        score = 40  # Start at 40

        # Count skills
        skill_count = len(skills)
        if skill_count >= 15:
            score += 25
        elif skill_count >= 10:
            score += 20
        elif skill_count >= 5:
            score += 15
        elif skill_count >= 3:
            score += 10
        else:
            score += 5

        # Check for highlighted skills
        highlighted = sum(1 for s in skills if s.get('is_highlighted'))
        if highlighted >= 5:
            score += 15
        elif highlighted >= 3:
            score += 10
        elif highlighted >= 1:
            score += 5

        # Check for proficiency levels
        with_proficiency = sum(1 for s in skills if s.get('proficiency'))
        if with_proficiency >= 5:
            score += 10
        elif with_proficiency >= 3:
            score += 5

        return min(100, max(0, score))

    def _find_missing_keywords(self, text):
        """Find important keywords missing from the resume."""
        text_lower = text.lower()
        missing = []

        for keyword in ATS_KEYWORDS:
            if keyword.lower() not in text_lower:
                missing.append(keyword)

        return missing[:20]  # Return top 20 missing keywords

    def _find_weak_sections(self, sections):
        """Identify weak or missing sections."""
        weak = []
        required_sections = ['summary', 'experience', 'education', 'skills']
        optional_sections = ['projects', 'certifications', 'awards', 'languages']

        for section in required_sections:
            if section not in sections or not sections[section].get('content'):
                weak.append({
                    'section': section,
                    'status': 'missing',
                    'message': f'Missing {section} section'
                })
            elif len(sections[section]['content'].split()) < 50:
                weak.append({
                    'section': section,
                    'status': 'thin',
                    'message': f'{section.capitalize()} section could be more detailed'
                })

        for section in optional_sections:
            if section not in sections or not sections[section].get('content'):
                weak.append({
                    'section': section,
                    'status': 'optional_missing',
                    'message': f'Consider adding a {section} section'
                })

        return weak

    def _find_strengths(self, keyword_score, format_score, content_score,
                        grammar_score, section_score, skills_score):
        """Identify resume strengths."""
        strengths = []

        if keyword_score >= 70:
            strengths.append('Strong keyword coverage with industry-standard terms')
        if format_score >= 80:
            strengths.append('Excellent resume formatting and structure')
        if content_score >= 70:
            strengths.append('High-quality content with action verbs and achievements')
        if grammar_score >= 85:
            strengths.append('Excellent grammar and spelling')
        if section_score >= 80:
            strengths.append('All standard resume sections present')
        if skills_score >= 70:
            strengths.append('Comprehensive skills coverage')

        if not strengths:
            strengths.append('Resume has been uploaded successfully')

        return strengths

    def _generate_improvements(self, keyword_score, format_score, content_score,
                               grammar_score, section_score, experience_score,
                               education_score, skills_score, missing_keywords,
                               weak_sections):
        """Generate improvement suggestions."""
        improvements = []

        if keyword_score < 70:
            improvements.append({
                'category': 'keywords',
                'priority': 'high',
                'message': 'Add more industry-standard keywords to improve ATS visibility',
                'details': missing_keywords[:10]
            })

        if format_score < 70:
            improvements.append({
                'category': 'format',
                'priority': 'high',
                'message': 'Improve resume formatting with clear sections and bullet points'
            })

        if content_score < 70:
            improvements.append({
                'category': 'content',
                'priority': 'high',
                'message': 'Add more action verbs and quantifiable achievements to your experience'
            })

        if grammar_score < 80:
            improvements.append({
                'category': 'grammar',
                'priority': 'medium',
                'message': 'Review and fix grammar and spelling errors'
            })

        if section_score < 70:
            improvements.append({
                'category': 'sections',
                'priority': 'medium',
                'message': 'Add missing sections to your resume',
                'details': [w['message'] for w in weak_sections if w['status'] == 'missing']
            })

        if experience_score < 60:
            improvements.append({
                'category': 'experience',
                'priority': 'medium',
                'message': 'Highlight your work experience with specific achievements and metrics'
            })

        if education_score < 60:
            improvements.append({
                'category': 'education',
                'priority': 'low',
                'message': 'Add more details about your education and certifications'
            })

        if skills_score < 60:
            improvements.append({
                'category': 'skills',
                'priority': 'medium',
                'message': 'Add more relevant skills and indicate proficiency levels'
            })

        return improvements

    def _generate_summary(self, overall_score, strengths, improvements):
        """Generate a summary of the analysis."""
        if overall_score >= 85:
            rating = 'Excellent'
            summary = f"Your resume is in excellent shape with an ATS score of {overall_score:.1f}. It demonstrates strong keyword coverage, clear formatting, and comprehensive content."
        elif overall_score >= 70:
            rating = 'Good'
            summary = f"Your resume performs well with an ATS score of {overall_score:.1f}. A few targeted improvements could make it even stronger."
        elif overall_score >= 50:
            rating = 'Fair'
            summary = f"Your resume has an ATS score of {overall_score:.1f}. There are several areas that need improvement to increase your chances of passing ATS screening."
        else:
            rating = 'Needs Improvement'
            summary = f"Your resume has an ATS score of {overall_score:.1f}. Significant improvements are needed to make it ATS-compatible."

        return {
            'rating': rating,
            'text': summary,
            'strengths_count': len(strengths),
            'improvements_count': len(improvements)
        }