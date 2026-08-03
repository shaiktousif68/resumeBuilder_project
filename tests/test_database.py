import os
import sys
import unittest

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.user import User
from models.resume import Resume
from models.skill import Skill
from models.ats_score import ATSScore
from models.report import Report
from models.job_description import JobDescription


class TestDatabaseModels(unittest.TestCase):
    """Test cases for database models."""

    def setUp(self):
        """Set up test database."""
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        """Clean up test database."""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_create_user(self):
        """Test user creation."""
        user = User(
            username='testuser',
            email='test@example.com',
            full_name='Test User'
        )
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        self.assertIsNotNone(user.id)
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('TestPass123'))
        self.assertFalse(user.check_password('WrongPass'))

    def test_user_unique_constraints(self):
        """Test unique constraints on user."""
        user1 = User(username='testuser', email='test@example.com')
        user1.set_password('TestPass123')
        db.session.add(user1)
        db.session.commit()

        user2 = User(username='testuser', email='other@example.com')
        user2.set_password('TestPass123')
        db.session.add(user2)
        with self.assertRaises(Exception):
            db.session.commit()

        db.session.rollback()

    def test_create_resume(self):
        """Test resume creation."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test_resume.pdf',
            original_filename='My Resume.pdf',
            file_type='pdf',
            file_size=1024,
            file_path='/uploads/pdf/test_resume.pdf',
            parsed_text='Sample resume text',
            word_count=3,
            status='parsed'
        )
        db.session.add(resume)
        db.session.commit()

        self.assertIsNotNone(resume.id)
        self.assertEqual(resume.original_filename, 'My Resume.pdf')
        self.assertEqual(resume.status, 'parsed')

    def test_resume_user_relationship(self):
        """Test resume-user relationship."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf'
        )
        db.session.add(resume)
        db.session.commit()

        self.assertEqual(user.resumes.count(), 1)
        self.assertEqual(resume.user, user)

    def test_create_skill(self):
        """Test skill creation."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf'
        )
        db.session.add(resume)
        db.session.commit()

        skill = Skill(
            user_id=user.id,
            resume_id=resume.id,
            name='Python',
            category='technical',
            frequency=3,
            is_highlighted=True
        )
        db.session.add(skill)
        db.session.commit()

        self.assertIsNotNone(skill.id)
        self.assertEqual(skill.name, 'Python')
        self.assertEqual(skill.category, 'technical')

    def test_create_ats_score(self):
        """Test ATS score creation."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf'
        )
        db.session.add(resume)
        db.session.commit()

        ats_score = ATSScore(
            resume_id=resume.id,
            user_id=user.id,
            overall_score=85.5,
            keyword_score=90.0,
            format_score=80.0,
            content_score=85.0,
            grammar_score=95.0,
            section_score=75.0,
            experience_score=80.0,
            education_score=90.0,
            skills_score=88.0,
            strengths=['Strong keywords'],
            improvements=['Add more skills']
        )
        db.session.add(ats_score)
        db.session.commit()

        self.assertIsNotNone(ats_score.id)
        self.assertEqual(ats_score.overall_score, 85.5)
        self.assertEqual(len(ats_score.strengths), 1)

    def test_create_report(self):
        """Test report creation."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf'
        )
        db.session.add(resume)
        db.session.commit()

        report = Report(
            user_id=user.id,
            resume_id=resume.id,
            title='Test Report',
            report_type='full',
            content={'test': 'data'},
            summary='Test summary'
        )
        db.session.add(report)
        db.session.commit()

        self.assertIsNotNone(report.id)
        self.assertEqual(report.title, 'Test Report')
        self.assertEqual(report.content['test'], 'data')

    def test_create_job_description(self):
        """Test job description creation."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        job = JobDescription(
            user_id=user.id,
            title='Software Engineer',
            company='TechCorp',
            description='Looking for a Python developer with AWS experience.',
            location='Remote',
            employment_type='full-time',
            experience_level='mid'
        )
        db.session.add(job)
        db.session.commit()

        self.assertIsNotNone(job.id)
        self.assertEqual(job.title, 'Software Engineer')
        self.assertEqual(job.company, 'TechCorp')

    def test_cascade_delete_user(self):
        """Test cascade delete of user's data."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf'
        )
        db.session.add(resume)
        db.session.commit()

        skill = Skill(
            user_id=user.id,
            resume_id=resume.id,
            name='Python'
        )
        db.session.add(skill)
        db.session.commit()

        # Delete user
        db.session.delete(user)
        db.session.commit()

        # Check related data is deleted
        self.assertEqual(Resume.query.count(), 0)
        self.assertEqual(Skill.query.count(), 0)

    def test_user_to_dict(self):
        """Test user serialization."""
        user = User(
            username='testuser',
            email='test@example.com',
            full_name='Test User'
        )
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        data = user.to_dict()
        self.assertEqual(data['username'], 'testuser')
        self.assertEqual(data['email'], 'test@example.com')
        self.assertEqual(data['full_name'], 'Test User')
        self.assertIn('created_at', data)

    def test_resume_to_dict(self):
        """Test resume serialization."""
        user = User(username='testuser', email='test@example.com')
        user.set_password('TestPass123')
        db.session.add(user)
        db.session.commit()

        resume = Resume(
            user_id=user.id,
            filename='test.pdf',
            original_filename='test.pdf',
            file_type='pdf',
            file_path='/uploads/pdf/test.pdf',
            word_count=100,
            status='analyzed'
        )
        db.session.add(resume)
        db.session.commit()

        data = resume.to_dict()
        self.assertEqual(data['filename'], 'test.pdf')
        self.assertEqual(data['word_count'], 100)
        self.assertEqual(data['status'], 'analyzed')


if __name__ == '__main__':
    unittest.main()