class SuggestionGenerator:
    """Generate actionable suggestions for resume improvement."""

    def generate(self, ats_result=None, sections=None, skills=None, grammar_results=None):
        """Generate comprehensive improvement suggestions."""
        suggestions = []

        # Generate suggestions from ATS results
        if ats_result:
            suggestions.extend(self._generate_from_ats(ats_result))

        # Generate suggestions from sections
        if sections:
            suggestions.extend(self._generate_from_sections(sections))

        # Generate suggestions from skills
        if skills:
            suggestions.extend(self._generate_from_skills(skills))

        # Generate suggestions from grammar
        if grammar_results:
            suggestions.extend(self._generate_from_grammar(grammar_results))

        # Sort by priority
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        suggestions.sort(key=lambda x: priority_order.get(x.get('priority', 'low'), 2))

        return suggestions

    def _generate_from_ats(self, ats_result):
        """Generate suggestions based on ATS scores."""
        suggestions = []
        scores = ats_result.get('scores', {})
        improvements = ats_result.get('improvements', [])

        # Add suggestions from ATS improvements
        for improvement in improvements:
            suggestions.append({
                'category': improvement.get('category', 'general'),
                'priority': improvement.get('priority', 'medium'),
                'title': improvement.get('message', 'Improve your resume'),
                'description': self._get_description(improvement.get('category')),
                'action_items': self._get_action_items(improvement.get('category'), improvement.get('details', []))
            })

        return suggestions

    def _generate_from_sections(self, sections):
        """Generate suggestions based on detected sections."""
        suggestions = []

        required_sections = ['summary', 'experience', 'education', 'skills']
        optional_sections = ['projects', 'certifications', 'awards', 'languages']

        # Check required sections
        for section in required_sections:
            if section not in sections or not sections[section].get('content'):
                suggestions.append({
                    'category': 'sections',
                    'priority': 'high',
                    'title': f'Add a {section.replace("_", " ")} section',
                    'description': f'Your resume is missing the {section.replace("_", " ")} section, which is important for ATS systems.',
                    'action_items': [
                        f'Create a {section.replace("_", " ")} section',
                        f'Include relevant {section.replace("_", " ")} details',
                        'Use clear section headers'
                    ]
                })
            elif sections[section].get('word_count', 0) < 50:
                suggestions.append({
                    'category': 'sections',
                    'priority': 'medium',
                    'title': f'Expand your {section.replace("_", " ")} section',
                    'description': f'Your {section.replace("_", " ")} section is quite brief. Consider adding more detail.',
                    'action_items': [
                        f'Add more details to your {section.replace("_", " ")} section',
                        'Include specific examples and achievements',
                        'Quantify your accomplishments where possible'
                    ]
                })

        # Check optional sections
        for section in optional_sections:
            if section not in sections or not sections[section].get('content'):
                suggestions.append({
                    'category': 'sections',
                    'priority': 'low',
                    'title': f'Consider adding a {section.replace("_", " ")} section',
                    'description': f'Adding a {section.replace("_", " ")} section can strengthen your resume.',
                    'action_items': [
                        f'Add a {section.replace("_", " ")} section if relevant',
                        'Include your most impressive items',
                        'Keep it concise and relevant'
                    ]
                })

        return suggestions

    def _generate_from_skills(self, skills):
        """Generate suggestions based on extracted skills."""
        suggestions = []

        if not skills:
            suggestions.append({
                'category': 'skills',
                'priority': 'high',
                'title': 'Add a skills section',
                'description': 'No skills were detected in your resume. A dedicated skills section is crucial for ATS systems.',
                'action_items': [
                    'Create a dedicated skills section',
                    'List your technical skills',
                    'Include proficiency levels'
                ]
            })
            return suggestions

        # Check skill count
        if len(skills) < 5:
            suggestions.append({
                'category': 'skills',
                'priority': 'high',
                'title': 'Add more skills to your resume',
                'description': f'Only {len(skills)} skills were detected. Recruiters and ATS systems look for a comprehensive skills list.',
                'action_items': [
                    'List all relevant technical skills',
                    'Include soft skills',
                    'Add tools and technologies you use'
                ]
            })

        # Check for proficiency levels
        with_proficiency = sum(1 for s in skills if s.get('proficiency'))
        if len(skills) >= 5 and with_proficiency < 3:
            suggestions.append({
                'category': 'skills',
                'priority': 'medium',
                'title': 'Add proficiency levels to your skills',
                'description': 'Indicating proficiency levels helps recruiters understand your skill depth.',
                'action_items': [
                    'Add proficiency levels (beginner, intermediate, advanced, expert)',
                    'Be honest about your skill levels',
                    'Highlight your strongest skills'
                ]
            })

        # Check for highlighted skills
        highlighted = sum(1 for s in skills if s.get('is_highlighted'))
        if highlighted < 3:
            suggestions.append({
                'category': 'skills',
                'priority': 'low',
                'title': 'Highlight your key skills',
                'description': 'Emphasize your most important skills by mentioning them multiple times or in context.',
                'action_items': [
                    'Mention key skills in your summary',
                    'Include skills in your experience descriptions',
                    'Create a "Core Competencies" section'
                ]
            })

        return suggestions

    def _generate_from_grammar(self, grammar_results):
        """Generate suggestions based on grammar check results."""
        suggestions = []
        errors = grammar_results.get('errors', [])
        score = grammar_results.get('score', 100)

        if score < 80:
            suggestions.append({
                'category': 'grammar',
                'priority': 'high',
                'title': 'Fix grammar and spelling errors',
                'description': f'Your resume has a grammar score of {score}/100. Grammar errors can hurt your credibility.',
                'action_items': [
                    f'Review and fix {len(errors)} potential errors',
                    'Use a grammar checking tool',
                    'Have someone else review your resume'
                ]
            })

        # Check for specific error types
        error_types = {}
        for error in errors:
            error_type = error.get('type', 'other')
            if error_type not in error_types:
                error_types[error_type] = 0
            error_types[error_type] += 1

        if error_types.get('spelling', 0) > 0:
            suggestions.append({
                'category': 'grammar',
                'priority': 'high',
                'title': 'Fix spelling errors',
                'description': f'Found {error_types["spelling"]} spelling errors in your resume.',
                'action_items': [
                    'Run spell check on your resume',
                    'Review technical terms for correct spelling',
                    'Double-check company and product names'
                ]
            })

        if error_types.get('capitalization', 0) > 0:
            suggestions.append({
                'category': 'grammar',
                'priority': 'medium',
                'title': 'Fix capitalization issues',
                'description': f'Found {error_types["capitalization"]} capitalization issues.',
                'action_items': [
                    'Capitalize proper nouns and technology names',
                    'Ensure sentences start with capital letters',
                    'Be consistent with capitalization'
                ]
            })

        return suggestions

    def _get_description(self, category):
        """Get a description for a suggestion category."""
        descriptions = {
            'keywords': 'Improve keyword usage to increase ATS visibility.',
            'format': 'Improve formatting to make your resume more ATS-friendly.',
            'content': 'Enhance content quality to better showcase your experience.',
            'grammar': 'Fix grammar issues to present a professional image.',
            'sections': 'Add or improve sections to create a complete resume.',
            'experience': 'Strengthen your experience section with achievements.',
            'education': 'Add more educational details and certifications.',
            'skills': 'Improve your skills presentation.'
        }
        return descriptions.get(category, 'Improve this aspect of your resume.')

    def _get_action_items(self, category, details=None):
        """Get action items for a suggestion category."""
        action_items = {
            'keywords': [
                'Add industry-standard keywords',
                'Include keywords from job descriptions',
                'Use relevant technical terms'
            ],
            'format': [
                'Use a clean, professional layout',
                'Add clear section headers',
                'Use bullet points for readability'
            ],
            'content': [
                'Add action verbs to descriptions',
                'Include quantifiable achievements',
                'Show impact with metrics'
            ],
            'grammar': [
                'Proofread your resume carefully',
                'Use grammar checking tools',
                'Get feedback from others'
            ],
            'sections': [
                'Add missing sections',
                'Organize content logically',
                'Use consistent formatting'
            ],
            'experience': [
                'Detail your responsibilities',
                'Highlight key achievements',
                'Show career progression'
            ],
            'education': [
                'List your degrees and institutions',
                'Add relevant coursework',
                'Include certifications'
            ],
            'skills': [
                'Create a comprehensive skills list',
                'Add proficiency levels',
                'Highlight key skills'
            ]
        }

        items = action_items.get(category, ['Review and improve this section.'])
        if details:
            items.extend(details[:3])
        return items