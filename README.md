# 📄 PDF Analyzer - AI-Powered Document Analysis

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![Azure](https://img.shields.io/badge/azure-AI%20Services-0078D4.svg)](https://azure.microsoft.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

An intelligent PDF document analyzer that extracts insights, key information, and structured analysis using **Azure Document Intelligence** and **Azure OpenAI**.

![PDF Analyzer Demo](https://via.placeholder.com/800x400/0078D4/FFFFFF?text=PDF+Analyzer+Demo)

## 🌟 Features

- **Smart Text Extraction**: Uses Azure Document Intelligence to preserve document structure (tables, headers, sections)
- **AI-Powered Analysis**: Leverages Azure OpenAI GPT-4 for intelligent insights extraction
- **Structured Outputs**: Enforces consistent JSON schema for reliable results
- **Transparent Schema**: Customer-visible analysis instructions in `analysis_schema.json`
- **Quote Verification**: Extracts verbatim quotes with accurate page references
- **Interactive UI**: Clean Streamlit interface with progress tracking
- **Audit Trail**: Saves all extractions and analyses for review

## 🏗️ Architecture

```
PDF Upload
    ↓
Azure Document Intelligence (Layout API)
    ↓
Markdown Extraction (saved to extracted_documents/)
    ↓
Azure OpenAI (GPT-4 + Function Calling)
    ↓
Structured JSON Analysis
    ↓
Interactive Display + Download
```

## 📋 Prerequisites

- Python 3.8+
- Azure subscription with:
  - Azure Document Intelligence resource
  - Azure OpenAI resource with GPT-4 deployment

## 🚀 Quick Start

### 1. Clone and Setup

```bash
cd "c:\Users\henriksk\OneDrive - Microsoft\Skrivebord\Demos"
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Configure Azure Credentials

Copy `.env.example` to `.env` and fill in your Azure credentials:

```powershell
copy .env.example .env
```

Edit `.env`:
```env
# Azure Document Intelligence
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-resource.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your-key-here

# Azure OpenAI
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-01
```

### 4. Run the Application

```powershell
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
project/
├── streamlit_app.py           # Main Streamlit application
├── document_intelligence.py   # Azure Document Intelligence integration
├── pdf_analyzer.py            # Azure OpenAI analysis logic
├── schemas.py                 # Pydantic models for validation
├── analysis_schema.json       # LLM instructions (customer-facing)
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
├── .env                      # Your credentials (not committed)
├── README.md                 # This file
└── extracted_documents/      # Saved extractions and analyses
    ├── {doc_id}.md          # Extracted markdown
    └── {doc_id}_analysis.json # Analysis results
```

## 🔧 How It Works

### Step 1: Text Extraction
- Upload PDF to Azure Document Intelligence
- Layout API extracts text with preserved structure
- Output: Clean Markdown with tables, headers, and page markers
- Saved to `extracted_documents/{doc_id}.md`

### Step 2: AI Analysis
- Load `analysis_schema.json` for instructions
- Send Markdown to Azure OpenAI GPT-4
- Use function calling for structured output
- Validate with Pydantic models
- Saved to `extracted_documents/{doc_id}_analysis.json`

### Step 3: Display Results
- Show metrics dashboard (confidence, type, insights count)
- Display summary and key insights
- Link quotes to page references
- Download analysis as JSON

## 📊 Analysis Output

The system extracts:

- **Summary**: 2-3 sentence overview
- **Key Insights**: 3-7 important findings with:
  - Clear insight statement
  - Verbatim supporting quote (20-50 words)
  - Exact page reference
  - Importance level (high/medium/low)
- **Document Classification**: Type categorization
- **Topics Covered**: 3-10 main themes
- **Confidence Score**: AI's analysis quality assessment (0.0-1.0)

## 🎯 Supported Document Types

- Contract
- Financial Report
- Technical Document
- Legal Document
- Research Paper
- Business Report
- Invoice
- Form
- Presentation
- Other

## 🔍 Customization

### Modify Analysis Schema

Edit `analysis_schema.json` to change:
- LLM instructions and guidelines
- Output structure and fields
- Validation rules
- Document types

The schema is customer-facing and version-controlled for transparency.

### Adjust OpenAI Parameters

In `pdf_analyzer.py`, modify:
- `temperature`: Currently 0.1 for consistent results
- `model`: Change deployment name
- `max_tokens`: Add if needed

## 🧪 Testing

1. **Prepare a test PDF** (e.g., a business report or contract)
2. **Run the application**: `streamlit run streamlit_app.py`
3. **Upload the PDF** and click "Analyze Document"
4. **Verify results**:
   - Check extracted markdown for accuracy
   - Review insights for relevance
   - Validate quotes match original text
   - Confirm page references are correct

## 📦 Deployment Options

### Streamlit Cloud
```bash
# Push to GitHub
git init
git add .
git commit -m "Initial commit"
git push

# Deploy on streamlit.io
# Connect your GitHub repo
# Add secrets (environment variables)
```

### Azure App Service
```bash
# Create App Service
az webapp up --name pdf-analyzer --runtime PYTHON:3.11

# Configure environment variables in Azure Portal
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "streamlit_app.py"]
```

## 🔐 Security Notes

- Never commit `.env` file to version control
- Use Azure Key Vault for production credentials
- Enable Azure RBAC for service access
- Review extracted content before sharing
- Set appropriate CORS policies if deploying API

## 📝 Best Practices

1. **Text Extraction**: Document Intelligence works best with:
   - Clear, high-quality PDFs
   - Standard fonts and layouts
   - Documents under 50 pages

2. **Analysis Quality**: Improve results by:
   - Providing clean input documents
   - Adjusting schema instructions
   - Reviewing confidence scores
   - Testing with sample documents first

3. **Cost Optimization**:
   - Cache extracted markdown to avoid re-processing
   - Use GPT-4 only for analysis (not extraction)
   - Monitor Azure usage metrics

## 🐛 Troubleshooting

### Import Errors
```powershell
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Azure Connection Issues
- Verify credentials in `.env`
- Check Azure resource endpoints
- Ensure API keys are active
- Confirm quotas not exceeded

### Extraction Failures
- Check PDF file integrity
- Verify file size < 500 MB
- Ensure Document Intelligence quota available

### Analysis Errors
- Review OpenAI deployment name
- Check model supports function calling
- Verify GPT-4 access enabled
- Increase timeout if needed

## 📚 Additional Resources

- [Azure Document Intelligence Docs](https://learn.microsoft.com/azure/ai-services/document-intelligence/)
- [Azure OpenAI Service Docs](https://learn.microsoft.com/azure/ai-services/openai/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## 🤝 Contributing

This is a POC project. For improvements:
1. Review `analysis_schema.json` for schema changes
2. Test with various document types
3. Provide feedback on accuracy and usability

## 📄 License

This project is provided as-is for demonstration purposes.

## 👤 Author

Demo project for learning Azure AI services integration.
