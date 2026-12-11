
import os
from dotenv import load_dotenv
from google import genai

from schemas import DocumentAnalysis

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Input document
document = """
The production server crashed during deployment.
The development team must investigate the issue
and restore the service immediately.
The deployment deadline is tomorrow.
"""

# Send document to Gemini
response = client.models.generate_content(
   model="gemini-3.5-flash-lite",
    contents=f"""
    Analyze the following document.

    Extract:
    1. A concise summary
    2. 1 to 5 lowercase topic tags
    3. Priority: LOW, MEDIUM, HIGH, or CRITICAL
    4. Concrete action items

    Document:
    {document}
    """,
    config={
        "response_mime_type": "application/json",
        "response_schema": DocumentAnalysis,
    },
)

# Validate and display structured response
analysis = DocumentAnalysis.model_validate_json(response.text)

print("\n========== DOCUMENT ANALYSIS ==========")

print("\nSummary:")
print(analysis.summary)

print("\nTags:")
print(analysis.tags)

print("\nPriority:")
print(analysis.priority)

print("\nAction Items:")
for item in analysis.action_items:
    print("-", item)

print("\n=======================================")
