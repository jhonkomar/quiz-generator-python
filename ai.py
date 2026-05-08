import requests
import json
import os
from dotenv import load_dotenv
from promts import get_system_prompt, build_prompt

load_dotenv()
def generate_soal(materi, jumlah_soal, mode):
    try:
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Authorization': f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
                'Content-Type': 'application/json',
            },
            json={
                'model': 'google/gemini-2.5-flash-lite',
                'messages': [
                    {'role': 'system', 'content': get_system_prompt()},
                    {'role': 'user', 'content': build_prompt(materi, jumlah_soal, mode)}
                ],
                'max_output_tokens': 4000,
            }
        )
        result = response.json()
        raw = result["choices"][0]["message"]["content"]
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1]  
        if raw.endswith("```"):
            raw = raw.rsplit("\n", 1)[0]  
        print(result)
        return json.loads(raw)
    
    except requests.exceptions.RequestException as e:
        raise Exception(f"Gagal konek ke API: {e}")
    except json.JSONDecodeError as e:
        raise Exception(f"AI tidak return JSON yang valid: {e}")
    
def detail_token():
    pass

model = None
token_usage = None
cost = None

