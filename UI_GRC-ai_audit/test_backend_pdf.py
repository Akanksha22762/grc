#!/usr/bin/env python3
"""
Test backend PDF endpoint
"""

import requests

def test_backend():
    """Test if backend is running"""
    
    # Test basic connectivity
    try:
        response = requests.get("http://127.0.0.1:8000/api/test-connection/", timeout=5)
        print(f"Backend status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Backend is running!")
        else:
            print("❌ Backend responded with error")
    except Exception as e:
        print(f"❌ Backend not accessible: {e}")
        return False
    
    # Test PDF endpoint
    try:
        url = "http://127.0.0.1:8000/api/checked-sections/pdf/1/015-3_1_ACCESS_CONTROL/AC-5_SEPARATION_OF_DUTIES/?task_id=default_task"
        print(f"\nTesting PDF endpoint: {url}")
        
        response = requests.get(url, timeout=10)
        print(f"PDF endpoint status: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type', 'unknown')}")
        print(f"X-Frame-Options: {response.headers.get('x-frame-options', 'not set')}")
        
        if response.status_code == 200:
            print("✅ PDF endpoint working!")
            if 'application/pdf' in response.headers.get('content-type', ''):
                print("✅ PDF content detected!")
                print(f"PDF size: {len(response.content)} bytes")
            else:
                print(f"⚠️ Not PDF content: {response.text[:100]}...")
        else:
            print(f"❌ PDF endpoint failed: {response.text}")
            
    except Exception as e:
        print(f"❌ PDF endpoint error: {e}")

if __name__ == "__main__":
    test_backend()
