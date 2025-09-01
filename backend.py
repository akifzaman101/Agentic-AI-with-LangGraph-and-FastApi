from typing import List
from pydantic import BaseModel
from fastapi import FastAPI
from ai_agent import get_response
import uvicorn



class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool
    
app = FastAPI(title="LangGraph AI Agent with FastAPI")

ALLOWED_MODEL_NAMES = ["llama3-70b-8192", "mixtral-8x7b-32768", "llama-3.3-70b-versatile", "gpt-4o-mini"]

@app.post("/chat")
def chat_endpoint(request: RequestState):
    """
    API Endpoint to interact with the chatbot using LangGraph and Search Tool.
    It dynamically selects the model specified in the request.
    """
    
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": f"Model {request.model_name} is not supported."}
    
    llm_id = request.model_name
    query = request.messages[-1]
    allow_search = request.allow_search
    system_prompt = request.system_prompt
    provider = request.model_provider
    
    # Create Ai Agent and get response from it
    response = get_response(llm_id, query, allow_search, system_prompt, provider)
    
    return response


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)
    
    


    
    