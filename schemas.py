"""
Pydantic models for PDF analysis structured outputs.
These models match the schema defined in analysis_schema.json.
"""

from typing import List, Literal
from pydantic import BaseModel, Field


class KeyInsight(BaseModel):
    """A single insight extracted from the document."""
    
    insight: str = Field(
        description="Clear, concise statement of the finding or observation"
    )
    supporting_quote: str = Field(
        description="Exact verbatim quote from the document (20-50 words)"
    )
    page_reference: int = Field(
        ge=1,
        description="The page number where this quote appears"
    )
    importance_level: Literal["high", "medium", "low"] = Field(
        description="Importance classification of this insight"
    )


class DocumentAnalysis(BaseModel):
    """Complete analysis of a PDF document."""
    
    summary: str = Field(
        description="A 2-3 sentence overview of the document"
    )
    key_insights: List[KeyInsight] = Field(
        min_length=3,
        max_length=7,
        description="Array of 3-7 most important findings"
    )
    document_classification: Literal[
        "contract",
        "financial_report",
        "technical_document",
        "legal_document",
        "research_paper",
        "business_report",
        "invoice",
        "form",
        "presentation",
        "other"
    ] = Field(
        description="Category that best describes this document type"
    )
    topics_covered: List[str] = Field(
        min_length=3,
        max_length=10,
        description="List of main topics or themes covered"
    )
    confidence_score: float = Field(
        ge=0.0,
        le=1.0,
        description="AI confidence in the analysis quality"
    )


class ExtractionResult(BaseModel):
    """Result from Azure Document Intelligence extraction."""
    
    markdown_content: str = Field(
        description="Extracted text in Markdown format with preserved structure"
    )
    page_count: int = Field(
        ge=1,
        description="Total number of pages in the document"
    )
    file_path: str = Field(
        description="Path to the saved Markdown file"
    )
