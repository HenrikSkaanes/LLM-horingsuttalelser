"""
Azure Document Intelligence integration for PDF text extraction.
Uses the Layout API to extract text with preserved structure.
"""

import os
import hashlib
from pathlib import Path
from typing import BinaryIO
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

from schemas import ExtractionResult

# Load environment variables
load_dotenv()


class DocumentIntelligenceExtractor:
    """Extracts text from PDFs using Azure Document Intelligence."""
    
    def __init__(self):
        """Initialize the Document Intelligence client."""
        endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
        key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
        
        if not endpoint or not key:
            raise ValueError(
                "Missing Azure Document Intelligence credentials. "
                "Please set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT and "
                "AZURE_DOCUMENT_INTELLIGENCE_KEY in your .env file."
            )
        
        self.client = DocumentIntelligenceClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key)
        )
        
        # Ensure extracted_documents directory exists
        self.output_dir = Path("extracted_documents")
        self.output_dir.mkdir(exist_ok=True)
    
    def extract_from_pdf(
        self,
        pdf_file: BinaryIO,
        filename: str
    ) -> ExtractionResult:
        """
        Extract text from a PDF file using Azure Document Intelligence.
        
        Args:
            pdf_file: Binary file object containing the PDF
            filename: Original filename of the PDF
            
        Returns:
            ExtractionResult containing the extracted markdown and metadata
        """
        # Generate a unique document ID based on file content
        pdf_content = pdf_file.read()
        pdf_file.seek(0)  # Reset file pointer
        
        doc_id = hashlib.md5(pdf_content).hexdigest()[:12]
        
        # Analyze document using Layout API
        poller = self.client.begin_analyze_document(
            model_id="prebuilt-layout",
            body=pdf_content,
            output_content_format="markdown"
        )
        
        result = poller.result()
        
        # Extract markdown content
        markdown_content = result.content
        
        # Get page count
        page_count = len(result.pages) if result.pages else 1
        
        # Add metadata header to markdown
        markdown_with_metadata = f"""# Document Analysis: {filename}

**Document ID:** {doc_id}  
**Total Pages:** {page_count}  
**Extraction Date:** {os.popen('date /t').read().strip() if os.name == 'nt' else os.popen('date').read().strip()}

---

{markdown_content}
"""
        
        # Save to file
        output_path = self.output_dir / f"{doc_id}.md"
        output_path.write_text(markdown_with_metadata, encoding="utf-8")
        
        return ExtractionResult(
            markdown_content=markdown_with_metadata,
            page_count=page_count,
            file_path=str(output_path)
        )
    
    def get_extracted_content(self, doc_id: str) -> str:
        """
        Retrieve previously extracted content by document ID.
        
        Args:
            doc_id: The document ID (MD5 hash)
            
        Returns:
            The markdown content
            
        Raises:
            FileNotFoundError: If the document doesn't exist
        """
        file_path = self.output_dir / f"{doc_id}.md"
        
        if not file_path.exists():
            raise FileNotFoundError(
                f"Document {doc_id} not found. Please extract it first."
            )
        
        return file_path.read_text(encoding="utf-8")


# Convenience function for easy import
def extract_pdf_to_markdown(pdf_file: BinaryIO, filename: str) -> ExtractionResult:
    """
    Extract text from a PDF file to markdown format.
    
    Args:
        pdf_file: Binary file object containing the PDF
        filename: Original filename of the PDF
        
    Returns:
        ExtractionResult containing the extracted content
    """
    extractor = DocumentIntelligenceExtractor()
    return extractor.extract_from_pdf(pdf_file, filename)
