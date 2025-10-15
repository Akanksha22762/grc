#!/usr/bin/env python3
"""
Test the smart timeout strategy
"""

import requests
import time
import json

def test_smart_timeout():
    """Test the smart timeout strategy"""
    
    print("🚀 Testing Smart Timeout Strategy...")
    
    # Test requirements scoring
    prompt = """Document: Employee access logs with timestamps
Requirements: 
1. Access Control - user authentication
2. Audit Trail - timestamp logging

JSON: {"analysis":[{"index":1,"relevance":0.5,"evidence":["found"],"missing":["missing"]}]}"""
    
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'format': 'json',
                                   'options': {
                                       'temperature': 0.0,
                                       'top_p': 0.5,
                                       'max_tokens': 100
                                   }
                               }, timeout=8)
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Response Time: {response_time:.2f} seconds")
            print(f"📝 Response: {ai_response[:200]}...")
            
            # Try to parse JSON
            try:
                parsed = json.loads(ai_response)
                print("✅ Valid JSON!")
            except:
                print("❌ Not valid JSON, trying regex extraction...")
                import re
                m = re.search(r'\{[\s\S]*\}', ai_response)
                if m:
                    try:
                        parsed = json.loads(m.group(0))
                        print("✅ JSON extracted with regex!")
                    except:
                        print("❌ Still not valid JSON")
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("⚠️ Timeout after 8 seconds - this will trigger smart fallback")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_smart_timeout()
