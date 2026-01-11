import os
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
import chromadb
from typing import List, Dict
import json

class RAGService:
    def __init__(self, api_key: str):
        # Initialize Gemini API (using free tier model from Google AI Studio)
        genai.configure(api_key=api_key)
        # Using gemini-2.5-flash for free tier from Google AI Studio
        # Alternative models: 'gemini-pro', 'gemini-2.5-flash-lite'
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Initialize embedding model
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize ChromaDB with new API
        # Disable telemetry to avoid errors
        import os
        os.environ["ANONYMIZED_TELEMETRY"] = "False"
        self.client = chromadb.PersistentClient(path="./chroma_db")
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="fyp_projects",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize knowledge base if empty
        self._initialize_knowledge_base()
    
    def _initialize_knowledge_base(self):
        """Initialize the knowledge base with sample FYP project categories"""
        if self.collection.count() == 0:
            # Sample project categories and examples
            knowledge_base = [
                {
                    "category": "Web Development",
                    "description": "Full-stack web applications, REST APIs, microservices, progressive web apps"
                },
                {
                    "category": "Machine Learning",
                    "description": "Deep learning models, computer vision, NLP, recommendation systems, predictive analytics"
                },
                {
                    "category": "Mobile Development",
                    "description": "iOS/Android apps, cross-platform frameworks like React Native or Flutter, mobile games"
                },
                {
                    "category": "Cloud Computing",
                    "description": "AWS/Azure/GCP deployments, serverless architectures, containerization, DevOps"
                },
                {
                    "category": "Cybersecurity",
                    "description": "Encryption systems, vulnerability scanners, authentication systems, blockchain security"
                },
                {
                    "category": "Data Science",
                    "description": "Data analytics platforms, visualization tools, ETL pipelines, business intelligence"
                },
                {
                    "category": "IoT & Embedded Systems",
                    "description": "Smart home systems, sensor networks, automation systems, wearable devices"
                },
                {
                    "category": "Game Development",
                    "description": "2D/3D games, game engines, multiplayer systems, VR/AR applications"
                },
                {
                    "category": "Blockchain",
                    "description": "Smart contracts, DApps, cryptocurrency wallets, NFT platforms, DeFi applications"
                },
                {
                    "category": "AI & Automation",
                    "description": "Chatbots, automation tools, AI assistants, robotic process automation"
                }
            ]
            
            # Add to vector database
            documents = [item["description"] for item in knowledge_base]
            embeddings = self.embedding_model.encode(documents).tolist()
            ids = [f"category_{i}" for i in range(len(knowledge_base))]
            metadatas = [{"category": item["category"]} for item in knowledge_base]
            
            self.collection.add(
                embeddings=embeddings,
                documents=documents,
                ids=ids,
                metadatas=metadatas
            )
    
    def _retrieve_relevant_context(self, query: str, top_k: int = 3) -> List[str]:
        """Retrieve relevant context from vector database"""
        query_embedding = self.embedding_model.encode([query]).tolist()[0]
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        
        return results['documents'][0] if results['documents'] else []
    
    def generate_suggestions(self, interests: str, num_suggestions: int = 5) -> List[Dict]:
        """Generate FYP project suggestions using RAG"""
        # Retrieve relevant context
        context = self._retrieve_relevant_context(interests)
        context_text = "\n".join([f"- {ctx}" for ctx in context])
        
        # Create prompt with context
        prompt = f"""You are an expert advisor for Computer Science Final Year Projects (FYP).

Based on the following project categories and the student's interests, suggest {num_suggestions} innovative and practical FYP project ideas.

Student Interests: {interests}

Relevant Project Categories:
{context_text}

For each project, provide:
1. A clear, descriptive title
2. A concise MVP (Minimum Viable Product) summary (2-3 sentences) explaining what the project does, key technologies, and main features

Format your response as a JSON array with this structure:
[
  {{
    "title": "Project Title Here",
    "mvp_summary": "Brief description of the MVP including technologies and key features"
  }},
  ...
]

Make sure the projects are:
- Technically feasible for a final year project
- Relevant to Computer Science/Software Engineering
- Include modern technologies and best practices
- Have clear MVP scope that can be completed in a semester
- Are innovative and solve real-world problems

Return ONLY the JSON array, no additional text."""

        try:
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Clean response (remove markdown code blocks if present)
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            response_text = response_text.strip()
            
            # Parse JSON response
            suggestions = json.loads(response_text)
            
            # Ensure we have the right number of suggestions
            if len(suggestions) > num_suggestions:
                suggestions = suggestions[:num_suggestions]
            
            return suggestions
            
        except json.JSONDecodeError as e:
            # Fallback: try to extract JSON from response
            print(f"JSON parsing error: {e}")
            print(f"Response text: {response_text}")
            # Return a default suggestion
            return [{
                "title": "Error parsing response",
                "mvp_summary": "Please try again with a different query."
            }]
        except Exception as e:
            print(f"Error generating suggestions: {e}")
            return [{
                "title": "Error generating suggestions",
                "mvp_summary": f"An error occurred: {str(e)}"
            }]

