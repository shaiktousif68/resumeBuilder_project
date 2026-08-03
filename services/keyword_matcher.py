import re
from collections import Counter


class KeywordMatcher:
    """Match resume keywords against job descriptions."""

    def match(self, resume_text, job_description):
        """Match resume text against a job description."""
        if not resume_text or not job_description:
            return {
                'matched_keywords': [],
                'missing_keywords': [],
                'match_percentage': 0,
                'suggestions': []
            }

        # Extract keywords from job description
        job_keywords = self._extract_job_keywords(job_description)

        # Extract keywords from resume
        resume_text_lower = resume_text.lower()

        # Match keywords
        matched = []
        missing = []

        for keyword in job_keywords:
            if keyword.lower() in resume_text_lower:
                matched.append(keyword)
            else:
                missing.append(keyword)

        # Calculate match percentage
        total_keywords = len(job_keywords)
        match_percentage = (len(matched) / total_keywords * 100) if total_keywords > 0 else 0

        # Generate suggestions
        suggestions = self._generate_suggestions(missing)

        return {
            'matched_keywords': matched,
            'missing_keywords': missing,
            'match_percentage': round(match_percentage, 1),
            'suggestions': suggestions
        }

    def _extract_job_keywords(self, job_description):
        """Extract important keywords from a job description."""
        text = job_description.lower()

        # Remove common stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'are', 'was', 'were', 'be',
            'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
            'would', 'should', 'could', 'can', 'may', 'might', 'must', 'shall',
            'this', 'that', 'these', 'those', 'it', 'its', 'we', 'you', 'they',
            'he', 'she', 'them', 'their', 'our', 'your', 'my', 'his', 'her',
            'not', 'no', 'yes', 'so', 'if', 'then', 'than', 'too', 'very',
            'just', 'about', 'into', 'over', 'under', 'again', 'further',
            'once', 'here', 'there', 'all', 'any', 'both', 'each', 'few',
            'more', 'most', 'other', 'some', 'such', 'only', 'own', 'same',
            's', 't', 'don', 'now', 'during', 'before', 'after', 'above',
            'below', 'up', 'down', 'out', 'off', 'because', 'until', 'while',
            'per', 'via', 'etc', 'eg', 'ie', 'e.g', 'i.e', 'etc.', 'including',
            'including:', 'and/or', 'etc.', 'etc', 'etc.', 'etc', 'etc.'
        }

        # Extract phrases (2-3 word combinations) and single words
        words = re.findall(r'[a-z][a-z0-9+#.\-]*', text)
        filtered_words = [w for w in words if w not in stop_words and len(w) > 2]

        # Count word frequencies
        word_counts = Counter(filtered_words)

        # Extract common phrases
        phrases = self._extract_phrases(text, stop_words)

        # Combine words and phrases, weighted by frequency
        keywords = []

        # Add high-frequency words (appearing 2+ times)
        for word, count in word_counts.most_common(50):
            if count >= 2:
                keywords.append(word)

        # Add phrases
        keywords.extend(phrases)

        # Remove duplicates while preserving order
        seen = set()
        unique_keywords = []
        for keyword in keywords:
            if keyword not in seen:
                seen.add(keyword)
                unique_keywords.append(keyword)

        return unique_keywords[:30]  # Limit to top 30 keywords

    def _extract_phrases(self, text, stop_words):
        """Extract meaningful phrases from text."""
        phrases = []

        # Common technical phrases
        technical_phrases = [
            'machine learning', 'deep learning', 'data science', 'data analysis',
            'data engineering', 'software development', 'web development',
            'mobile development', 'cloud computing', 'project management',
            'product management', 'business analysis', 'quality assurance',
            'user experience', 'user interface', 'artificial intelligence',
            'natural language processing', 'computer vision', 'big data',
            'data visualization', 'statistical analysis', 'agile methodology',
            'scrum master', 'devops engineer', 'full stack', 'front end',
            'back end', 'test driven development', 'continuous integration',
            'continuous deployment', 'version control', 'database management',
            'system administration', 'network security', 'cyber security',
            'technical support', 'customer success', 'sales management',
            'marketing strategy', 'content creation', 'social media',
            'digital marketing', 'search engine optimization', 'pay per click',
            'supply chain', 'operations management', 'financial analysis',
            'risk management', 'human resources', 'talent acquisition'
        ]

        for phrase in technical_phrases:
            if phrase in text:
                phrases.append(phrase)

        return phrases

    def _generate_suggestions(self, missing_keywords):
        """Generate suggestions for missing keywords."""
        suggestions = []

        if missing_keywords:
            suggestions.append({
                'type': 'keywords',
                'message': 'Add these keywords to your resume to improve job match:',
                'keywords': missing_keywords[:10]
            })

        # Group missing keywords by category
        categories = {
            'technical': ['python', 'java', 'javascript', 'sql', 'aws', 'docker',
                          'kubernetes', 'react', 'angular', 'node', 'api', 'database'],
            'soft': ['leadership', 'communication', 'teamwork', 'problem solving',
                     'analytical', 'collaboration', 'time management'],
            'tools': ['jira', 'git', 'jenkins', 'tableau', 'excel', 'power bi']
        }

        for category, keywords in categories.items():
            missing_in_category = [k for k in missing_keywords if k in keywords]
            if missing_in_category:
                suggestions.append({
                    'type': category,
                    'message': f'Consider highlighting your {category} skills:',
                    'keywords': missing_in_category
                })

        return suggestions