from pydantic import BaseModel, Field
from typing import Literal, List


class DocumentAnalysis(BaseModel):

    summary: str = Field(
        description="Concise 1-2 sentence summary of the text."
    )

    tags: List[str] = Field(
        min_length=1,
        max_length=5,
        description="1 to 5 lowercase topic tags."
    )

    priority: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"] = Field(
        description="Urgency level based on business or technical impact."
    )

    action_items: List[str] = Field(
        description="Concrete next steps extracted from the text."
    )