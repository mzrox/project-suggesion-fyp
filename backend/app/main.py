from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.models import InterestRequest, SuggestionsResponse, ProjectSuggestion
from app.rag_service import RAGService
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="FYP Project Suggestion RAG Service", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG service
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY environment variable is required. "
        "Please set it in docker-compose.yml or create a .env file. "
        "Get your API key from: https://aistudio.google.com/app/api-keys"
    )
rag_service = RAGService(API_KEY)

@app.get("/")
async def root():
    return {"message": "FYP Project Suggestion RAG Service", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/suggest", response_model=SuggestionsResponse)
async def suggest_projects(request: InterestRequest):
    try:
        if not request.interests or len(request.interests.strip()) == 0:
            raise HTTPException(status_code=400, detail="Interests cannot be empty")
        
        if request.num_suggestions < 1 or request.num_suggestions > 10:
            raise HTTPException(status_code=400, detail="Number of suggestions must be between 1 and 10")
        
        suggestions = rag_service.generate_suggestions(
            interests=request.interests,
            num_suggestions=request.num_suggestions
        )
        
        # Convert to response model
        project_suggestions = [
            ProjectSuggestion(title=s["title"], mvp_summary=s["mvp_summary"])
            for s in suggestions
        ]
        
        return SuggestionsResponse(suggestions=project_suggestions)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)

