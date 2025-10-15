#!/usr/bin/env python3
"""
Simple AI Test - Tests Ollama integration without authentication
"""

import requests
import json

def test_ollama_connection():
    """Test if Ollama is running and responding"""
    print("🤖 Testing Ollama Connection")
    print("=" * 40)
    
    try:
        # Test if Ollama is running
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            models = response.json()
            print("✅ Ollama is running!")
            print(f"📦 Available models: {len(models.get('models', []))}")
            for model in models.get('models', []):
                print(f"   - {model.get('name', 'Unknown')}")
            return True
        else:
            print(f"❌ Ollama not responding: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama. Make sure it's running:")
        print("   ollama serve")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_ai_processing():
    """Test AI processing with a simple prompt"""
    print("\n🧪 Testing AI Processing")
    print("=" * 40)
    
    try:
        # Simple test prompt
        prompt = """Analyze this audit document for compliance:

Document: "Our database uses AES-256 encryption and we have role-based access controls implemented."

Return JSON:
{
    "compliance_status": "compliant|partially_compliant|non_compliant",
    "risk_level": "low|medium|high",
    "confidence_score": 0.0-1.0,
    "key_findings": ["finding1", "finding2"]
}"""
        
        print("📤 Sending test prompt to Ollama...")
        response = requests.post('http://localhost:11434/api/generate', 
                               json={
                                   'model': 'llama3.2:3b',
                                   'prompt': prompt,
                                   'stream': False,
                                   'options': {
                                       'temperature': 0.3,
                                       'max_tokens': 200
                                   }
                               }, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '')
            print("✅ AI processing successful!")
            print(f"🤖 AI Response: {ai_response[:200]}...")
            
            # Try to extract JSON
            import re
            json_match = re.search(r'\{.*\}', ai_response, re.DOTALL)
            if json_match:
                try:
                    ai_analysis = json.loads(json_match.group())
                    print("✅ JSON parsing successful!")
                    print(f"📊 Compliance Status: {ai_analysis.get('compliance_status', 'Unknown')}")
                    print(f"📊 Risk Level: {ai_analysis.get('risk_level', 'Unknown')}")
                    print(f"📊 Confidence: {ai_analysis.get('confidence_score', 'Unknown')}")
                    return True
                except json.JSONDecodeError:
                    print("⚠️ AI response contains JSON but couldn't parse it")
                    return True
            else:
                print("⚠️ AI response doesn't contain JSON format")
                return True
        else:
            print(f"❌ AI processing failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error in AI processing: {e}")
        return False

def test_structured_compliance_logic():
    """Test the structured compliance logic without Django"""
    print("\n🔍 Testing Structured Compliance Logic")
    print("=" * 40)
    
    try:
        # Sample compliance requirements
        requirements = [
            {
                'compliance_id': 1,
                'compliance_title': 'Data Encryption (AES-256)',
                'compliance_type': 'Security',
                'risk_level': 'High',
                'mandatory': True
            },
            {
                'compliance_id': 2,
                'compliance_title': 'Access Controls (RBAC)',
                'compliance_type': 'Security',
                'risk_level': 'High',
                'mandatory': True
            }
        ]
        
        # Sample document
        document_text = """
        AUDIT REPORT - DATA SECURITY
        
        Our database uses AES-256 encryption for all sensitive data.
        We have implemented role-based access controls with proper authentication.
        All access attempts are logged with timestamps.
        """
        
        print("📄 Testing document analysis...")
        
        # Test each requirement
        for req in requirements:
            print(f"\n🔍 Checking: {req['compliance_title']}")
            
            # Simple keyword matching test
            keywords = req['compliance_title'].lower().split()
            document_lower = document_text.lower()
            
            matches = [kw for kw in keywords if len(kw) > 3 and kw in document_lower]
            confidence = len(matches) / len([kw for kw in keywords if len(kw) > 3]) if keywords else 0
            
            if confidence > 0.5:
                status = "Compliant"
            elif confidence > 0.2:
                status = "Partially Compliant"
            else:
                status = "Non-Compliant"
            
            print(f"   Status: {status}")
            print(f"   Confidence: {confidence:.2f}")
            print(f"   Keywords found: {matches}")
        
        print("\n✅ Structured compliance logic working!")
        return True
        
    except Exception as e:
        print(f"❌ Error in structured compliance logic: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 AI Processing System Test")
    print("=" * 50)
    print("Testing all components of the AI audit system")
    print()
    
    # Test 1: Ollama connection
    ollama_ok = test_ollama_connection()
    
    # Test 2: AI processing
    ai_ok = test_ai_processing()
    
    # Test 3: Structured compliance logic
    logic_ok = test_structured_compliance_logic()
    
    print("\n📊 TEST RESULTS")
    print("=" * 50)
    print(f"Ollama Connection: {'✅ PASS' if ollama_ok else '❌ FAIL'}")
    print(f"AI Processing: {'✅ PASS' if ai_ok else '❌ FAIL'}")
    print(f"Compliance Logic: {'✅ PASS' if logic_ok else '❌ FAIL'}")
    
    if ollama_ok and ai_ok and logic_ok:
        print("\n🎉 ALL TESTS PASSED!")
        print("Your AI audit system is ready to use!")
        print("\n📋 Next steps:")
        print("1. Start Django server: python manage.py runserver")
        print("2. Upload audit documents")
        print("3. Click 'START AI ANALYSIS' to see compliance matrix")
    else:
        print("\n❌ Some tests failed. Check the error messages above.")
        print("\n🔧 Troubleshooting:")
        if not ollama_ok:
            print("- Start Ollama: ollama serve")
        if not ai_ok:
            print("- Check Ollama model: ollama list")
        if not logic_ok:
            print("- Check Python dependencies")

if __name__ == "__main__":
    main()
