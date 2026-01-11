from pydantic import BaseModel
from typing import List, Optional

class InterestRequest(BaseModel):
    interests: str
    num_suggestions: int = 5

class ProjectSuggestion(BaseModel):
    title: str
    mvp_summary: str

class SuggestionsResponse(BaseModel):
    suggestions: List[ProjectSuggestion]

