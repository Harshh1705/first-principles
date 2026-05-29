import os
from dotenv import load_dotenv
from .providers import OpenRouterProvider

load_dotenv()

model_config = os.getenv("MODEL_CONFIG") 
if os.getenv("MODEL_CONFIG") is None:
    raise Exception
API_KEY = os.getenv("API_KEY")
if API_KEY is None:
    raise Exception("Key missing")

api_key: str = API_KEY

model_map = {
    "OpenRouter" : OpenRouterProvider
}

def configure_provider(model_config):
    if model_config in model_map:
        model = model_map[model_config]
        return model(api_key=api_key)
    else:
        raise Exception

