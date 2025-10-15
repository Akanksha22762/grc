#!/usr/bin/env python3
"""
Test script to verify the new PDF endpoint is working
"""

import requests
import json

# Test configuration
BASE_URL = "http://127.0.0.1:8000"
USER_ID = "1"
SECTION_FOLDER = "3.1_ACCESS_CONTROL"
CONTROL_ID = "AC-1"
TASK_ID = "default_task"

def test_pdf_endpoint():
    """Test the new PDF endpoint"""
    
    # Test URL
    url = f"{BASE_URL}/api/checked-sections/pdf/{USER_ID}/{SECTION_FOLDER}/{CONTROL_ID}/?task_id={TASK_ID}"
    
    print(f"Testing PDF endpoint: {url}")
    
    try:
        # Make the request
        response = requests.get(url, timeout=10)
        
        print(f"Response status: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            print("✅ PDF endpoint is working!")
            print(f"Content-Type: {response.headers.get('content-type', 'unknown')}")
            print(f"Content-Length: {response.headers.get('content-length', 'unknown')}")
            
            # Check if it's actually a PDF
            if 'application/pdf' in response.headers.get('content-type', ''):
                print("✅ Response is a valid PDF!")
            else:
                print("⚠️ Response is not a PDF, might be JSON error message")
                print(f"Response content: {response.text[:200]}...")
        else:
            print(f"❌ PDF endpoint failed with status {response.status_code}")
            print(f"Response content: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def test_checked_sections_info():
    """Test getting checked sections info"""
    
    url = f"{BASE_URL}/api/checked-sections/get-checked-sections/{USER_ID}/?task_id={TASK_ID}"
    
    print(f"\nTesting checked sections info: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        
        print(f"Response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Checked sections info retrieved successfully!")
            print(f"Data: {json.dumps(data, indent=2)}")
        else:
            print(f"❌ Failed to get checked sections info: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🧪 Testing PDF Endpoint")
    print("=" * 50)
    
    test_checked_sections_info()
    test_pdf_endpoint()
    
    print("\n" + "=" * 50)
    print("Test completed!")
