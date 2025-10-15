#!/usr/bin/env python3
"""
Test script to upload a real PDF file and test the complete flow
"""

import os
import sys
import django
from django.test import RequestFactory
from django.core.files.uploadedfile import SimpleUploadedFile
import json
import shutil

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.routes.UploadFramework.new_upload_framework import upload_framework_file, get_sections_by_user

def test_real_upload():
    """Test uploading a real PDF file"""
    print("=== Testing Real PDF Upload ===")
    
    try:
        # Check if we have a real PDF file to test with
        test_pdf_path = os.path.join(os.path.dirname(__file__), 'MEDIA_ROOT', 'upload_default', 'NIST.SP.800-53r5.pdf')
        
        if not os.path.exists(test_pdf_path):
            print(f"❌ Test PDF not found at: {test_pdf_path}")
            return False
        
        print(f"✅ Found test PDF: {test_pdf_path}")
        
        # Read the PDF file
        with open(test_pdf_path, 'rb') as f:
            pdf_content = f.read()
        
        # Create a SimpleUploadedFile
        test_file = SimpleUploadedFile(
            "NIST.SP.800-53r5.pdf",
            pdf_content,
            content_type="application/pdf"
        )
        
        # Create a mock request
        factory = RequestFactory()
        request = factory.post('/api/upload-framework/', {
            'userid': 'test_real'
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
                
                # Wait a bit for processing to start
                import time
                print("⏳ Waiting 5 seconds for processing to start...")
                time.sleep(5)
                
                # Test getting sections
                print("\n=== Testing Get Sections ===")
                sections_request = factory.get(f'/api/get-sections-by-user/test_real/')
                sections_response = get_sections_by_user(sections_request, 'test_real')
                
                if sections_response.status_code == 200:
                    print("✅ Get sections successful")
                    sections_data = json.loads(sections_response.content)
                    print(f"✅ Total sections: {sections_data.get('total_sections')}")
                else:
                    print(f"❌ Get sections failed: {sections_response.status_code}")
                    print(f"❌ Response: {sections_response.content}")
                
                return True
            else:
                print(f"❌ File does not exist at: {file_path}")
                return False
        else:
            print(f"❌ Upload endpoint failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing real upload: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🚀 Starting Real Upload Test")
    print("=" * 50)
    
    success = test_real_upload()
    
    print("\n" + "=" * 50)
    print("🏁 Test completed!")
    
    if success:
        print("✅ Test passed!")
    else:
        print("❌ Test failed!")

if __name__ == "__main__":
    main()
