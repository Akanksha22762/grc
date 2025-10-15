#!/usr/bin/env python3
"""
Simple test to see what's happening with the upload
"""

import requests
import os

def test_upload_simple():
    """Test upload with minimal data"""
    
    # Create a simple test file
    with open("test_simple.txt", "wb") as f:
        f.write(b"Simple test file content")
    
    try:
        # Test the upload
        files = {
            'file': ('test_simple.txt', open('test_simple.txt', 'rb'), 'text/plain')
        }
        data = {
            'policy_id': '2015',
            'subpolicy_id': '',
            'document_type': 'evidence'
        }
        
        print(f"🧪 Testing simple upload...")
        
        response = requests.post(
            f"http://localhost:8000/api/ai-audit/2075/upload-document/",
            files=files,
            data=data
        )
        
        print(f"📊 Response Status: {response.status_code}")
        print(f"📄 Response Content: {response.text}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up
        if os.path.exists("test_simple.txt"):
            os.remove("test_simple.txt")

if __name__ == "__main__":
    test_upload_simple()