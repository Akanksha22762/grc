#!/usr/bin/env python3
"""
Simple test for AI processing button functionality
"""
import requests
import json

# Configuration
BASE_URL = "http://localhost:8000"

def test_ai_processing_button():
    """Test the AI processing button functionality"""
    print("🧪 Testing AI Processing Button...")
    
    # Test data
    test_audit_id = "1092"
    
    # First, get a JWT token
    login_data = {
        "username": "admin",
        "password": "admin123",
        "login_type": "username"
    }
    
    print("🔐 Attempting to login...")
    try:
        login_response = requests.post(f"{BASE_URL}/api/jwt/login/", json=login_data, timeout=10)
        
        if login_response.status_code != 200:
            print(f"❌ Login failed: {login_response.status_code}")
            print(f"Response: {login_response.text}")
            return False
        
        login_data = login_response.json()
        token = login_data.get('access_token')
        
        if not token:
            print("❌ No access token received")
            return False
        
        print("✅ Login successful")
        
        # Test AI processing endpoint
        headers = {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }
        
        print(f"🤖 Testing AI processing for audit {test_audit_id}...")
        ai_response = requests.post(
            f"{BASE_URL}/api/ai-audit/{test_audit_id}/start-processing/",
            headers=headers,
            timeout=30
        )
        
        print(f"AI Processing Response Status: {ai_response.status_code}")
        print(f"AI Processing Response: {ai_response.text}")
        
        if ai_response.status_code == 200:
            print("✅ AI processing button working correctly!")
            return True
        else:
            print("❌ AI processing button failed")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing AI Processing Button...")
    print("=" * 50)
    
    success = test_ai_processing_button()
    
    if success:
        print("\n🎉 AI Processing Button Test PASSED!")
        print("The button should work correctly in the frontend.")
    else:
        print("\n❌ AI Processing Button Test FAILED!")
        print("Please check the backend logs for errors.")
