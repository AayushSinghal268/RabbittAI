import google.generativeai as genai
import os
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class AIService:
    
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    async def generate_summary(self, data_summary: Dict[str, Any]) -> str:
        try:
            prompt = self._create_prompt(data_summary)
            
            response = self.model.generate_content(prompt)
            
            if not response.text:
                raise ValueError("Empty response from AI model")
            
            logger.info("Successfully generated AI summary")
            return response.text
            
        except Exception as e:
            logger.error(f"Error generating AI summary: {str(e)}")
            raise ValueError(f"Failed to generate summary: {str(e)}")
    
    def _create_prompt(self, data_summary: Dict[str, Any]) -> str:
        
        stats_text = json.dumps(data_summary.get("statistics", {}), indent=2)
        preview_data = data_summary.get("data_preview", [])
        
        prompt = f"""
You are a professional business analyst preparing an executive summary for sales leadership.

Analyze the following sales data and create a comprehensive, professional narrative summary:

DATA OVERVIEW:
- Total Records: {data_summary.get('total_rows', 0)}
- Columns: {', '.join(data_summary.get('columns', []))}

STATISTICS:
{stats_text}

SAMPLE DATA (first 10 rows):
{json.dumps(preview_data, indent=2)}

Please provide a professional executive summary that includes:

1. KEY HIGHLIGHTS
   - Overall performance metrics
   - Notable trends and patterns

2. DETAILED ANALYSIS
   - Revenue breakdown by category/region
   - Top performing segments
   - Areas of concern (if any)

3. INSIGHTS & RECOMMENDATIONS
   - Strategic observations
   - Actionable recommendations

Format the response in a clear, professional manner suitable for executive leadership.
Use proper formatting with sections and bullet points where appropriate.
"""
        return prompt
