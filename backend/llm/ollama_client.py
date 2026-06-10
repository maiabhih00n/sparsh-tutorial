# backend/llm/ollama_client.py

import ollama
import json
import re
from llm.prompts import SYSTEM_PROMPT, EXTRACT_STEPS_PROMPT

class OllamaClient:
    def __init__(self, model_name="llama3"):
        self.model_name = model_name

    def check_connection(self):
        try:
            ollama.generate(model=self.model_name, prompt="Hi")
            return True
        except Exception as e:
            print(f"Ollama connection error: {e}", flush=True)
            return False

    def extract_steps_from_text(self, raw_text):
        user_prompt = EXTRACT_STEPS_PROMPT.format(text=raw_text)
        
        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {'role': 'system', 'content': SYSTEM_PROMPT},
                    {'role': 'user', 'content': user_prompt}
                ],
                format='json'
            )
            
            raw_response = response['message']['content']
            print(f"DEBUG LLM Raw Output: {raw_response}", flush=True)
            
            parsed_json = json.loads(raw_response)
            
            if isinstance(parsed_json, dict) and 'steps' in parsed_json:
                return parsed_json['steps']
            elif isinstance(parsed_json, list):
                return parsed_json
            else:
                print("LLM returned JSON, but not in the expected format.", flush=True)
                return []

        except json.JSONDecodeError as e:
            print(f"Failed to parse LLM response into JSON: {e}", flush=True)
            return []
        except Exception as e:
            print(f"Error generating text with Ollama: {e}", flush=True)
            return []