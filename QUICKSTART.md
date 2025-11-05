# Quick Start Guide - PDF Analyzer

## ⚡ Fast Setup (5 minutes)

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Configure Azure Credentials
```powershell
# Copy template
copy .env.example .env

# Edit .env and add your credentials
notepad .env
```

Required credentials:
- `AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT`
- `AZURE_DOCUMENT_INTELLIGENCE_KEY`
- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_API_KEY`
- `AZURE_OPENAI_DEPLOYMENT_NAME` (e.g., gpt-4)

### Step 3: Run the Application
```powershell
streamlit run streamlit_app.py
```

The app opens at: `http://localhost:8501`

## 🎯 Using the Application

1. **Upload PDF**: Click "Choose a PDF file to analyze"
2. **Click Analyze**: Press "🚀 Analyze Document" button
3. **Wait for Processing**: 
   - Step 1: Text extraction (~10-20 seconds)
   - Step 2: AI analysis (~10-20 seconds)
4. **Review Results**: See insights, summary, and topics
5. **Download**: Click "📥 Download Analysis (JSON)"

## 🔍 What to Expect

### Extraction Phase
- Uses Azure Document Intelligence
- Preserves tables, headers, structure
- Saves markdown to `extracted_documents/`
- You can view the extracted text

### Analysis Phase
- Uses Azure OpenAI GPT-4
- Applies schema from `analysis_schema.json`
- Extracts 3-7 key insights with quotes
- Provides confidence score

### Results Display
- **Metrics**: Confidence, document type, counts
- **Summary**: 2-3 sentence overview
- **Key Insights**: Findings with supporting quotes and page refs
- **Topics**: Main themes covered
- **Download**: JSON format for external use

## 📊 Example Output Structure

```json
{
  "summary": "This document outlines...",
  "key_insights": [
    {
      "insight": "Revenue increased by 23%",
      "supporting_quote": "Total revenue for Q4 reached $1.2M...",
      "page_reference": 3,
      "importance_level": "high"
    }
  ],
  "document_classification": "financial_report",
  "topics_covered": ["Revenue", "Expenses", "Forecast"],
  "confidence_score": 0.92
}
```

## 🛠️ Automated Setup (Optional)

Run the setup script:
```powershell
.\setup.ps1
```

This will:
- Check Python version
- Optionally create virtual environment
- Install dependencies
- Create .env from template
- Create extracted_documents directory

## ✅ Verification Checklist

Before running the app, ensure:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip list` shows streamlit, azure-ai-documentintelligence, openai, pydantic)
- [ ] `.env` file exists with valid credentials
- [ ] `extracted_documents/` directory exists
- [ ] `analysis_schema.json` file exists

## 🐛 Quick Troubleshooting

### "Import could not be resolved"
```powershell
pip install -r requirements.txt --force-reinstall
```

### "Missing credentials"
- Check `.env` file exists
- Verify all variables are filled in
- No spaces around `=` sign
- No quotes around values

### "Connection failed"
- Verify Azure endpoints (must start with `https://`)
- Check API keys are active
- Ensure resources are deployed
- Confirm network connectivity

### "Analysis failed"
- Verify GPT-4 deployment name is correct
- Check OpenAI API version
- Ensure model supports function calling
- Review quota limits in Azure Portal

## 📞 Getting Help

1. **Check logs**: Streamlit shows errors in the browser
2. **Review README.md**: Full documentation available
3. **Test Azure resources**: Try Azure Portal first
4. **Verify credentials**: Double-check .env values

## 🎓 Learning Path

1. **Run with sample PDF**: Start with a simple 2-3 page document
2. **Review extracted markdown**: See how text is preserved
3. **Examine JSON output**: Understand the structure
4. **Modify schema**: Edit `analysis_schema.json` for custom fields
5. **Test different document types**: Try various PDFs

## 💡 Pro Tips

- **Use clear PDFs**: Better quality = better results
- **Check confidence scores**: <0.7 may indicate issues
- **Review page references**: Verify quotes are accurate
- **Save analyses**: JSON files stored in extracted_documents/
- **Customize schema**: Tailor instructions for your needs

## 🚀 Next Steps

After successful setup:
1. Test with a sample PDF
2. Review the analysis quality
3. Adjust `analysis_schema.json` if needed
4. Consider deploying to Streamlit Cloud or Azure
5. Add custom features based on requirements

---

**Ready to analyze? Run:** `streamlit run streamlit_app.py`
