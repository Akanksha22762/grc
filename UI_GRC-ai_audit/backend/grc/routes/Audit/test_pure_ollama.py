#!/usr/bin/env python3
"""
Test pure Ollama optimizations - no fallbacks
"""

import requests
import time
import json

def test_pure_ollama_optimized():
    """Test optimized Ollama settings"""
    
    print("🚀 Testing Pure Ollama Optimizations...")
    
    # Test document analysis (optimized settings)
    analysis_prompt = """Analyze document and return JSON:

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
    
    print("\n1. Testing Document Analysis...")
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': analysis_prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.1,
                                       'top_p': 0.7,
                                       'max_tokens': 250
                                   }
                               }, timeout=25)
        
        end_time = time.time()
        analysis_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Analysis Time: {analysis_time:.2f} seconds")
            print(f"📝 Response: {ai_response[:200]}...")
        else:
            print(f"❌ Analysis Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Analysis Error: {e}")
        analysis_time = 999
    
    # Test requirements scoring (optimized settings)
    scoring_prompt = """Analyze document against requirements. Return ONLY JSON:

Document: User access logs with timestamps
Requirements:
1. Access Control - user authentication
2. Audit Trail - timestamp logging
3. Data Security - encryption

Return JSON:
{
  "analysis": [
    { "index": 1, "relevance": 0.0, "evidence": [""], "missing": [""] }
  ]
}"""
    
    print("\n2. Testing Requirements Scoring...")
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': scoring_prompt,
                                   'stream': False,
                                   'format': 'json',
                                   'options': {
                                       'temperature': 0.1,
                                       'top_p': 0.7,
                                       'max_tokens': 300
                                   }
                               }, timeout=20)
        
        end_time = time.time()
        scoring_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Scoring Time: {scoring_time:.2f} seconds")
            print(f"📝 Response: {ai_response[:200]}...")
        else:
            print(f"❌ Scoring Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Scoring Error: {e}")
        scoring_time = 999
    
    # Test recommendations (optimized settings)
    recommendations_prompt = """Provide 3 recommendations:

Analysis: {"compliance_status": "partially_compliant", "risk_level": "medium"}

Return:
1. [Recommendation 1]
2. [Recommendation 2] 
3. [Recommendation 3]"""
    
    print("\n3. Testing Recommendations...")
    start_time = time.time()
    
    try:
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': recommendations_prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.2,
                                       'top_p': 0.7,
                                       'max_tokens': 180
                                   }
                               }, timeout=15)
        
        end_time = time.time()
        recommendations_time = end_time - start_time
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print(f"✅ Recommendations Time: {recommendations_time:.2f} seconds")
            print(f"📝 Response: {ai_response[:200]}...")
        else:
            print(f"❌ Recommendations Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Recommendations Error: {e}")
        recommendations_time = 999
    
    # Summary
    total_time = analysis_time + scoring_time + recommendations_time
    print(f"\n{'='*50}")
    print(f"PERFORMANCE SUMMARY:")
    print(f"{'='*50}")
    print(f"Document Analysis: {analysis_time:.2f}s")
    print(f"Requirements Scoring: {scoring_time:.2f}s") 
    print(f"Recommendations: {recommendations_time:.2f}s")
    print(f"Total Time: {total_time:.2f}s")
    
    if total_time < 30:
        print("🎉 EXCELLENT: Ollama is very fast!")
    elif total_time < 60:
        print("✅ GOOD: Ollama is reasonably fast")
    else:
        print("⚠️ SLOW: Ollama needs more optimization")
    
    print(f"{'='*50}")

if __name__ == "__main__":
    test_pure_ollama_optimized()
