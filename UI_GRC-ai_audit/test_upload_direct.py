#!/usr/bin/env python3
"""
Test upload directly to see the exact error
"""

import requests
import os
import json

def test_upload_direct():
    """Test upload with the exact same parameters as the frontend"""
    
    # Test data matching the frontend request
    audit_id = "2075"
    test_file_content = b"This is a test document for AI audit processing."
    
    # Create a test file
    with open("test_upload.xlsx", "wb") as f:
        f.write(test_file_content)
    
    try:
        # Test the upload with the same parameters as frontend
        files = {
            'file': ('compliance_all_policies.xlsx', open('test_upload.xlsx', 'rb'), 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        }
        data = {
            'policy_id': '2015',  # Human Resources - Disciplinary process
            'subpolicy_id': '',
            'document_type': 'evidence',
            'external_source': 'manual'
        }
        
        print(f"🧪 Testing upload for audit {audit_id}")
        print(f"📁 File: compliance_all_policies.xlsx")
        print(f"📋 Data: {data}")
        
        response = requests.post(
            f"http://localhost:8000/api/ai-audit/{audit_id}/upload-document/",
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
        if os.path.exists("test_upload.xlsx"):
            os.remove("test_upload.xlsx")

if __name__ == "__main__":
    test_upload_direct()
