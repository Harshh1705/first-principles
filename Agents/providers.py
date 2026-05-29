import requests
import json
from typing import List, Optional

class ModelProvider:
    def generate(self, messages:str):
        """this is a base implemenation"""
        pass
    
class OpenRouterProvider(ModelProvider):
    def __init__(self, api_key:str, model: Optional[str] = "openrouter/free" ):
        self.api_key = api_key
        self.model = "openrouter/free"
        self.req_url = "https://openrouter.ai/api/v1/chat/completions"
        
    def generate(self, messages:List[str]):
        headers={
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            }
       
        data=json.dumps({
            "model": self.model,
            "messages": [
                {
                "role": "user",
                "content": messages,
                }
            ],
            "reasoning": {"enabled": True}
        })
        
        response = requests.post(self.req_url, headers=headers, data=data)
        
        response = response.json()
        response = response['choices'][0]['message']
        
        return response
