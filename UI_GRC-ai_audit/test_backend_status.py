#!/usr/bin/env python3
"""
Test if backend is running and what errors we get
"""

import requests
import json

def test_backend_status():
    """Test if backend is running and accessible"""
    try:
        print("🔍 Testing backend status...")
        
        # Test basic endpoint
        response = requests.get("http://localhost:8000/api/policies/")
        print(f"📊 Policies endpoint status: {response.status_code}")
        
        # Test audit endpoint
        response = requests.get("http://localhost:8000/api/audits/2075/task-details/")
        print(f"📊 Audit endpoint status: {response.status_code}")
        
        # Test upload endpoint (should fail with auth, but we can see the error)
        files = {'file': ('test.txt', b'test content', 'text/plain')}
        data = {'policy_id': '2015', 'document_type': 'evidence'}
        
        response = requests.post(
            "http://localhost:8000/api/ai-audit/2075/upload-document/",
            files=files,
            data=data
        )
        print(f"📊 Upload endpoint status: {response.status_code}")
        print(f"📄 Upload response: {response.text[:200]}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_backend_status()
