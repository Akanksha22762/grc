#!/usr/bin/env python3
"""
Test script for the new upload framework with user-specific folders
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

from grc.routes.UploadFramework.new_upload_framework import upload_framework_file, get_processing_status, get_sections
from grc.routes.uploadNist.all_integrated_upload import create_user_folder, upload_pdf_and_extract_complete

def test_create_user_folder():
    """Test creating user-specific folders"""
    print("=== Testing User Folder Creation ===")
    
    try:
        # Test creating folder for user "test123"
        user_folder = create_user_folder("test123")
        print(f"✅ User folder created: {user_folder}")
        
        # Verify folder exists
        if os.path.exists(user_folder):
            print(f"✅ Folder exists: {user_folder}")
        else:
            print(f"❌ Folder does not exist: {user_folder}")
            
        return True
        
    except Exception as e:
        print(f"❌ Error creating user folder: {e}")
        return False

def test_upload_framework_endpoint():
    """Test the upload framework endpoint"""
    print("\n=== Testing Upload Framework Endpoint ===")
    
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
            'userid': 'test123'
        })
        request.FILES['file'] = test_file
        
        # Call the upload function
        response = upload_framework_file(request)
        
        if response.status_code == 200:
            print("✅ Upload endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ Task ID: {response_data.get('task_id')}")
            print(f"✅ User folder: {response_data.get('user_folder')}")
            return response_data.get('task_id')
        else:
            print(f"❌ Upload endpoint failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return None
            
    except Exception as e:
        print(f"❌ Error testing upload endpoint: {e}")
        return None

def test_processing_status(task_id):
    """Test getting processing status"""
    if not task_id:
        print("❌ No task ID provided for status test")
        return
        
    print(f"\n=== Testing Processing Status for Task: {task_id} ===")
    
    try:
        factory = RequestFactory()
        request = factory.get(f'/api/processing-status/{task_id}/')
        
        response = get_processing_status(request, task_id)
        
        if response.status_code == 200:
            print("✅ Processing status endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ Progress: {response_data.get('progress')}%")
            print(f"✅ Message: {response_data.get('message')}")
        else:
            print(f"❌ Processing status failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            
    except Exception as e:
        print(f"❌ Error testing processing status: {e}")

def test_get_sections(task_id):
    """Test getting sections"""
    if not task_id:
        print("❌ No task ID provided for sections test")
        return
        
    print(f"\n=== Testing Get Sections for Task: {task_id} ===")
    
    try:
        factory = RequestFactory()
        request = factory.get(f'/api/get-sections/{task_id}/')
        
        response = get_sections(request, task_id)
        
        if response.status_code == 200:
            print("✅ Get sections endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ Sections count: {len(response_data.get('sections', []))}")
        else:
            print(f"❌ Get sections failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            
    except Exception as e:
        print(f"❌ Error testing get sections: {e}")

def main():
    """Main test function"""
    print("🚀 Starting New Upload Framework Tests")
    print("=" * 50)
    
    # Test 1: User folder creation
    folder_success = test_create_user_folder()
    
    # Test 2: Upload endpoint
    task_id = test_upload_framework_endpoint()
    
    # Test 3: Processing status (if we have a task ID)
    if task_id:
        test_processing_status(task_id)
        test_get_sections(task_id)
    
    print("\n" + "=" * 50)
    print("🏁 Test completed!")
    
    if folder_success and task_id:
        print("✅ All tests passed!")
    else:
        print("❌ Some tests failed!")

if __name__ == "__main__":
    main()
