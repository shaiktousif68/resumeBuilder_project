import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT


class ReportGenerator:
    """Generate PDF reports for resume analysis."""

    def generate_pdf(self, report):
        """Generate a PDF report from a Report model."""
        if not report or not report.content:
            return None

        # Create reports directory if it doesn't exist
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reports')
        os.makedirs(reports_dir, exist_ok=True)

        # Generate filename
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        pdf_path = os.path.join(reports_dir, f"report_{report.resume_id}_{timestamp}.pdf")

        # Create PDF document
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=letter,
            rightMargin=0.75 * inch,
            leftMargin=0.75 * inch,
            topMargin=0.75 * inch,
            bottomMargin=0.75 * inch
        )

        # Get styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontSize=24,
            spaceAfter=30,
            textColor=colors.HexColor('#1a237e')
        )
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            spaceAfter=12,
            textColor=colors.HexColor('#1a237e')
        )
        subheading_style = ParagraphStyle(
            'CustomSubheading',
            parent=styles['Heading3'],
            fontSize=13,
            spaceAfter=8,
            textColor=colors.HexColor('#37474f')
        )
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontSize=10,
            leading=14,
            spaceAfter=8
        )
        bullet_style = ParagraphStyle(
            'CustomBullet',
            parent=styles['BodyText'],
            fontSize=10,
            leading=14,
            leftIndent=20,
            spaceAfter=4
        )

        # Build document content
        story = []

        # Title
        story.append(Paragraph(f"Resume Analysis Report", title_style))
        story.append(Paragraph(
            f"Generated on {datetime.utcnow().strftime('%B %d, %Y at %H:%M')}",
            body_style
        ))
        story.append(Spacer(1, 0.25 * inch))

        # ATS Score Section
        ats_data = report.content.get('ats_score', {})
        if ats_data:
            story.append(Paragraph("ATS Compatibility Score", heading_style))

            # Score summary table
            overall_score = ats_data.get('overall_score', 0)
            summary = ats_data.get('summary', {})
            rating = summary.get('rating', 'N/A') if isinstance(summary, dict) else 'N/A'

            score_table_data = [
                ['Overall Score', f"{overall_score:.1f}/100"],
                ['Rating', rating]
            ]

            if isinstance(summary, dict) and summary.get('text'):
                score_table_data.append(['Summary', summary['text']])

            score_table = Table(score_table_data, colWidths=[1.5 * inch, 5.5 * inch])
            score_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8eaf6')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#1a237e')),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c5cae9')),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('PADDING', (0, 0), (-1, -1), 8),
            ]))
            story.append(score_table)
            story.append(Spacer(1, 0.2 * inch))

            # Category scores
            scores = ats_data.get('scores', {})
            if scores:
                story.append(Paragraph("Category Breakdown", subheading_style))

                category_names = {
                    'keywords': 'Keywords',
                    'format': 'Format',
                    'content': 'Content',
                    'grammar': 'Grammar',
                    'sections': 'Sections',
                    'experience': 'Experience',
                    'education': 'Education',
                    'skills': 'Skills'
                }

                category_data = [['Category', 'Score', 'Status']]
                for key, name in category_names.items():
                    score = scores.get(key, 0)
                    status = self._get_score_status(score)
                    category_data.append([name, f"{score:.1f}/100", status])

                category_table = Table(category_data, colWidths=[2 * inch, 1.5 * inch, 3.5 * inch])
                category_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c5cae9')),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('PADDING', (0, 0), (-1, -1), 6),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
                ]))
                story.append(category_table)
                story.append(Spacer(1, 0.2 * inch))

            # Strengths
            strengths = ats_data.get('strengths', [])
            if strengths:
                story.append(Paragraph("Strengths", subheading_style))
                for strength in strengths:
                    story.append(Paragraph(f"• {strength}", bullet_style))
                story.append(Spacer(1, 0.15 * inch))

            # Improvements
            improvements = ats_data.get('improvements', [])
            if improvements:
                story.append(Paragraph("Areas for Improvement", subheading_style))
                for improvement in improvements:
                    message = improvement.get('message', '')
                    priority = improvement.get('priority', 'medium')
                    story.append(Paragraph(
                        f"• [{priority.upper()}] {message}",
                        bullet_style
                    ))
                story.append(Spacer(1, 0.2 * inch))

        # Skills Section
        skills = report.content.get('skills', [])
        if skills:
            story.append(Paragraph("Extracted Skills", heading_style))

            skill_data = [['Skill', 'Category', 'Frequency']]
            for skill in skills[:20]:
                skill_data.append([
                    skill.get('name', ''),
                    skill.get('category', ''),
                    str(skill.get('frequency', 1))
                ])

            skill_table = Table(skill_data, colWidths=[3 * inch, 2 * inch, 2 * inch])
            skill_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c5cae9')),
                ('PADDING', (0, 0), (-1, -1), 6),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
            ]))
            story.append(skill_table)
            story.append(Spacer(1, 0.2 * inch))

        # Grammar Section
        grammar = report.content.get('grammar', {})
        if grammar:
            story.append(Paragraph("Grammar Analysis", heading_style))

            grammar_score = grammar.get('score', 0)
            grammar_summary = grammar.get('summary', '')
            errors = grammar.get('errors', [])

            story.append(Paragraph(f"Grammar Score: {grammar_score}/100", subheading_style))
            story.append(Paragraph(grammar_summary, body_style))

            if errors:
                story.append(Paragraph(f"Found {len(errors)} potential issues:", subheading_style))
                for error in errors[:10]:
                    message = error.get('message', '')
                    severity = error.get('severity', 'low')
                    context = error.get('context', '')
                    story.append(Paragraph(
                        f"• [{severity.upper()}] {message}",
                        bullet_style
                    ))
                    if context:
                        story.append(Paragraph(
                            f"  Context: \"{context}\"",
                            ParagraphStyle(
                                'Context',
                                parent=body_style,
                                fontSize=9,
                                textColor=colors.grey
                            )
                        ))
            story.append(Spacer(1, 0.2 * inch))

        # Suggestions Section
        suggestions = report.content.get('suggestions', [])
        if suggestions:
            story.append(Paragraph("Recommendations", heading_style))

            for suggestion in suggestions:
                title = suggestion.get('title', '')
                priority = suggestion.get('priority', 'medium')
                description = suggestion.get('description', '')
                action_items = suggestion.get('action_items', [])

                story.append(Paragraph(
                    f"[{priority.upper()}] {title}",
                    subheading_style
                ))
                story.append(Paragraph(description, body_style))

                if action_items:
                    for item in action_items[:3]:
                        story.append(Paragraph(f"• {item}", bullet_style))

                story.append(Spacer(1, 0.1 * inch))

        # Interview Questions Section
        interview_questions = report.content.get('interview_questions', [])
        if interview_questions:
            story.append(Paragraph("Suggested Interview Questions", heading_style))

            for i, question in enumerate(interview_questions, 1):
                story.append(Paragraph(
                    f"{i}. {question}",
                    body_style
                ))

        # Footer
        story.append(Spacer(1, 0.5 * inch))
        story.append(Paragraph(
            "Generated by ResumeAI - AI-Powered Resume Analyzer",
            ParagraphStyle(
                'Footer',
                parent=body_style,
                fontSize=8,
                textColor=colors.grey,
                alignment=TA_CENTER
            )
        ))

        # Build PDF
        doc.build(story)

        return pdf_path

    def _get_score_status(self, score):
        """Get status label for a score."""
        if score >= 85:
            return 'Excellent'
        elif score >= 70:
            return 'Good'
        elif score >= 50:
            return 'Fair'
        else:
            return 'Needs Improvement'