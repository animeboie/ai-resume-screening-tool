import os
import re
from typing import List, Dict
from collections import Counter

class BasicResumeAnalyzer:
    """
    A basic resume analyzer that works without external ML libraries
    """
    
    def __init__(self):
        # Common technical skills keywords
        self.technical_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git',
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
            'data analysis', 'pandas', 'numpy', 'matplotlib', 'tableau', 'power bi',
            'agile', 'scrum', 'devops', 'ci/cd', 'rest api', 'microservices'
        ]
        
        # Education keywords
        self.education_keywords = [
            'bachelor', 'master', 'phd', 'doctorate', 'diploma', 'certificate',
            'computer science', 'engineering', 'information technology', 'software',
            'data science', 'artificial intelligence', 'machine learning', 'mba'
        ]
        
        # Experience indicators
        self.experience_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)\+?\s*years?\s*in',
            r'experience\s*:?\s*(\d+)\+?\s*years?',
            r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:work|professional)'
        ]
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text"""
        if not text:
            return ""
        
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep important ones
        text = re.sub(r'[^\w\s\+\#\-\.]', ' ', text)
        # Convert to lowercase
        text = text.lower()
        return text.strip()
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract technical skills from resume text"""
        text_lower = self.preprocess_text(text)
        found_skills = []
        
        for skill in self.technical_skills:
            if skill in text_lower:
                found_skills.append(skill)
        
        return list(set(found_skills))
    
    def extract_experience_years(self, text: str) -> int:
        """Extract years of experience from resume"""
        text_lower = self.preprocess_text(text)
        max_experience = 0
        
        for pattern in self.experience_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                try:
                    years = int(match)
                    max_experience = max(max_experience, years)
                except:
                    continue
        
        return max_experience
    
    def extract_education(self, text: str) -> List[str]:
        """Extract education information"""
        text_lower = self.preprocess_text(text)
        found_education = []
        
        for edu in self.education_keywords:
            if edu in text_lower:
                found_education.append(edu)
        
        return list(set(found_education))
    
    def extract_contact_info(self, text: str) -> Dict[str, str]:
        """Extract contact information"""
        contact_info = {
            'email': '',
            'phone': '',
            'linkedin': ''
        }
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact_info['email'] = emails[0]
        
        # Phone pattern
        phone_pattern = r'(\+?\d{1,3}[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}'
        phones = re.findall(phone_pattern, text)
        if phones:
            contact_info['phone'] = ''.join(phones[0]) if isinstance(phones[0], tuple) else phones[0]
        
        # LinkedIn pattern
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedins = re.findall(linkedin_pattern, text.lower())
        if linkedins:
            contact_info['linkedin'] = linkedins[0]
        
        return contact_info
    
    def calculate_keyword_density(self, text: str, keywords: List[str]) -> Dict[str, float]:
        """Calculate keyword density for given keywords"""
        text_lower = self.preprocess_text(text)
        word_count = len(text_lower.split())
        
        if word_count == 0:
            return {}
        
        keyword_counts = {}
        for keyword in keywords:
            count = text_lower.count(keyword.lower())
            density = (count / word_count) * 100
            if count > 0:
                keyword_counts[keyword] = density
        
        return keyword_counts
    
    def calculate_match_score(self, resume_text: str, job_description: str) -> float:
        """Calculate a basic match score between resume and job description"""
        if not resume_text or not job_description:
            return 0.0
        
        resume_words = set(self.preprocess_text(resume_text).split())
        job_words = set(self.preprocess_text(job_description).split())
        
        # Remove common stop words
        stop_words = {'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        resume_words -= stop_words
        job_words -= stop_words
        
        if not job_words:
            return 0.0
        
        # Calculate intersection
        common_words = resume_words.intersection(job_words)
        match_score = (len(common_words) / len(job_words)) * 100
        
        return min(match_score, 100.0)
    
    def analyze_resume(self, resume_text: str, job_description: str = "") -> Dict:
        """Comprehensive resume analysis"""
        if not resume_text:
            return {}
        
        # Basic metrics
        words = resume_text.split()
        word_count = len(words)
        char_count = len(resume_text)
        
        # Extract information
        skills = self.extract_skills(resume_text)
        experience_years = self.extract_experience_years(resume_text)
        education = self.extract_education(resume_text)
        contact_info = self.extract_contact_info(resume_text)
        
        # Calculate match score if job description provided
        match_score = 0.0
        if job_description:
            match_score = self.calculate_match_score(resume_text, job_description)
        
        analysis = {
            'word_count': word_count,
            'char_count': char_count,
            'skills': skills,
            'skills_count': len(skills),
            'experience_years': experience_years,
            'education': education,
            'education_count': len(education),
            'contact_info': contact_info,
            'match_score': match_score,
            'has_email': bool(contact_info['email']),
            'has_phone': bool(contact_info['phone']),
            'has_linkedin': bool(contact_info['linkedin'])
        }
        
        return analysis

def demonstrate_resume_analyzer():
    """Demonstrate the basic resume analyzer functionality"""
    print("=== AI Resume Screening Tool - Basic Version ===\n")
    
    # Sample resume text
    sample_resume = """
    John Doe
    Software Engineer
    Email: john.doe@email.com
    Phone: (555) 123-4567
    LinkedIn: linkedin.com/in/johndoe
    
    EXPERIENCE:
    Senior Software Engineer at Tech Corp (2020-2024) - 4 years of experience
    - Developed web applications using Python, Django, and React
    - Implemented machine learning models using scikit-learn and TensorFlow
    - Worked with AWS cloud services and Docker containers
    - Led agile development teams using Scrum methodology
    
    Junior Developer at StartupCo (2018-2020) - 2 years
    - Built REST APIs using Node.js and Express
    - Database management with PostgreSQL and MongoDB
    - Version control with Git and continuous integration with Jenkins
    
    EDUCATION:
    Master of Science in Computer Science, MIT (2018)
    Bachelor of Engineering in Information Technology, State University (2016)
    
    SKILLS:
    Programming Languages: Python, JavaScript, Java, C++
    Web Technologies: HTML, CSS, React, Angular, Vue.js
    Databases: SQL, MySQL, PostgreSQL, MongoDB
    Cloud & DevOps: AWS, Docker, Kubernetes, Jenkins
    Data Science: Machine Learning, Deep Learning, Pandas, NumPy
    """
    
    # Sample job description
    job_description = """
    Senior Python Developer Position
    
    We are looking for an experienced Python developer with:
    - 3+ years of Python development experience
    - Experience with Django or Flask frameworks
    - Knowledge of machine learning and data science
    - Cloud experience with AWS
    - Database skills with PostgreSQL
    - Agile/Scrum experience
    - Strong problem-solving skills
    """
    
    # Initialize analyzer
    analyzer = BasicResumeAnalyzer()
    
    # Analyze the resume
    print("Analyzing sample resume...\n")
    analysis = analyzer.analyze_resume(sample_resume, job_description)
    
    # Display results
    print("=== ANALYSIS RESULTS ===")
    print(f"Word Count: {analysis['word_count']}")
    print(f"Character Count: {analysis['char_count']}")
    print(f"Experience Years: {analysis['experience_years']}")
    print(f"Job Match Score: {analysis['match_score']:.1f}%")
    print()
    
    print("=== CONTACT INFORMATION ===")
    print(f"Email: {analysis['contact_info']['email']}")
    print(f"Phone: {analysis['contact_info']['phone']}")
    print(f"LinkedIn: {analysis['contact_info']['linkedin']}")
    print()
    
    print("=== TECHNICAL SKILLS FOUND ===")
    for i, skill in enumerate(analysis['skills'], 1):
        print(f"{i}. {skill}")
    print(f"\nTotal Skills: {analysis['skills_count']}")
    print()
    
    print("=== EDUCATION BACKGROUND ===")
    for i, edu in enumerate(analysis['education'], 1):
        print(f"{i}. {edu}")
    print(f"\nTotal Education Items: {analysis['education_count']}")
    print()
    
    print("=== RECOMMENDATION ===")
    if analysis['match_score'] >= 70:
        print("🟢 HIGH MATCH - Strong candidate for the position")
    elif analysis['match_score'] >= 50:
        print("🟡 MEDIUM MATCH - Good candidate, consider for interview")
    else:
        print("🔴 LOW MATCH - May not be the best fit for this position")
    
    print(f"\nMatch Score: {analysis['match_score']:.1f}%")
    print(f"Experience: {analysis['experience_years']} years")
    print(f"Skills Found: {analysis['skills_count']}")

if __name__ == "__main__":
    demonstrate_resume_analyzer()
