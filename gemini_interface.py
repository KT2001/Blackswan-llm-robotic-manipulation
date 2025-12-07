
import os
import google.generativeai as genai

API_KEY_ENV_VAR = "GOOGLE_API_KEY"
DEFAULT_MODEL = "gemini-2.5-flash"

def configure_client(api_key=None):
    if not api_key:
        api_key = os.environ.get(API_KEY_ENV_VAR)
        
    if not api_key:
        raise ValueError(f"API Key not found. Please set {API_KEY_ENV_VAR}.")

    genai.configure(api_key=api_key)

def generate_plan(prompt, model_name=DEFAULT_MODEL):
    try:
        model = genai.GenerativeModel(model_name)
        
        config = genai.types.GenerationConfig(
            candidate_count=1,
            temperature=0.0 
        )
        
        response = model.generate_content(prompt, generation_config=config)
        return response.text
        
    except Exception as e:
        return f"GenAI Error: {str(e)}"