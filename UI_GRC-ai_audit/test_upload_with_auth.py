#!/usr/bin/env python3
"""
Test upload with authentication to see the exact error
"""

import requests
import os
import json

def test_upload_with_auth():
    """Test upload with authentication"""
    
    # First, let's try to get a session by logging in
    session = requests.Session()
    
    # Try to login (this might not work without proper credentials)
    login_data = {
        'username': 'admin',  # or whatever your admin username is
        'password': 'admin'   # or whatever your admin password is
    }
    
    try:
        # Try to login
        login_response = session.post('http://localhost:8000/api/login/', data=login_data)
        print(f"Login response: {login_response.status_code}")
        print(f"Login response content: {login_response.text[:200]}")
        
        # Create test file
        test_file_content = b"This is a test document for AI audit processing."
        with open("test_upload_auth.xlsx", "wb") as f:
            test_file_content = b"PK\x03\x04\x14\x00\x00\x00\x08\x00" + test_file_content  # Make it look like an Excel file
            f.write(test_file_content)
        
        # Test the upload
        files = {
            'file': ('compliance_all_policies.xlsx', open('test_upload_auth.xlsx', 'rb'), 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        }
        data = {
            'policy_id': '2015',  # Human Resources - Disciplinary process
            'subpolicy_id': '',
            'document_type': 'evidence',
            'external_source': 'manual'
        }
        
        print(f"\n🧪 Testing upload for audit 2075")
        print(f"📁 File: compliance_all_policies.xlsx")
        print(f"📋 Data: {data}")
        
        response = session.post(
            f"http://localhost:8000/api/ai-audit/2075/upload-document/",
            files=files,
            data=data
        )
        
        print(f"📊 Response Status: {response.status_code}")
        print(f"📄 Response Content: {response.text}")
        
        if response.status_code == 200:
            print("✅ Upload successful!")
            result = response.json()
            print(f"📋 Result: {json.dumps(result, indent=2)}")
        else:
            print("❌ Upload failed!")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up
        if os.path.exists("test_upload_auth.xlsx"):
            os.remove("test_upload_auth.xlsx")

if __name__ == "__main__":
    test_upload_with_auth()
