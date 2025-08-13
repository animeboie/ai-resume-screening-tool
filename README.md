# AI Resume Screening Tool in Python

A comprehensive AI-powered resume screening and matching tool that helps recruiters and HR professionals efficiently analyze resumes and match candidates to job descriptions.

## Features

### 🔍 **Core Functionality**
- **Resume Parsing**: Extract text from PDF, DOCX, and TXT files
- **Skill Extraction**: Automatically identify technical skills and competencies
- **Experience Analysis**: Detect years of experience from resume content
- **Education Background**: Extract educational qualifications and certifications
- **Contact Information**: Parse email, phone, and LinkedIn profiles
- **Job Matching**: Calculate compatibility scores between resumes and job descriptions

### 📊 **Analysis Capabilities**
- **Single Resume Analysis**: Detailed analysis of individual resumes
- **Batch Processing**: Analyze multiple resumes simultaneously
- **Comparative Analysis**: Rank candidates based on job requirements
- **Visual Analytics**: Charts and graphs for better insights
- **Export Results**: Download analysis results in CSV format

### 🎯 **Matching Algorithm**
- **TF-IDF Vectorization**: Advanced text similarity analysis
- **Keyword Density**: Measure relevance of specific terms
- **Cosine Similarity**: Mathematical approach to text comparison
- **Weighted Scoring**: Customizable importance factors

## Prerequisites

### System Requirements
- **Python**: Version 3.8 or higher
- **Memory**: Minimum 4GB RAM (8GB recommended)
- **Storage**: At least 1GB free space for models and dependencies
- **Internet**: Required for downloading NLP models and dependencies

### Required Python Libraries

#### Core Dependencies
```
streamlit==1.28.0          # Web interface framework
pandas==2.1.0              # Data manipulation and analysis
numpy==1.24.3              # Numerical computing
```

#### Machine Learning & NLP
```
scikit-learn==1.3.0        # Machine learning algorithms
nltk==3.8.1                # Natural language processing
spacy==3.6.1               # Advanced NLP tasks
transformers==4.33.0       # Transformer models (optional)
torch==2.0.1               # PyTorch for deep learning (optional)
```

#### Document Processing
```
PyPDF2==3.0.1              # PDF text extraction
pdfplumber==0.9.0          # Advanced PDF parsing
python-docx==0.8.11        # Word document processing
openpyxl==3.1.2            # Excel file handling
```

#### Visualization
```
plotly==5.15.0             # Interactive charts
matplotlib==3.7.2          # Static plotting
seaborn==0.12.2            # Statistical visualization
wordcloud==1.9.2           # Word cloud generation
```

#### Optional Extensions
```
selenium==4.11.2           # Web scraping (for job board integration)
beautifulsoup4==4.12.2     # HTML parsing
requests==2.31.0           # HTTP requests
```

## 🚀 Quick Start

### Option 1: Test Immediately (No Dependencies)
```bash
python basic_analyzer.py
```
This runs a demonstration with sample data showing how the analyzer works.

### Option 2: Full Web Application
```bash
# Install dependencies
pip install -r requirements.txt

# Run the web application
streamlit run app.py
```
Then open your browser to the displayed URL.

## Installation Guide

### Step 1: Clone or Download
```bash
# Download the files to your local machine
cd "AI Resume Screening Tool in Python"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv resume_screening_env

# Activate virtual environment
# On Windows:
resume_screening_env\Scripts\activate
# On macOS/Linux:
source resume_screening_env/bin/activate
```

### Step 3: Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt
```

### Step 4: Download NLP Models (Optional)
```bash
# Download spaCy English model (for advanced features)
python -m spacy download en_core_web_sm

# NLTK data will be downloaded automatically on first run
```

## Usage Instructions

### Running the Application

#### Option 1: Basic Command Line Version (No Dependencies)
```bash
python basic_analyzer.py
```
This runs a demonstration with sample data.

#### Option 2: Full Web Application
```bash
streamlit run app.py
```
This opens a web interface in your browser with full functionality.

### Using the Web Interface

1. **Single Resume Analysis**
   - Upload a resume file (PDF, DOCX, or TXT)
   - View extracted text and analysis results
   - See skills, experience, and education breakdown

2. **Batch Resume Screening**
   - Upload multiple resume files
   - Get comparative analysis across all candidates
   - View summary statistics and visualizations

3. **Job Matching**
   - Enter a job description
   - Upload candidate resumes
   - Get ranked match scores and recommendations

## File Structure

```
AI Resume Screening Tool in Python/
├── app.py                    # Main Streamlit web application
├── basic_analyzer.py         # Simple version without dependencies
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── README.md                 # This documentation file
└── data/                     # Sample data
    ├── sample_resumes/       # Example resume files
    └── sample_job_description.txt
```

## Technical Architecture

### Core Components

1. **ResumeParser Class**
   - Handles multiple file formats
   - Text extraction and cleaning
   - Error handling for corrupt files

2. **ResumeAnalyzer Class**
   - NLP processing pipeline
   - Feature extraction algorithms
   - Scoring and ranking logic

3. **Streamlit Interface**
   - User-friendly web interface
   - Real-time processing
   - Interactive visualizations

### Algorithm Details

#### Text Preprocessing
- Normalize whitespace and special characters
- Convert to lowercase
- Remove stop words and irrelevant content

#### Skill Extraction
- Dictionary-based matching with technical keywords
- Regular expression patterns for skill variations
- Contextual analysis using NLP models

#### Experience Calculation
- Pattern matching for experience mentions
- Numerical extraction from text
- Validation and normalization

#### Match Score Calculation
```python
# TF-IDF based similarity
similarity = cosine_similarity(resume_vector, job_vector)
match_score = similarity * 100
```

## Customization Options

### Adding New Skills
Edit the `technical_skills` list in the analyzer:
```python
technical_skills = [
    'your_skill_here',
    'another_skill',
    # ... more skills
]
```

### Modifying Scoring Weights
Adjust the importance of different factors:
```python
# Example weighted scoring
final_score = (
    match_score * 0.4 +
    experience_score * 0.3 +
    skills_score * 0.2 +
    education_score * 0.1
)
```

### Custom File Formats
Extend the `ResumeParser` class to support additional formats:
```python
def extract_text_from_custom_format(self, file):
    # Your custom extraction logic
    return extracted_text
```

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure all packages are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

2. **spaCy Model Not Found**
   - Download the English model: `python -m spacy download en_core_web_sm`

3. **File Parsing Errors**
   - Check file format and integrity
   - Ensure files are not password-protected

4. **Memory Issues**
   - Process files in smaller batches
   - Increase system memory or use cloud deployment

### Performance Optimization

1. **For Large Batches**
   - Implement parallel processing
   - Use chunked processing for memory efficiency

2. **For Better Accuracy**
   - Fine-tune skill dictionaries for your industry
   - Implement domain-specific preprocessing

3. **For Speed**
   - Cache processed models
   - Use lighter NLP models for basic analysis

## Advanced Features (Future Enhancements)

- **Machine Learning Models**: Train custom classifiers for better accuracy
- **API Integration**: Connect with job boards and ATS systems
- **Multi-language Support**: Analyze resumes in different languages
- **Real-time Processing**: WebSocket-based live analysis
- **Advanced Analytics**: Predictive hiring success models

## Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions, issues, or feature requests, please create an issue in the repository or contact the development team.

---

**Note**: This tool is designed to assist in the resume screening process but should not be the sole factor in hiring decisions. Always combine automated analysis with human judgment and comply with employment laws and regulations.
