"""
PDF Analyzer - Streamlit Application
AI-powered PDF document analyzer using Azure Document Intelligence and Azure OpenAI.
"""

import streamlit as st
import json
from pathlib import Path
from datetime import datetime

from document_intelligence import extract_pdf_to_markdown
from pdf_analyzer import analyze_pdf_content
from schemas import DocumentAnalysis


# Page configuration
st.set_page_config(
    page_title="PDF Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_schema_info():
    """Load and display schema information for transparency."""
    try:
        with open("analysis_schema.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def display_importance_icon(level: str) -> str:
    """Return emoji icon based on importance level."""
    icons = {
        "high": "🔴",
        "medium": "🟡",
        "low": "🟢"
    }
    return icons.get(level, "⚪")


def main():
    """Main application function."""
    
    # Header
    st.title("📄 PDF Analyzer")
    st.markdown("""
    AI-powered document analysis using **Azure Document Intelligence** and **Azure OpenAI**.
    Upload a PDF to extract structured insights, key findings, and summaries.
    """)
    
    # Sidebar - Configuration and Info
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This tool uses:
        - **Azure Document Intelligence** for text extraction
        - **Azure OpenAI (GPT-4)** for intelligent analysis
        - **Structured outputs** for consistent results
        """)
        
        st.divider()
        
        # Show schema information
        st.header("🔍 Analysis Schema")
        schema = load_schema_info()
        if schema:
            with st.expander("View Analysis Instructions"):
                st.json(schema.get("instructions", {}))
            
            st.caption(f"Schema: `{schema.get('name', 'N/A')}`")
        else:
            st.warning("Schema file not found")
        
        st.divider()
        
        st.header("📊 Supported Document Types")
        st.markdown("""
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
        """)
    
    # Main content area
    st.header("📤 Upload Document")
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file to analyze",
        type=["pdf"],
        help="Upload a PDF document (up to 50 pages recommended)"
    )
    
    if uploaded_file is not None:
        st.success(f"✅ Uploaded: **{uploaded_file.name}** ({uploaded_file.size / 1024:.1f} KB)")
        
        # Analysis button
        if st.button("🚀 Analyze Document", type="primary", use_container_width=True):
            analyze_document(uploaded_file)
        
        st.divider()
    
    # Display previous analyses
    display_previous_analyses()


def analyze_document(uploaded_file):
    """Process and analyze the uploaded PDF."""
    
    # Create progress container
    progress_container = st.container()
    
    with progress_container:
        st.subheader("🔄 Processing Document")
        
        # Step 1: Extract text with Azure Document Intelligence
        with st.status("📄 Extracting text from PDF...", expanded=True) as status:
            try:
                st.write("Using Azure Document Intelligence Layout API...")
                extraction_result = extract_pdf_to_markdown(
                    uploaded_file,
                    uploaded_file.name
                )
                
                st.write(f"✅ Extracted {extraction_result.page_count} pages")
                st.write(f"📁 Saved to: `{extraction_result.file_path}`")
                
                status.update(
                    label="✅ Text extraction complete!",
                    state="complete"
                )
            except Exception as e:
                status.update(
                    label="❌ Extraction failed",
                    state="error"
                )
                st.error(f"Error during extraction: {str(e)}")
                return
        
        # Show extracted content (collapsible)
        with st.expander("📝 View Extracted Markdown", expanded=False):
            st.markdown(extraction_result.markdown_content)
        
        # Step 2: Analyze with Azure OpenAI
        with st.status("🤖 Analyzing document with AI...", expanded=True) as status:
            try:
                st.write("Using Azure OpenAI (GPT-4)...")
                st.write("Applying analysis schema...")
                
                analysis = analyze_pdf_content(extraction_result.markdown_content)
                
                st.write(f"✅ Found {len(analysis.key_insights)} key insights")
                st.write(f"✅ Confidence: {analysis.confidence_score:.1%}")
                
                status.update(
                    label="✅ Analysis complete!",
                    state="complete"
                )
                
                # Save analysis
                doc_id = Path(extraction_result.file_path).stem
                from pdf_analyzer import PDFAnalyzer
                analyzer = PDFAnalyzer()
                saved_path = analyzer.save_analysis(analysis, doc_id)
                st.write(f"📁 Saved to: `{saved_path}`")
                
            except Exception as e:
                status.update(
                    label="❌ Analysis failed",
                    state="error"
                )
                st.error(f"Error during analysis: {str(e)}")
                return
        
        st.divider()
        
        # Display results
        display_analysis_results(analysis, uploaded_file.name)


def display_analysis_results(analysis: DocumentAnalysis, filename: str):
    """Display the analysis results in a structured format."""
    
    st.subheader("📊 Analysis Results")
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Confidence Score", f"{analysis.confidence_score:.1%}")
    
    with col2:
        st.metric("Document Type", analysis.document_classification.replace("_", " ").title())
    
    with col3:
        st.metric("Key Insights", len(analysis.key_insights))
    
    with col4:
        st.metric("Topics", len(analysis.topics_covered))
    
    st.divider()
    
    # Summary
    st.subheader("📝 Summary")
    st.info(analysis.summary)
    
    st.divider()
    
    # Key Insights
    st.subheader("💡 Key Insights")
    
    for i, insight in enumerate(analysis.key_insights, 1):
        importance_icon = display_importance_icon(insight.importance_level)
        
        with st.expander(
            f"{importance_icon} Insight {i}: {insight.insight[:80]}...",
            expanded=(i == 1)  # Expand first insight by default
        ):
            st.markdown(f"**Finding:** {insight.insight}")
            st.markdown(f"**Importance:** {insight.importance_level.upper()}")
            st.markdown(f"**Page Reference:** Page {insight.page_reference}")
            
            st.markdown("**Supporting Quote:**")
            st.quote(insight.supporting_quote)
    
    st.divider()
    
    # Topics Covered
    st.subheader("🏷️ Topics Covered")
    
    # Display topics as pills/badges
    topics_html = " ".join([
        f'<span style="background-color: #e1f5ff; padding: 5px 12px; border-radius: 15px; margin: 3px; display: inline-block;">{topic}</span>'
        for topic in analysis.topics_covered
    ])
    st.markdown(topics_html, unsafe_allow_html=True)
    
    st.divider()
    
    # Download button
    col1, col2 = st.columns([1, 3])
    with col1:
        # Create downloadable JSON
        json_str = json.dumps(analysis.model_dump(), indent=2, ensure_ascii=False)
        st.download_button(
            label="📥 Download Analysis (JSON)",
            data=json_str,
            file_name=f"analysis_{filename.replace('.pdf', '')}.json",
            mime="application/json",
            use_container_width=True
        )


def display_previous_analyses():
    """Display list of previously analyzed documents."""
    
    extracted_dir = Path("extracted_documents")
    
    if not extracted_dir.exists():
        return
    
    # Find all analysis JSON files
    analysis_files = sorted(
        extracted_dir.glob("*_analysis.json"),
        key=lambda x: x.stat().st_mtime,
        reverse=True
    )
    
    if analysis_files:
        st.subheader("📚 Previous Analyses")
        
        for analysis_file in analysis_files[:5]:  # Show last 5
            try:
                with open(analysis_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                # Get file timestamp
                timestamp = datetime.fromtimestamp(analysis_file.stat().st_mtime)
                
                with st.expander(
                    f"📄 {data.get('document_classification', 'Unknown').replace('_', ' ').title()} - "
                    f"{timestamp.strftime('%Y-%m-%d %H:%M')}"
                ):
                    st.markdown(f"**Summary:** {data.get('summary', 'N/A')}")
                    st.markdown(f"**Confidence:** {data.get('confidence_score', 0):.1%}")
                    st.markdown(f"**Insights:** {len(data.get('key_insights', []))}")
                    
                    # Download button for this analysis
                    json_str = json.dumps(data, indent=2, ensure_ascii=False)
                    st.download_button(
                        label="📥 Download",
                        data=json_str,
                        file_name=analysis_file.name,
                        mime="application/json",
                        key=f"download_{analysis_file.stem}"
                    )
            except Exception as e:
                st.error(f"Error loading {analysis_file.name}: {str(e)}")


if __name__ == "__main__":
    main()
