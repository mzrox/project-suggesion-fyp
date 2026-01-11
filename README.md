# FYP Project Suggestion RAG Service

A Retrieval-Augmented Generation (RAG) based system that suggests Final Year Project (FYP) ideas for Computer Science students based on their interests. The system uses Google's Gemini API to generate personalized project suggestions with titles and MVP summaries.

## Features

- 🤖 **RAG-based Architecture**: Uses vector embeddings and retrieval to provide context-aware suggestions
- 🎯 **Personalized Suggestions**: Generates project ideas based on user interests
- 📝 **Detailed MVP Summaries**: Each suggestion includes a title and comprehensive MVP description
- 🐳 **Dockerized**: Fully containerized for easy deployment
- 🚀 **Modern Stack**: FastAPI backend with a clean, responsive frontend

## Tech Stack

- **Backend**: Python, FastAPI, Google Gemini API
- **Vector Database**: ChromaDB
- **Embeddings**: Sentence Transformers
- **Frontend**: HTML, CSS, JavaScript
- **Containerization**: Docker, Docker Compose

## Prerequisites

- Docker and Docker Compose installed on your system
- Gemini API key (already configured in the project)

## Quick Start

1. **Clone or navigate to the project directory**

2. **Build and run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```
   
   **Note**: For faster rebuilds, Docker BuildKit is recommended (enabled by default in Docker Compose v2). If you're using an older version, enable it with:
   ```bash
   DOCKER_BUILDKIT=1 docker-compose up --build
   ```

3. **Access the application**:
   - Frontend: http://localhost
   - Backend API: http://localhost:8002
   - API Docs: http://localhost:8002/docs

## Usage

1. Open your browser and go to `http://localhost`
2. Enter your interests in the text area (e.g., "web development, machine learning, cloud computing")
3. Select the number of suggestions you want (3-10)
4. Click "Get Suggestions"
5. View your personalized FYP project suggestions!

## API Endpoints

The API is fully accessible and can be used by any external application. CORS is enabled, so you can call it from web apps, mobile apps, or any HTTP client.

### Base URL
- Local: `http://localhost:8002`
- Production: `http://your-server-ip:8002` (when deployed)

### Interactive API Documentation
- **Swagger UI**: `http://localhost:8002/docs` (try out the API directly in your browser!)
- **ReDoc**: `http://localhost:8002/redoc` (alternative documentation)

### Endpoints

#### GET `/`
Health check endpoint

**Response:**
```json
{
  "message": "FYP Project Suggestion RAG Service",
  "status": "running"
}
```

#### GET `/health`
Service health status

**Response:**
```json
{
  "status": "healthy"
}
```

#### POST `/suggest`
Generate project suggestions

**Request Body:**
```json
{
  "interests": "web development, REST APIs, cloud computing",
  "num_suggestions": 5
}
```

**Response:**
```json
{
  "suggestions": [
    {
      "title": "Project Title",
      "mvp_summary": "Brief description of the MVP..."
    }
  ]
}
```

## Using the API from External Applications

### Example: cURL
```bash
curl -X POST "http://localhost:8002/suggest" \
  -H "Content-Type: application/json" \
  -d '{
    "interests": "machine learning, data science",
    "num_suggestions": 3
  }'
```

### Example: Python
```python
import requests

url = "http://localhost:8002/suggest"
payload = {
    "interests": "web development, cloud computing",
    "num_suggestions": 5
}
response = requests.post(url, json=payload)
suggestions = response.json()
print(suggestions)
```

### Example: JavaScript/Node.js
```javascript
const fetch = require('node-fetch'); // or use native fetch in modern Node.js

const url = 'http://localhost:8002/suggest';
const payload = {
  interests: 'mobile development, React Native',
  num_suggestions: 3
};

fetch(url, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(payload)
})
  .then(res => res.json())
  .then(data => console.log(data));
```

### Example: React/Web App
```javascript
const getSuggestions = async (interests, numSuggestions = 5) => {
  const response = await fetch('http://localhost:8002/suggest', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      interests: interests,
      num_suggestions: numSuggestions
    })
  });
  
  const data = await response.json();
  return data.suggestions;
};

// Usage
const suggestions = await getSuggestions('AI, machine learning', 5);
```

### Example: Postman
1. Method: `POST`
2. URL: `http://localhost:8002/suggest`
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
  "interests": "blockchain, smart contracts",
  "num_suggestions": 4
}
```

## Project Structure

```
ProjectSuggession/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI application
│   │   ├── rag_service.py   # RAG service implementation
│   │   └── models.py        # Pydantic models
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── docker-compose.yml
└── README.md
```

## Configuration

### Setting Up Your Gemini API Key

**IMPORTANT**: You need to get a new API key from Google AI Studio. The previous key has been reported as leaked.

1. **Get a new API key**:
   - Visit: https://aistudio.google.com/app/api-keys
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy your new API key

2. **Set the API key** (choose one method):

   **Option A: Environment variable (Recommended)**
   ```bash
   export GEMINI_API_KEY="your-new-api-key-here"
   docker-compose up --build
   ```

   **Option B: docker-compose.yml**
   Edit `docker-compose.yml` and replace `${GEMINI_API_KEY}` with your key:
   ```yaml
   environment:
     - GEMINI_API_KEY=your-new-api-key-here
   ```

   **Option C: .env file**
   Create `backend/.env` file:
   ```
   GEMINI_API_KEY=your-new-api-key-here
   ```

## How It Works

1. **Knowledge Base**: The system maintains a vector database of project categories and technologies
2. **Retrieval**: When a user provides interests, relevant categories are retrieved using semantic search
3. **Generation**: The retrieved context is combined with user interests and sent to Gemini API
4. **Response**: Gemini generates personalized project suggestions with titles and MVP summaries

## Development

To run the backend locally without Docker:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Notes

- The vector database (ChromaDB) persists data in `backend/chroma_db/`
- First run may take longer as it downloads embedding models
- The system is designed for Computer Science/Software Engineering projects

## License

This project is for educational purposes.

