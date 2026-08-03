# Application constants

# ATS keywords for resume scoring
ATS_KEYWORDS = [
    # Technical skills
    'python', 'java', 'javascript', 'typescript', 'sql', 'html', 'css',
    'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'spring',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins',
    'git', 'github', 'gitlab', 'jira', 'api', 'rest', 'graphql',
    'database', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
    'machine learning', 'deep learning', 'data science', 'data analysis',
    'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn',
    'tableau', 'power bi', 'excel', 'google analytics',
    'agile', 'scrum', 'kanban', 'devops', 'ci/cd', 'microservices',
    'cloud', 'big data', 'hadoop', 'spark', 'kafka', 'airflow',
    'linux', 'unix', 'windows', 'bash', 'powershell', 'shell scripting',
    'networking', 'security', 'cybersecurity', 'encryption', 'firewall',
    'testing', 'unit testing', 'integration testing', 'selenium', 'pytest',
    'mobile', 'android', 'ios', 'swift', 'kotlin', 'flutter', 'react native',
    'frontend', 'backend', 'full stack', 'web development', 'software development',

    # Soft skills
    'leadership', 'communication', 'teamwork', 'collaboration', 'problem solving',
    'analytical', 'critical thinking', 'time management', 'project management',
    'adaptability', 'creativity', 'decision making', 'negotiation', 'mentoring',
    'presentation', 'written communication', 'verbal communication', 'organization',

    # Professional terms
    'experience', 'education', 'skills', 'certification', 'achievement',
    'responsibility', 'accomplishment', 'objective', 'summary', 'reference'
]

# Technical skills list
TECHNICAL_SKILLS = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'Ruby', 'PHP',
    'Swift', 'Kotlin', 'Go', 'Rust', 'Scala', 'R', 'SQL', 'HTML', 'CSS',
    'Node.js', 'React', 'Angular', 'Vue.js', 'Django', 'Flask', 'Spring',
    'Express', 'GraphQL', 'REST API', 'Microservices', 'Docker', 'Kubernetes',
    'AWS', 'Azure', 'GCP', 'Terraform', 'Jenkins', 'Git', 'GitHub', 'GitLab',
    'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Elasticsearch', 'Oracle',
    'Machine Learning', 'Deep Learning', 'Data Science', 'Data Analysis',
    'TensorFlow', 'PyTorch', 'Keras', 'Scikit-learn', 'Pandas', 'NumPy',
    'Matplotlib', 'Seaborn', 'Tableau', 'Power BI', 'Excel', 'Google Analytics',
    'Linux', 'Unix', 'Windows', 'Bash', 'PowerShell', 'Shell Scripting',
    'Networking', 'Security', 'Cybersecurity', 'Encryption', 'Firewall',
    'Testing', 'Selenium', 'Pytest', 'JUnit', 'Agile', 'Scrum', 'Kanban',
    'DevOps', 'CI/CD', 'Big Data', 'Hadoop', 'Spark', 'Kafka', 'Airflow',
    'Android', 'iOS', 'Flutter', 'React Native', 'Frontend', 'Backend',
    'Full Stack', 'Web Development', 'Software Development', 'API Development'
]

# Soft skills list
SOFT_SKILLS = [
    'Leadership', 'Communication', 'Teamwork', 'Collaboration', 'Problem Solving',
    'Analytical', 'Critical Thinking', 'Time Management', 'Project Management',
    'Adaptability', 'Creativity', 'Decision Making', 'Negotiation', 'Mentoring',
    'Presentation', 'Written Communication', 'Verbal Communication', 'Organization',
    'Attention to Detail', 'Multitasking', 'Conflict Resolution', 'Emotional Intelligence',
    'Strategic Planning', 'Customer Service', 'Public Speaking', 'Interpersonal Skills',
    'Flexibility', 'Initiative', 'Reliability', 'Work Ethic', 'Positive Attitude'
]

# Tools and platforms
TOOLS_SKILLS = [
    'Jira', 'Confluence', 'Slack', 'Trello', 'Asana', 'Notion', 'Figma',
    'Adobe Photoshop', 'Adobe Illustrator', 'Sketch', 'InVision', 'Zeplin',
    'VS Code', 'IntelliJ', 'Eclipse', 'PyCharm', 'WebStorm', 'Sublime Text',
    'Postman', 'Insomnia', 'Swagger', 'Docker Desktop', 'Vagrant', 'Ansible',
    'Puppet', 'Chef', 'Grafana', 'Prometheus', 'Datadog', 'New Relic',
    'Splunk', 'Kibana', 'Logstash', 'FileZilla', 'PuTTY', 'Wireshark',
    'Burp Suite', 'Nmap', 'Metasploit', 'Kali Linux', 'VMware', 'VirtualBox',
    'Salesforce', 'HubSpot', 'Marketo', 'Mailchimp', 'WordPress', 'Shopify',
    'Google Workspace', 'Microsoft Office', 'Microsoft Teams', 'Zoom', 'Webex'
]

# Section weights for ATS scoring
SECTION_WEIGHTS = {
    'summary': 0.15,
    'experience': 0.30,
    'education': 0.15,
    'skills': 0.20,
    'projects': 0.10,
    'certifications': 0.05,
    'awards': 0.03,
    'languages': 0.02
}

# File upload settings
ALLOWED_EXTENSIONS = {'pdf', 'docx'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

# Score thresholds
SCORE_THRESHOLDS = {
    'excellent': 85,
    'good': 70,
    'fair': 50,
    'poor': 0
}

# Status labels
SCORE_STATUS = {
    'excellent': 'Excellent',
    'good': 'Good',
    'fair': 'Fair',
    'poor': 'Needs Improvement'
}

# Priority labels
PRIORITY_LABELS = {
    'high': 'High Priority',
    'medium': 'Medium Priority',
    'low': 'Low Priority'
}

# Category labels
CATEGORY_LABELS = {
    'technical': 'Technical',
    'soft': 'Soft Skills',
    'tool': 'Tools & Platforms',
    'language': 'Languages'
}