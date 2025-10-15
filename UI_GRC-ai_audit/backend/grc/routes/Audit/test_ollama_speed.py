#!/usr/bin/env python3
"""
Test script to verify Ollama performance optimizations
Run this to test if Ollama is responding quickly
"""

import requests
import json
import time

def test_ollama_speed():
    """Test Ollama response time with optimized settings"""
    
    print("🚀 Testing Ollama Performance...")
    
    # Test prompt (similar to your optimized version)
    test_prompt = """Analyze document and return JSON:

Document: Employee Access Log
Content: User login records with timestamps and access points

Return JSON:
{
    "compliance_status": "compliant|partially_compliant|non_compliant",
    "risk_level": "low|medium|high", 
    "confidence_score": 0.0-1.0,
    "data_quality_score": 0.0-1.0,
    "key_findings": ["finding1", "finding2"],
    "missing_elements": ["element1", "element2"],
    "document_type": "audit_report|policy|procedure|log"
}"""
    
    # Test with optimized settings
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': test_prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.2,
                                       'top_p': 0.8,
                                       'max_tokens': 300
                                   }
                               }, timeout=30)
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            
            print(f"✅ Ollama Response Time: {response_time:.2f} seconds")
            print(f"📝 Response Length: {len(ai_response)} characters")
            print(f"🤖 Response Preview: {ai_response[:200]}...")
            
            if response_time < 10:
                print("🎉 EXCELLENT: Ollama is responding quickly!")
            elif response_time < 20:
                print("✅ GOOD: Ollama is responding reasonably fast")
            else:
                print("⚠️ SLOW: Ollama is taking too long")
                
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            print("Make sure Ollama is running: ollama serve")
            
    except requests.exceptions.Timeout:
        print("❌ TIMEOUT: Ollama took too long to respond")
        print("Try restarting Ollama: ollama serve")
    except requests.exceptions.ConnectionError:
        print("❌ CONNECTION ERROR: Ollama is not running")
        print("Start Ollama: ollama serve")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_ollama_model_status():
    """Check if Ollama model is loaded and ready"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            llama_models = [m for m in models if 'llama3.2' in m.get('name', '')]
            
            if llama_models:
                print(f"✅ Found {len(llama_models)} Llama 3.2 models")
                for model in llama_models:
                    print(f"   - {model['name']} ({model.get('size', 'unknown size')})")
            else:
                print("❌ No Llama 3.2 models found")
                print("Install model: ollama pull llama3.2:3b")
        else:
            print(f"❌ Error checking models: HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Error checking models: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("OLLAMA PERFORMANCE TEST")
    print("=" * 50)
    
    print("\n1. Checking Ollama model status...")
    test_ollama_model_status()
    
    print("\n2. Testing response speed...")
    test_ollama_speed()
    
    print("\n" + "=" * 50)
    print("Test completed!")
    print("=" * 50)
