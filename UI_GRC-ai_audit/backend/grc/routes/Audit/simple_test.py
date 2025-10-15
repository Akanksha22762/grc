#!/usr/bin/env python3
"""
Ultra simple Ollama test
"""

import requests
import time

def simple_test():
    """Test with minimal prompt"""
    
    print("🧪 Ultra Simple Ollama Test...")
    
    prompt = "Return: {\"status\": \"ok\"}"
    
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.1,
                                       'max_tokens': 20
                                   }
                               }, timeout=10)
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Response Time: {response_time:.2f} seconds")
            print(f"📝 Response: {ai_response}")
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    simple_test()
