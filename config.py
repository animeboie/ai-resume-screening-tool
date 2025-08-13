"""
Configuration file for the AI Resume Screening Tool
Customize these settings according to your needs
"""

# Application Settings
APP_TITLE = "AI Resume Screening Tool"
APP_ICON = "📄"
VERSION = "1.0.0"

# File Upload Settings
SUPPORTED_FILE_TYPES = ['pdf', 'docx', 'txt']
MAX_FILE_SIZE_MB = 10
MAX_BATCH_SIZE = 50

# Text Processing Settings
MIN_RESUME_WORD_COUNT = 50
MAX_TEXT_LENGTH = 50000

# Scoring Weights (should sum to 1.0)
SCORING_WEIGHTS = {
    'skills_match': 0.40,
    'experience_match': 0.30,
    'education_match': 0.20,
    'keyword_density': 0.10
}

# Match Score Thresholds
MATCH_THRESHOLDS = {
    'high': 70.0,
    'medium': 50.0,
    'low': 30.0
}

# Technical Skills Categories
SKILL_CATEGORIES = {
    'programming_languages': [
        'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php', 'ruby', 
        'go', 'rust', 'kotlin', 'swift', 'scala', 'r', 'matlab', 'perl'
    ],
    'web_technologies': [
        'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 
        'flask', 'spring', 'laravel', 'rails', 'asp.net', 'jquery', 'bootstrap'
    ],
    'databases': [
        'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 
        'oracle', 'sqlite', 'cassandra', 'dynamodb', 'neo4j'
    ],
    'cloud_platforms': [
        'aws', 'azure', 'gcp', 'google cloud', 'amazon web services', 
        'microsoft azure', 'heroku', 'digitalocean', 'linode'
    ],
    'devops_tools': [
        'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab', 'bitbucket',
        'terraform', 'ansible', 'puppet', 'chef', 'vagrant', 'ci/cd', 'devops'
    ],
    'data_science': [
        'machine learning', 'deep learning', 'artificial intelligence', 'tensorflow', 
        'pytorch', 'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'seaborn', 
        'jupyter', 'r studio', 'tableau', 'power bi', 'data analysis', 'statistics'
    ],
    'mobile_development': [
        'android', 'ios', 'react native', 'flutter', 'xamarin', 'ionic', 
        'swift', 'objective-c', 'kotlin', 'java android'
    ],
    'methodologies': [
        'agile', 'scrum', 'kanban', 'waterfall', 'lean', 'devops', 'tdd', 
        'bdd', 'pair programming', 'code review'
    ]
}

# All technical skills (flattened)
ALL_TECHNICAL_SKILLS = []
for category in SKILL_CATEGORIES.values():
    ALL_TECHNICAL_SKILLS.extend(category)

# Education Keywords
EDUCATION_KEYWORDS = {
    'degrees': [
        'bachelor', 'master', 'phd', 'doctorate', 'mba', 'diploma', 'certificate',
        'associate', 'undergraduate', 'graduate', 'postgraduate'
    ],
    'fields': [
        'computer science', 'software engineering', 'information technology', 
        'computer engineering', 'electrical engineering', 'data science', 
        'artificial intelligence', 'machine learning', 'cybersecurity',
        'information systems', 'mathematics', 'statistics', 'physics'
    ]
}

# Experience Patterns (Regular Expressions)
EXPERIENCE_PATTERNS = [
    r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
    r'(\d+)\+?\s*years?\s*in',
    r'experience\s*:?\s*(\d+)\+?\s*years?',
    r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:work|professional)',
    r'(\d+)\+?\s*yrs?\s*(?:of\s*)?experience',
    r'over\s*(\d+)\s*years?',
    r'more than\s*(\d+)\s*years?'
]

# Contact Information Patterns
CONTACT_PATTERNS = {
    'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    'phone': r'(\+?\d{1,3}[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}',
    'linkedin': r'linkedin\.com/in/[\w-]+',
    'github': r'github\.com/[\w-]+',
    'website': r'(?:http[s]?://)?(?:www\.)?[\w.-]+\.[a-z]{2,}'
}

# Stop Words for Text Processing
CUSTOM_STOP_WORDS = {
    'experience', 'work', 'worked', 'working', 'company', 'organization',
    'team', 'project', 'projects', 'responsible', 'duties', 'tasks',
    'skills', 'knowledge', 'familiar', 'proficient', 'expert'
}

# Industry-Specific Keywords
INDUSTRY_KEYWORDS = {
    'software_development': [
        'software development', 'application development', 'web development',
        'full stack', 'frontend', 'backend', 'api development', 'microservices'
    ],
    'data_science': [
        'data analysis', 'data mining', 'predictive modeling', 'statistical analysis',
        'business intelligence', 'data visualization', 'big data', 'analytics'
    ],
    'cybersecurity': [
        'information security', 'network security', 'penetration testing',
        'vulnerability assessment', 'incident response', 'risk management'
    ],
    'project_management': [
        'project management', 'program management', 'stakeholder management',
        'budget management', 'resource planning', 'risk assessment'
    ]
}

# Visualization Settings
CHART_COLORS = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e',
    'success': '#2ca02c',
    'warning': '#d62728',
    'info': '#9467bd'
}

# Advanced Settings
ADVANCED_FEATURES = {
    'enable_ml_models': False,  # Enable when transformer models are available
    'enable_batch_processing': True,
    'enable_real_time_analysis': True,
    'enable_export_features': True,
    'enable_detailed_logging': False
}

# File Paths
DEFAULT_PATHS = {
    'upload_directory': 'uploads',
    'output_directory': 'output',
    'models_directory': 'models',
    'logs_directory': 'logs'
}

# API Settings (for future API integration)
API_SETTINGS = {
    'rate_limit': 100,  # requests per minute
    'timeout': 30,  # seconds
    'max_concurrent_requests': 10
}
