#!/usr/bin/env python3
"""
Simple test script to verify the PDF endpoint is working
"""

import requests
import json

# Test configuration
BASE_URL = "http://127.0.0.1:8000"
USER_ID = "1"
SECTION_FOLDER = "015-3_1_ACCESS_CONTROL"
CONTROL_ID = "AC-5_SEPARATION_OF_DUTIES"
TASK_ID = "default_task"

def test_pdf_endpoint():
    """Test the new PDF endpoint"""
    
    # Test URL - using URL encoding for special characters
    import urllib.parse
    encoded_section = urllib.parse.quote(SECTION_FOLDER)
    encoded_control = urllib.parse.quote(CONTROL_ID)
    
    url = f"{BASE_URL}/api/checked-sections/pdf/{USER_ID}/{encoded_section}/{encoded_control}/?task_id={TASK_ID}"
    
    print(f"Testing PDF endpoint: {url}")
    print(f"Original section folder: {SECTION_FOLDER}")
    print(f"Encoded section folder: {encoded_section}")
    print(f"Original control ID: {CONTROL_ID}")
    print(f"Encoded control ID: {encoded_control}")
    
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
                print(f"PDF size: {len(response.content)} bytes")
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

def test_simple_endpoint():
    """Test a simple endpoint to verify server is working"""
    
    url = f"{BASE_URL}/api/test-connection/"
    print(f"\nTesting simple endpoint: {url}")
    
    try:
        response = requests.get(url, timeout=5)
        print(f"Simple endpoint status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Server is responding!")
        else:
            print(f"⚠️ Server responded with status {response.status_code}")
    except Exception as e:
        print(f"❌ Server test failed: {e}")

if __name__ == "__main__":
    print("🧪 Testing PDF Endpoint")
    print("=" * 50)
    
    test_simple_endpoint()
    test_pdf_endpoint()
    
    print("\n" + "=" * 50)
    print("Test completed!")
