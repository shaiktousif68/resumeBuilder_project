-- ResumeAI Seed Data
-- Sample data for development and testing
-- Note: Users should be created through the application registration
-- to ensure proper password hashing. This file seeds reference data only.

-- Sample job descriptions for keyword matching
INSERT INTO job_descriptions (user_id, title, company, description, location, employment_type, experience_level)
VALUES (
    1,
    'Senior Software Engineer',
    'TechCorp Inc.',
    'We are looking for a Senior Software Engineer with experience in Python, JavaScript, and cloud computing. The ideal candidate will have strong skills in AWS, Docker, and Kubernetes. Experience with React and Node.js is preferred. Must have excellent communication and leadership skills. 5+ years of experience required.',
    'San Francisco, CA',
    'full-time',
    'senior'
);

INSERT INTO job_descriptions (user_id, title, company, description, location, employment_type, experience_level)
VALUES (
    1,
    'Data Scientist',
    'DataWorks LLC',
    'Seeking a Data Scientist with expertise in machine learning, deep learning, and statistical analysis. Must be proficient in Python, TensorFlow, and PyTorch. Experience with data visualization using Tableau or Power BI is a plus. Strong analytical and problem-solving skills required.',
    'New York, NY',
    'full-time',
    'mid'
);

INSERT INTO job_descriptions (user_id, title, company, description, location, employment_type, experience_level)
VALUES (
    1,
    'DevOps Engineer',
    'CloudSolutions',
    'Looking for a DevOps Engineer with experience in CI/CD pipelines, containerization, and infrastructure as code. Must have strong knowledge of Docker, Kubernetes, Terraform, and Jenkins. Experience with AWS or Azure required. Excellent teamwork and communication skills essential.',
    'Remote',
    'full-time',
    'mid'
);

-- Sample ATS keywords reference data
INSERT INTO job_descriptions (user_id, title, company, description, location, employment_type, experience_level)
VALUES (
    1,
    'Full Stack Developer',
    'WebInnovate',
    'Full Stack Developer needed with experience in React, Node.js, and database management. Must be proficient in JavaScript, TypeScript, and SQL. Experience with MongoDB and PostgreSQL preferred. Knowledge of REST APIs and GraphQL required. Strong problem-solving and collaboration skills.',
    'Austin, TX',
    'full-time',
    'entry'
);