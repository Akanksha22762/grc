#!/usr/bin/env python3
"""
Test script for AI processing endpoint
"""
import requests
import json

# Configuration
BASE_URL = "http://localhost:8000"
AUDIT_ID = "1"  # Replace with actual audit ID

def test_ai_processing_endpoint():
    """Test the AI processing endpoint"""
    
    # First, get a JWT token (you'll need to replace with actual credentials)
    login_data = {
        "username": "admin",  # Replace with actual username
        "password": "admin",  # Replace with actual password
        "login_type": "username"
    }
    
    print("🔐 Attempting to login...")
    login_response = requests.post(f"{BASE_URL}/api/jwt/login/", json=login_data)
    
    if login_response.status_code != 200:
        print(f"❌ Login failed: {login_response.status_code}")
        print(f"Response: {login_response.text}")
        return
    
    login_data = login_response.json()
    if login_data.get('status') != 'success':
        print(f"❌ Login failed: {login_data.get('message')}")
        return
    
    access_token = login_data.get('access_token')
    print(f"✅ Login successful! Token: {access_token[:20]}...")
    
    # Now test the AI processing endpoint
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    processing_data = {
        "processing_options": {
            "enable_compliance_mapping": True,
            "enable_risk_assessment": True,
            "enable_recommendations": True
        }
    }
    
    print(f"🚀 Testing AI processing endpoint for audit {AUDIT_ID}...")
    response = requests.post(
        f"{BASE_URL}/api/ai-audit/{AUDIT_ID}/start-processing/",
        json=processing_data,
        headers=headers
    )
    
    print(f"📊 Response Status: {response.status_code}")
    print(f"📊 Response Headers: {dict(response.headers)}")
    print(f"📊 Response Body: {response.text}")
    
    if response.status_code == 200:
        print("✅ AI processing endpoint test successful!")
    else:
        print(f"❌ AI processing endpoint test failed: {response.status_code}")
        
        # Try to parse error response
        try:
            error_data = response.json()
            print(f"Error details: {json.dumps(error_data, indent=2)}")
        except:
            print(f"Raw error response: {response.text}")

if __name__ == "__main__":
    test_ai_processing_endpoint()
