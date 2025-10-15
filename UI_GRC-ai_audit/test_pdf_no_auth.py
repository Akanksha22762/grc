#!/usr/bin/env python3
"""
Test PDF endpoint without authentication
"""

import requests

def test_pdf_no_auth():
    """Test PDF endpoint without authentication"""
    
    # Test the PDF endpoint directly
    url = "http://127.0.0.1:8000/api/checked-sections/pdf/1/015-3_1_ACCESS_CONTROL/AC-1_POLICY_AND_PROCEDURES/?task_id=default_task"
    
    print(f"Testing PDF endpoint without auth: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type', 'unknown')}")
        print(f"X-Frame-Options: {response.headers.get('x-frame-options', 'not set')}")
        
        if response.status_code == 200:
            print("✅ PDF endpoint working without authentication!")
            if 'application/pdf' in response.headers.get('content-type', ''):
                print("✅ PDF content detected!")
                print(f"PDF size: {len(response.content)} bytes")
            else:
                print(f"⚠️ Not PDF content: {response.text[:100]}...")
        elif response.status_code == 401:
            print("❌ Still requires authentication")
        else:
            print(f"❌ Unexpected status: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_pdf_no_auth()
