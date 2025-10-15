#!/usr/bin/env python3
"""
Test script to verify the audit fix
"""
import requests
import json

def test_audit_endpoint():
    """Test that the audit endpoint works"""
    print("🧪 Testing Audit Endpoint...")
    
    try:
        # Test the audit details endpoint
        response = requests.get("http://localhost:8000/api/audits/1092/task-details/", timeout=10)
        
        print(f"Audit Details Response Status: {response.status_code}")
        print(f"Audit Details Response: {response.text[:200]}...")
        
        if response.status_code == 200:
            print("✅ Audit endpoint working correctly!")
            return True
        else:
            print("❌ Audit endpoint failed")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_ai_processing_endpoint():
    """Test that the AI processing endpoint works"""
    print("\n🧪 Testing AI Processing Endpoint...")
    
    try:
        # Test the AI processing endpoint (should return authentication required)
        response = requests.post("http://localhost:8000/api/ai-audit/1092/start-processing/", 
                               json={}, timeout=10)
        
        print(f"AI Processing Response Status: {response.status_code}")
        print(f"AI Processing Response: {response.text}")
        
        if response.status_code == 401:  # Authentication required is expected
            print("✅ AI processing endpoint working correctly (auth required)!")
            return True
        elif response.status_code == 200:
            print("✅ AI processing endpoint working correctly!")
            return True
        else:
            print("❌ AI processing endpoint failed")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Audit Fix...")
    print("=" * 50)
    
    audit_success = test_audit_endpoint()
    ai_success = test_ai_processing_endpoint()
    
    if audit_success and ai_success:
        print("\n🎉 All tests passed!")
        print("The 'Audit not found' error should be fixed now.")
        print("The frontend will use audit ID 1092 as default.")
    else:
        print("\n❌ Some tests failed!")
        print("Please check the backend logs for errors.")
