import streamlit as st
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
import spacy
import PyPDF2
import pdfplumber
from docx import Document
import plotly.express as px
import plotly.graph_objects as go
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns
import re
import os
from typing import List, Dict, Tuple
import io
import base64

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Load spaCy model
@st.cache_resource
def load_spacy_model():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        st.error("Please install the spaCy English model: python -m spacy download en_core_web_sm")
        return None

class ResumeParser:
    def __init__(self):
        self.nlp = load_spacy_model()
        
    def extract_text_from_pdf(self, file) -> str:
        """Extract text from PDF file"""
        try:
            # Try with pdfplumber first (better for complex layouts)
            with pdfplumber.open(file) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() or ""
            if text.strip():
                return text
        except:
            pass
        
        try:
            # Fallback to PyPDF2
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        except:
            return ""
    
    def extract_text_from_docx(self, file) -> str:
        """Extract text from DOCX file"""
        try:
            doc = Document(file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except:
            return ""
    
    def extract_text_from_txt(self, file) -> str:
        """Extract text from TXT file"""
        try:
            return str(file.read(), "utf-8")
        except:
            return ""
    
    def parse_resume(self, file) -> str:
        """Parse resume based on file type"""
        file_type = file.type if hasattr(file, 'type') else file.name.split('.')[-1].lower()
        
        if file_type == "application/pdf" or file.name.endswith('.pdf'):
            return self.extract_text_from_pdf(file)
        elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document" or file.name.endswith('.docx'):
            return self.extract_text_from_docx(file)
        elif file_type == "text/plain" or file.name.endswith('.txt'):
            return self.extract_text_from_txt(file)
        else:
            return ""

class ResumeAnalyzer:
    def __init__(self):
        self.parser = ResumeParser()
        self.nlp = load_spacy_model()
        
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text"""
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep important ones
        text = re.sub(r'[^\w\s\+\#\-\.]', ' ', text)
        # Convert to lowercase
        text = text.lower()
        return text.strip()
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract technical skills from resume text"""
        # Common technical skills (you can expand this list)
        technical_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git',
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
            'data analysis', 'pandas', 'numpy', 'matplotlib', 'tableau', 'power bi',
            'agile', 'scrum', 'devops', 'ci/cd', 'rest api', 'microservices'
        ]
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in technical_skills:
            if skill in text_lower:
                found_skills.append(skill)
        
        return list(set(found_skills))
    
    def extract_experience_years(self, text: str) -> int:
        """Extract years of experience from resume"""
        # Look for patterns like "3 years", "5+ years", etc.
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)\+?\s*years?\s*in',
            r'experience\s*:?\s*(\d+)\+?\s*years?'
        ]
        
        text_lower = text.lower()
        max_experience = 0
        
        for pattern in patterns:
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
        education_keywords = [
            'bachelor', 'master', 'phd', 'doctorate', 'diploma', 'certificate',
            'computer science', 'engineering', 'information technology', 'software',
            'data science', 'artificial intelligence', 'machine learning'
        ]
        
        text_lower = text.lower()
        found_education = []
        
        for edu in education_keywords:
            if edu in text_lower:
                found_education.append(edu)
        
        return list(set(found_education))
    
    def calculate_job_match_score(self, resume_text: str, job_description: str) -> float:
        """Calculate how well a resume matches a job description"""
        # Preprocess both texts
        resume_clean = self.preprocess_text(resume_text)
        job_clean = self.preprocess_text(job_description)
        
        # Use TF-IDF vectorization
        vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
        
        try:
            # Fit on both texts
            all_texts = [resume_clean, job_clean]
            tfidf_matrix = vectorizer.fit_transform(all_texts)
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return similarity * 100  # Convert to percentage
        except:
            return 0.0
    
    def analyze_resume(self, resume_text: str, job_description: str = "") -> Dict:
        """Comprehensive resume analysis"""
        analysis = {
            'text_length': len(resume_text),
            'word_count': len(resume_text.split()),
            'skills': self.extract_skills(resume_text),
            'experience_years': self.extract_experience_years(resume_text),
            'education': self.extract_education(resume_text),
            'match_score': 0.0
        }
        
        if job_description:
            analysis['match_score'] = self.calculate_job_match_score(resume_text, job_description)
        
        return analysis

def main():
    st.set_page_config(
        page_title="AI Resume Screening Tool",
        page_icon="📄",
        layout="wide"
    )
    
    st.title("🤖 AI Resume Screening Tool")
    st.markdown("Upload resumes and job descriptions to get intelligent screening and matching recommendations.")
    
    # Initialize analyzer
    analyzer = ResumeAnalyzer()
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", ["Single Resume Analysis", "Batch Resume Screening", "Job Matching"])
    
    if page == "Single Resume Analysis":
        single_resume_analysis(analyzer)
    elif page == "Batch Resume Screening":
        batch_resume_screening(analyzer)
    elif page == "Job Matching":
        job_matching_analysis(analyzer)

def single_resume_analysis(analyzer):
    st.header("📋 Single Resume Analysis")
    
    # File upload
    uploaded_file = st.file_uploader(
        "Upload a resume",
        type=['pdf', 'docx', 'txt'],
        help="Supported formats: PDF, DOCX, TXT"
    )
    
    if uploaded_file is not None:
        # Parse resume
        with st.spinner("Parsing resume..."):
            resume_text = analyzer.parser.parse_resume(uploaded_file)
        
        if not resume_text.strip():
            st.error("Could not extract text from the uploaded file. Please check the file format.")
            return
        
        # Display extracted text (truncated)
        with st.expander("📄 Extracted Text (Preview)"):
            st.text_area("Resume Text", resume_text[:1000] + "..." if len(resume_text) > 1000 else resume_text, height=200)
        
        # Analyze resume
        analysis = analyzer.analyze_resume(resume_text)
        
        # Display results
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Word Count", analysis['word_count'])
        
        with col2:
            st.metric("Skills Found", len(analysis['skills']))
        
        with col3:
            st.metric("Experience (Years)", analysis['experience_years'])
        
        with col4:
            st.metric("Education Items", len(analysis['education']))
        
        # Skills analysis
        if analysis['skills']:
            st.subheader("🛠️ Technical Skills Found")
            skills_df = pd.DataFrame({
                'Skill': analysis['skills'],
                'Category': ['Technical'] * len(analysis['skills'])
            })
            
            # Create word cloud
            skills_text = ' '.join(analysis['skills'])
            if skills_text:
                wordcloud = WordCloud(width=800, height=400, background_color='white').generate(skills_text)
                
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.imshow(wordcloud, interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig)
            
            # Skills table
            st.dataframe(skills_df, use_container_width=True)
        else:
            st.warning("No technical skills detected. Consider adding more specific skill keywords.")
        
        # Education analysis
        if analysis['education']:
            st.subheader("🎓 Education Background")
            edu_df = pd.DataFrame({
                'Education Item': analysis['education'],
                'Type': ['Degree/Certificate'] * len(analysis['education'])
            })
            st.dataframe(edu_df, use_container_width=True)

def batch_resume_screening(analyzer):
    st.header("📊 Batch Resume Screening")
    
    # Multiple file upload
    uploaded_files = st.file_uploader(
        "Upload multiple resumes",
        type=['pdf', 'docx', 'txt'],
        accept_multiple_files=True,
        help="Upload multiple resume files for batch analysis"
    )
    
    if uploaded_files:
        if st.button("🔍 Analyze All Resumes"):
            results = []
            progress_bar = st.progress(0)
            
            for i, file in enumerate(uploaded_files):
                with st.spinner(f"Processing {file.name}..."):
                    # Parse resume
                    resume_text = analyzer.parser.parse_resume(file)
                    
                    if resume_text.strip():
                        # Analyze resume
                        analysis = analyzer.analyze_resume(resume_text)
                        
                        result = {
                            'filename': file.name,
                            'word_count': analysis['word_count'],
                            'skills_count': len(analysis['skills']),
                            'experience_years': analysis['experience_years'],
                            'education_count': len(analysis['education']),
                            'skills': ', '.join(analysis['skills'][:5]),  # First 5 skills
                        }
                        results.append(result)
                    else:
                        st.warning(f"Could not process {file.name}")
                
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            if results:
                # Create results DataFrame
                df = pd.DataFrame(results)
                
                # Display summary statistics
                st.subheader("📈 Summary Statistics")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Resumes", len(df))
                
                with col2:
                    st.metric("Avg Word Count", f"{df['word_count'].mean():.0f}")
                
                with col3:
                    st.metric("Avg Experience", f"{df['experience_years'].mean():.1f} years")
                
                # Visualizations
                st.subheader("📊 Analytics Dashboard")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Experience distribution
                    fig_exp = px.histogram(df, x='experience_years', title='Experience Distribution',
                                         labels={'experience_years': 'Years of Experience', 'count': 'Number of Candidates'})
                    st.plotly_chart(fig_exp, use_container_width=True)
                
                with col2:
                    # Skills count distribution
                    fig_skills = px.histogram(df, x='skills_count', title='Skills Count Distribution',
                                            labels={'skills_count': 'Number of Skills', 'count': 'Number of Candidates'})
                    st.plotly_chart(fig_skills, use_container_width=True)
                
                # Results table
                st.subheader("📋 Detailed Results")
                st.dataframe(df, use_container_width=True)
                
                # Download results
                csv = df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Results as CSV",
                    data=csv,
                    file_name="resume_analysis_results.csv",
                    mime="text/csv"
                )

def job_matching_analysis(analyzer):
    st.header("🎯 Job Matching Analysis")
    
    # Job description input
    st.subheader("📝 Job Description")
    job_description = st.text_area(
        "Enter the job description",
        height=200,
        placeholder="Paste the job description here..."
    )
    
    # Resume upload
    st.subheader("📄 Upload Resumes")
    uploaded_files = st.file_uploader(
        "Upload resumes to match against the job",
        type=['pdf', 'docx', 'txt'],
        accept_multiple_files=True
    )
    
    if job_description and uploaded_files:
        if st.button("🔍 Calculate Match Scores"):
            results = []
            progress_bar = st.progress(0)
            
            for i, file in enumerate(uploaded_files):
                with st.spinner(f"Analyzing {file.name}..."):
                    # Parse resume
                    resume_text = analyzer.parser.parse_resume(file)
                    
                    if resume_text.strip():
                        # Analyze resume with job description
                        analysis = analyzer.analyze_resume(resume_text, job_description)
                        
                        result = {
                            'filename': file.name,
                            'match_score': analysis['match_score'],
                            'skills_count': len(analysis['skills']),
                            'experience_years': analysis['experience_years'],
                            'relevant_skills': ', '.join([skill for skill in analysis['skills'] 
                                                        if skill.lower() in job_description.lower()][:3])
                        }
                        results.append(result)
                    else:
                        st.warning(f"Could not process {file.name}")
                
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            if results:
                # Sort by match score
                df = pd.DataFrame(results)
                df = df.sort_values('match_score', ascending=False)
                
                # Display top matches
                st.subheader("🏆 Top Candidates")
                
                # Color code match scores
                def color_match_score(val):
                    if val >= 70:
                        return 'background-color: #d4edda'
                    elif val >= 50:
                        return 'background-color: #fff3cd'
                    else:
                        return 'background-color: #f8d7da'
                
                styled_df = df.style.applymap(color_match_score, subset=['match_score'])
                st.dataframe(styled_df, use_container_width=True)
                
                # Visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    # Match score distribution
                    fig_match = px.bar(df, x='filename', y='match_score', 
                                     title='Candidate Match Scores',
                                     labels={'match_score': 'Match Score (%)', 'filename': 'Candidate'})
                    fig_match.update_xaxis(tickangle=45)
                    st.plotly_chart(fig_match, use_container_width=True)
                
                with col2:
                    # Experience vs Match Score
                    fig_scatter = px.scatter(df, x='experience_years', y='match_score',
                                           hover_data=['filename'],
                                           title='Experience vs Match Score',
                                           labels={'experience_years': 'Years of Experience', 
                                                  'match_score': 'Match Score (%)'})
                    st.plotly_chart(fig_scatter, use_container_width=True)
                
                # Recommendations
                st.subheader("💡 Recommendations")
                
                top_candidate = df.iloc[0]
                st.success(f"**Top Candidate**: {top_candidate['filename']} with {top_candidate['match_score']:.1f}% match")
                
                high_match_candidates = df[df['match_score'] >= 70]
                if len(high_match_candidates) > 1:
                    st.info(f"**{len(high_match_candidates)} candidates** have a match score above 70%")
                
                # Download results
                csv = df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Match Results",
                    data=csv,
                    file_name="job_match_results.csv",
                    mime="text/csv"
                )

if __name__ == "__main__":
    main()
