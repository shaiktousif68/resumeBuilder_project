class InterviewGenerator:
    """Generate interview questions based on resume content."""

    def generate(self, skills=None, sections=None):
        """Generate interview questions based on resume content."""
        questions = []

        # Generate questions from skills
        if skills:
            questions.extend(self._generate_from_skills(skills))

        # Generate questions from sections
        if sections:
            questions.extend(self._generate_from_sections(sections))

        # Add general questions
        questions.extend(self._generate_general_questions())

        # Remove duplicates while preserving order
        seen = set()
        unique_questions = []
        for question in questions:
            if question not in seen:
                seen.add(question)
                unique_questions.append(question)

        return unique_questions[:20]  # Limit to 20 questions

    def _generate_from_skills(self, skills):
        """Generate questions based on extracted skills."""
        questions = []

        # Get top skills
        top_skills = sorted(skills, key=lambda x: x.get('frequency', 0), reverse=True)[:5]

        for skill in top_skills:
            skill_name = skill.get('name', '')
            if not skill_name:
                continue

            category = skill.get('category', 'technical')

            if category == 'technical':
                questions.extend([
                    f"Can you describe your experience with {skill_name}?",
                    f"What projects have you used {skill_name} in?",
                    f"How would you rate your proficiency in {skill_name} and why?",
                    f"Can you give an example of a challenging problem you solved using {skill_name}?"
                ])
            elif category == 'soft':
                questions.extend([
                    f"Can you provide an example of how you've demonstrated {skill_name} in the workplace?",
                    f"How has {skill_name} helped you in your career?",
                    f"Can you describe a situation where {skill_name} was crucial to your success?"
                ])
            elif category == 'tool':
                questions.extend([
                    f"What is your experience level with {skill_name}?",
                    f"How do you stay updated with the latest features of {skill_name}?",
                    f"Can you describe a project where you used {skill_name} effectively?"
                ])

        return questions

    def _generate_from_sections(self, sections):
        """Generate questions based on resume sections."""
        questions = []

        # Experience questions
        experience = sections.get('experience', {})
        if experience and experience.get('content'):
            questions.extend([
                "Can you walk me through your most recent work experience?",
                "What was your biggest achievement in your last role?",
                "How did you handle a difficult situation at work?",
                "Can you describe your leadership experience?",
                "What was the most challenging project you worked on?"
            ])

        # Education questions
        education = sections.get('education', {})
        if education and education.get('content'):
            questions.extend([
                "How has your education prepared you for this role?",
                "What was your favorite subject and why?",
                "Did you participate in any relevant extracurricular activities?"
            ])

        # Project questions
        projects = sections.get('projects', {})
        if projects and projects.get('content'):
            questions.extend([
                "Can you describe your most impressive project?",
                "What was your role in your key projects?",
                "How did you overcome challenges in your projects?"
            ])

        # Certification questions
        certifications = sections.get('certifications', {})
        if certifications and certifications.get('content'):
            questions.extend([
                "How have your certifications helped your career?",
                "What certifications are you currently pursuing?"
            ])

        return questions

    def _generate_general_questions(self):
        """Generate general interview questions."""
        return [
            "Tell me about yourself and your background.",
            "Why are you interested in this position?",
            "What are your greatest strengths?",
            "What are your areas for improvement?",
            "Where do you see yourself in 5 years?",
            "Why should we hire you?",
            "What is your ideal work environment?",
            "How do you handle stress and pressure?",
            "Describe a time you had to work with a difficult team member.",
            "What are your salary expectations?",
            "Do you have any questions for us?"
        ]