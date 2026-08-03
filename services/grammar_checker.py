import re


class GrammarChecker:
    """Check grammar and spelling in resume text."""

    def check(self, text):
        """Check text for grammar and spelling issues."""
        if not text:
            return {
                'errors': [],
                'total_checks': 0,
                'score': 100,
                'summary': 'No text to check.'
            }

        errors = []
        total_checks = 0

        # Run various checks
        errors.extend(self._check_spacing(text))
        errors.extend(self._check_capitalization(text))
        errors.extend(self._check_common_mistakes(text))
        errors.extend(self._check_repeated_words(text))
        errors.extend(self._check_punctuation(text))
        errors.extend(self._check_tense_consistency(text))

        total_checks = len(text.split())

        # Calculate score
        error_rate = len(errors) / total_checks if total_checks > 0 else 0
        if error_rate == 0:
            score = 100
        elif error_rate < 0.01:
            score = 95
        elif error_rate < 0.02:
            score = 90
        elif error_rate < 0.05:
            score = 80
        elif error_rate < 0.10:
            score = 70
        elif error_rate < 0.20:
            score = 55
        else:
            score = 40

        return {
            'errors': errors,
            'total_checks': total_checks,
            'score': score,
            'summary': self._generate_summary(errors, score)
        }

    def _check_spacing(self, text):
        """Check for spacing issues."""
        errors = []

        # Missing space after punctuation
        matches = re.finditer(r'([.,!?;:])(?=[A-Za-z])', text)
        for match in matches:
            errors.append({
                'type': 'spacing',
                'severity': 'medium',
                'message': f'Missing space after "{match.group(1)}"',
                'context': self._get_context(text, match.start()),
                'suggestion': f'Add a space after "{match.group(1)}"'
            })

        # Multiple spaces
        matches = re.finditer(r' {2,}', text)
        for match in matches:
            errors.append({
                'type': 'spacing',
                'severity': 'low',
                'message': 'Multiple consecutive spaces',
                'context': self._get_context(text, match.start()),
                'suggestion': 'Replace multiple spaces with a single space'
            })

        return errors

    def _check_capitalization(self, text):
        """Check for capitalization issues."""
        errors = []

        # Check for lowercase at start of sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        for sentence in sentences:
            if sentence and sentence[0].islower():
                errors.append({
                    'type': 'capitalization',
                    'severity': 'medium',
                    'message': 'Sentence should start with a capital letter',
                    'context': sentence[:80],
                    'suggestion': f'Capitalize the first letter: "{sentence[0].upper()}{sentence[1:]}"'
                })

        # Check for common proper nouns that should be capitalized
        proper_nouns = ['python', 'javascript', 'java', 'sql', 'html', 'css',
                        'react', 'angular', 'node.js', 'aws', 'docker', 'kubernetes',
                        'git', 'github', 'linkedin', 'microsoft', 'google', 'amazon']
        for noun in proper_nouns:
            pattern = r'(?<![A-Za-z])' + re.escape(noun) + r'(?![A-Za-z])'
            matches = re.finditer(pattern, text)
            for match in matches:
                errors.append({
                    'type': 'capitalization',
                    'severity': 'low',
                    'message': f'"{noun}" should be capitalized',
                    'context': self._get_context(text, match.start()),
                    'suggestion': f'Use "{noun.capitalize()}" instead of "{noun}"'
                })

        return errors

    def _check_common_mistakes(self, text):
        """Check for common grammar mistakes."""
        errors = []

        common_mistakes = [
            (r'\bteh\b', 'the', 'Typo: "teh" should be "the"'),
            (r'\brecieve\b', 'receive', 'Typo: "recieve" should be "receive"'),
            (r'\bseperate\b', 'separate', 'Typo: "seperate" should be "separate"'),
            (r'\boccured\b', 'occurred', 'Typo: "occured" should be "occurred"'),
            (r'\bdefinately\b', 'definitely', 'Typo: "definately" should be "definitely"'),
            (r'\bwich\b', 'which', 'Typo: "wich" should be "which"'),
            (r'\bthier\b', 'their', 'Typo: "thier" should be "their"'),
            (r'\bwierd\b', 'weird', 'Typo: "wierd" should be "weird"'),
            (r'\bacheive\b', 'achieve', 'Typo: "acheive" should be "achieve"'),
            (r'\bneccessary\b', 'necessary', 'Typo: "neccessary" should be "necessary"'),
            (r'\bresponsable\b', 'responsible', 'Typo: "responsable" should be "responsible"'),
            (r'\bdevelopement\b', 'development', 'Typo: "developement" should be "development"'),
            (r'\bmanagment\b', 'management', 'Typo: "managment" should be "management"'),
            (r'\bexperiance\b', 'experience', 'Typo: "experiance" should be "experience"'),
            (r'\bproffesional\b', 'professional', 'Typo: "proffesional" should be "professional"'),
            (r'\bcomunication\b', 'communication', 'Typo: "comunication" should be "communication"'),
            (r'\btecnical\b', 'technical', 'Typo: "tecnical" should be "technical"'),
            (r'\bknowlege\b', 'knowledge', 'Typo: "knowlege" should be "knowledge"'),
            (r'\bsuccesful\b', 'successful', 'Typo: "succesful" should be "successful"')
        ]

        for pattern, correction, message in common_mistakes:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                errors.append({
                    'type': 'spelling',
                    'severity': 'high',
                    'message': message,
                    'context': self._get_context(text, match.start()),
                    'suggestion': f'Replace with "{correction}"'
                })

        return errors

    def _check_repeated_words(self, text):
        """Check for repeated words."""
        errors = []

        # Check for consecutive repeated words
        matches = re.finditer(r'\b(\w+)\s+\1\b', text, re.IGNORECASE)
        for match in matches:
            errors.append({
                'type': 'repetition',
                'severity': 'medium',
                'message': f'Repeated word: "{match.group(1)}"',
                'context': self._get_context(text, match.start()),
                'suggestion': f'Remove the duplicate "{match.group(1)}"'
            })

        return errors

    def _check_punctuation(self, text):
        """Check for punctuation issues."""
        errors = []

        # Check for missing periods at end of sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        for sentence in sentences:
            if sentence and len(sentence) > 20 and not sentence.rstrip().endswith(('.', '!', '?', ':', ';', ',')):
                # Skip if it's a header or list item
                if not sentence.strip().isupper() and not sentence.strip().startswith(('•', '-', '*', '·')):
                    errors.append({
                        'type': 'punctuation',
                        'severity': 'low',
                        'message': 'Sentence may be missing ending punctuation',
                        'context': sentence[:80],
                        'suggestion': 'Add a period at the end of the sentence'
                    })

        # Check for double punctuation
        matches = re.finditer(r'[.,!?;:]{2,}', text)
        for match in matches:
            errors.append({
                'type': 'punctuation',
                'severity': 'medium',
                'message': f'Double punctuation: "{match.group(0)}"',
                'context': self._get_context(text, match.start()),
                'suggestion': 'Use single punctuation marks'
            })

        return errors

    def _check_tense_consistency(self, text):
        """Check for tense consistency in experience descriptions."""
        errors = []

        # Check for mixed past/present tense in experience section
        past_tense_verbs = ['developed', 'managed', 'created', 'implemented', 'led',
                            'designed', 'achieved', 'improved', 'built', 'launched']
        present_tense_verbs = ['develop', 'manage', 'create', 'implement', 'lead',
                               'design', 'achieve', 'improve', 'build', 'launch']

        lines = text.split('\n')
        for line in lines:
            has_past = any(verb in line.lower() for verb in past_tense_verbs)
            has_present = any(verb in line.lower() for verb in present_tense_verbs)

            if has_past and has_present:
                errors.append({
                    'type': 'tense',
                    'severity': 'low',
                    'message': 'Mixed verb tenses detected',
                    'context': line[:80],
                    'suggestion': 'Use consistent verb tense throughout your experience descriptions'
                })
                break  # Only report once per line

        return errors

    def _get_context(self, text, position, width=60):
        """Get surrounding context for an error."""
        start = max(0, position - width // 2)
        end = min(len(text), position + width // 2)
        context = text[start:end].strip()
        if start > 0:
            context = '...' + context
        if end < len(text):
            context = context + '...'
        return context

    def _generate_summary(self, errors, score):
        """Generate a summary of grammar check results."""
        if not errors:
            return 'No grammar or spelling issues detected. Your resume is well-written!'

        error_count = len(errors)
        high_priority = sum(1 for e in errors if e['severity'] == 'high')
        medium_priority = sum(1 for e in errors if e['severity'] == 'medium')

        summary = f"Found {error_count} potential issue{'s' if error_count != 1 else ''}"
        if high_priority:
            summary += f", including {high_priority} high-priority"
        if medium_priority:
            summary += f" and {medium_priority} medium-priority"
        summary += f". Grammar score: {score}/100."

        return summary