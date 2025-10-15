#!/usr/bin/env python3
"""
Minimal test script to verify the PDF endpoint is working
"""

import requests

def test_minimal_pdf():
    """Test with a minimal URL"""
    
    # Test with a shorter control ID first
    url = "http://127.0.0.1:8000/api/checked-sections/pdf/1/015-3_1_ACCESS_CONTROL/AC-1/?task_id=default_task"
    
    print(f"Testing minimal URL: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            print("✅ Success!")
            if 'application/pdf' in response.headers.get('content-type', ''):
                print("✅ PDF content detected!")
            else:
                print(f"Content: {response.text[:100]}...")
        else:
            print(f"❌ Failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_minimal_pdf()
