#!/usr/bin/env python3
"""
Debug script to test upload and see detailed error messages
"""

import requests
import os
import json

def test_upload_debug():
    """Test upload with detailed debugging"""
    
    # Test data
    audit_id = "2075"
    test_file_content = b"This is a test document for AI audit processing."
    
    # Create a test file
    with open("test_debug.txt", "wb") as f:
        f.write(test_file_content)
    
    try:
        # Test the upload
        files = {
            'file': ('test_debug.txt', open('test_debug.txt', 'rb'), 'text/plain')
        }
        data = {
            'policy_id': '2001',
            'subpolicy_id': '',
            'document_type': 'evidence'
        }
        
        print(f"🧪 Testing upload for audit {audit_id}")
        print(f"📁 File: test_debug.txt")
        print(f"📋 Data: {data}")
        
        # First, let's test if the audit exists
        print("\n🔍 Testing audit existence...")
        try:
            audit_response = requests.get(f"http://localhost:8000/api/audits/{audit_id}/task-details/")
            print(f"📊 Audit check status: {audit_response.status_code}")
            if audit_response.status_code == 200:
                audit_data = audit_response.json()
                print(f"📋 Audit data: {json.dumps(audit_data, indent=2)}")
            else:
                print(f"❌ Audit check failed: {audit_response.text}")
        except Exception as e:
            print(f"❌ Audit check error: {e}")
        
        # Now test the upload
        print("\n🔍 Testing document upload...")
        response = requests.post(
            f"http://localhost:8000/api/ai-audit/{audit_id}/upload-document/",
            files=files,
            data=data
        )
        
        print(f"📊 Upload response status: {response.status_code}")
        print(f"📄 Upload response content: {response.text}")
        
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
        if os.path.exists("test_debug.txt"):
            os.remove("test_debug.txt")

if __name__ == "__main__":
    test_upload_debug()
