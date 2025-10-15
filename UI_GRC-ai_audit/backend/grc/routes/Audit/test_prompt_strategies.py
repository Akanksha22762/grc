#!/usr/bin/env python3
"""
Test different prompt strategies for faster responses
"""

import requests
import time
import json

def test_direct_json():
    """Test with direct JSON instruction"""
    
    print("🧪 Testing Direct JSON Prompt...")
    
    prompt = '{"status": "compliant", "score": 0.8}'
    
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.0,  # No randomness
                                       'max_tokens': 50
                                   }
                               }, timeout=8)
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Response Time: {response_time:.2f} seconds")
            print(f"📝 Response: {ai_response}")
            
            # Try to parse as JSON
            try:
                parsed = json.loads(ai_response)
                print("✅ Valid JSON!")
            except:
                print("❌ Not valid JSON")
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def test_completion_mode():
    """Test completion mode instead of generation"""
    
    print("\n🧪 Testing Completion Mode...")
    
    prompt = '{"compliance_status": "'
    
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.0,
                                       'max_tokens': 30
                                   }
                               }, timeout=5)
        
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
    test_direct_json()
    test_completion_mode()
