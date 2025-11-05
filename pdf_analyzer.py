"""
Azure OpenAI integration for PDF document analysis.
Uses GPT-4 with function calling to extract structured insights.
"""

import os
import json
from pathlib import Path
from openai import AzureOpenAI
from dotenv import load_dotenv

from schemas import DocumentAnalysis

# Load environment variables
load_dotenv()


class PDFAnalyzer:
    """Analyzes extracted PDF content using Azure OpenAI."""
    
    def __init__(self):
        """Initialize the Azure OpenAI client and load analysis schema."""
        # Load Azure OpenAI credentials
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
        
        if not all([endpoint, api_key, deployment_name]):
            raise ValueError(
                "Missing Azure OpenAI credentials. Please set "
                "AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, and "
                "AZURE_OPENAI_DEPLOYMENT_NAME in your .env file."
            )
        
        self.client = AzureOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version
        )
        self.deployment_name = deployment_name
        
        # Load analysis schema from JSON file
        schema_path = Path("analysis_schema.json")
        if not schema_path.exists():
            raise FileNotFoundError(
                "analysis_schema.json not found. Please ensure it exists in the project root."
            )
        
        with open(schema_path, "r", encoding="utf-8") as f:
            self.schema_config = json.load(f)
    
    def analyze_document(self, markdown_content: str) -> DocumentAnalysis:
        """
        Analyze a document's markdown content and extract structured insights.
        
        Args:
            markdown_content: The extracted markdown text from the PDF
            
        Returns:
            DocumentAnalysis object with structured insights
        """
        # Build system prompt from schema instructions
        instructions = self.schema_config.get("instructions", {})
        
        system_prompt = f"""You are an expert document analyzer. Your task is to analyze PDF documents and extract structured insights.

INSTRUCTIONS:
- Quote Extraction: {instructions.get('quote_extraction', 'Extract verbatim quotes')}
- Page References: {instructions.get('page_references', 'Include accurate page numbers')}
- Importance Levels: {json.dumps(instructions.get('importance_levels', {}), indent=2)}
- Document Types: {', '.join(instructions.get('document_types', []))}

ANALYSIS GUIDELINES:
{json.dumps(instructions.get('analysis_guidelines', {}), indent=2)}

Analyze the document carefully and provide accurate, evidence-based insights."""
        
        # Build user prompt
        user_prompt = f"""Please analyze the following document and extract structured insights:

{markdown_content}

Provide a comprehensive analysis following the schema requirements."""
        
        # Create function definition from schema
        function_def = {
            "name": self.schema_config["name"],
            "description": self.schema_config["description"],
            "parameters": self.schema_config["schema"]
        }
        
        # Call Azure OpenAI with function calling
        response = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            functions=[function_def],
            function_call={"name": self.schema_config["name"]},
            temperature=0.1  # Low temperature for consistent results
        )
        
        # Extract function call result
        function_call = response.choices[0].message.function_call
        
        if not function_call:
            raise ValueError("No function call returned from Azure OpenAI")
        
        # Parse the JSON response
        analysis_data = json.loads(function_call.arguments)
        
        # Validate and return as Pydantic model
        return DocumentAnalysis(**analysis_data)
    
    def save_analysis(self, analysis: DocumentAnalysis, doc_id: str) -> str:
        """
        Save analysis results to a JSON file.
        
        Args:
            analysis: The DocumentAnalysis object
            doc_id: Document identifier
            
        Returns:
            Path to the saved file
        """
        output_dir = Path("extracted_documents")
        output_dir.mkdir(exist_ok=True)
        
        output_path = output_dir / f"{doc_id}_analysis.json"
        
        # Convert Pydantic model to dict and save
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(analysis.model_dump(), f, indent=2, ensure_ascii=False)
        
        return str(output_path)


# Convenience function for easy import
def analyze_pdf_content(markdown_content: str) -> DocumentAnalysis:
    """
    Analyze PDF content and return structured insights.
    
    Args:
        markdown_content: The extracted markdown text from the PDF
        
    Returns:
        DocumentAnalysis object with structured insights
    """
    analyzer = PDFAnalyzer()
    return analyzer.analyze_document(markdown_content)
