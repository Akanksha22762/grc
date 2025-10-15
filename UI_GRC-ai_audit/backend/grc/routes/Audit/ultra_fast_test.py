#!/usr/bin/env python3
"""
Ultra-fast Ollama test with minimal prompts
"""

import requests
import time

def ultra_fast_test():
    """Test with minimal prompt for maximum speed"""
    
    print("⚡ Ultra-Fast Ollama Test...")
    
    # Minimal test prompt
    prompt = "Return JSON: {\"status\": \"compliant\", \"score\": 0.8}"
    
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.1,
                                       'max_tokens': 50  # Very small
                                   }
                               }, timeout=15)  # Short timeout
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            print(f"✅ Response Time: {response_time:.2f} seconds")
            if response_time < 5:
                print("🎉 EXCELLENT: Ollama is very fast!")
            elif response_time < 10:
                print("✅ GOOD: Ollama is reasonably fast")
            else:
                print("⚠️ SLOW: Consider optimizations")
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    ultra_fast_test()
