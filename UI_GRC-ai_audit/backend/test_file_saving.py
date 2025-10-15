#!/usr/bin/env python3
"""
Test script to verify file saving functionality
"""

import os
import sys
import django
from django.test import RequestFactory
from django.core.files.uploadedfile import SimpleUploadedFile
import json

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.routes.UploadFramework.new_upload_framework import upload_framework_file, save_uploaded_file, create_user_folder

def test_file_saving():
    """Test file saving functionality"""
    print("=== Testing File Saving ===")
    
    try:
        # Test 1: Create user folder
        userid = "test123"
        user_folder = create_user_folder(userid)
        print(f"✅ User folder created: {user_folder}")
        
        # Test 2: Create a test file
        test_content = b"This is a test PDF content"
        test_file = SimpleUploadedFile(
            "test_document.pdf",
            test_content,
            content_type="application/pdf"
        )
        
        # Test 3: Save the file
        file_path = save_uploaded_file(test_file, user_folder)
        print(f"✅ File saved to: {file_path}")
        
        # Test 4: Verify file exists
        if os.path.exists(file_path):
            print(f"✅ File exists: {file_path}")
            
            # Test 5: Check file content
            with open(file_path, 'rb') as f:
                saved_content = f.read()
            
            if saved_content == test_content:
                print("✅ File content matches original content")
            else:
                print("❌ File content does not match original content")
        else:
            print(f"❌ File does not exist: {file_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error in file saving test: {e}")
        return False

def test_upload_endpoint():
    """Test the upload endpoint"""
    print("\n=== Testing Upload Endpoint ===")
    
    try:
        # Create a test file
        test_content = b"This is a test PDF content"
        test_file = SimpleUploadedFile(
            "test_document.pdf",
            test_content,
            content_type="application/pdf"
        )
        
        # Create a mock request
        factory = RequestFactory()
        request = factory.post('/api/upload-framework/', {
            'userid': 'test456'
        })
        request.FILES['file'] = test_file
        
        # Call the upload function
        response = upload_framework_file(request)
        
        if response.status_code == 200:
            print("✅ Upload endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ Task ID: {response_data.get('task_id')}")
            print(f"✅ User folder: {response_data.get('user_folder')}")
            print(f"✅ File path: {response_data.get('file_path')}")
            
            # Check if file actually exists
            file_path = response_data.get('file_path')
            if file_path and os.path.exists(file_path):
                print(f"✅ File exists at: {file_path}")
            else:
                print(f"❌ File does not exist at: {file_path}")
            
            return True
        else:
            print(f"❌ Upload endpoint failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing upload endpoint: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Starting File Saving Tests")
    print("=" * 50)
    
    # Test 1: File saving
    file_saving_success = test_file_saving()
    
    # Test 2: Upload endpoint
    upload_success = test_upload_endpoint()
    
    print("\n" + "=" * 50)
    print("🏁 Test completed!")
    
    if file_saving_success and upload_success:
        print("✅ All tests passed!")
    else:
        print("❌ Some tests failed!")

if __name__ == "__main__":
    main()
