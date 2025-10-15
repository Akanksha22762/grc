#!/usr/bin/env python3
"""
Test script to verify the new sections endpoint works with user folders
"""

import os
import sys
import django
from django.test import RequestFactory
import json

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.routes.UploadFramework.new_upload_framework import get_sections_by_user, list_user_folders, get_sections_from_user_folder

def test_list_user_folders():
    """Test listing user folders"""
    print("=== Testing List User Folders ===")
    
    try:
        factory = RequestFactory()
        request = factory.get('/api/list-user-folders/')
        
        response = list_user_folders(request)
        
        if response.status_code == 200:
            print("✅ List user folders endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ User folders: {response_data.get('user_folders')}")
            print(f"✅ Total users: {response_data.get('total_users')}")
            return response_data.get('user_folders', [])
        else:
            print(f"❌ List user folders failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return []
            
    except Exception as e:
        print(f"❌ Error testing list user folders: {e}")
        return []

def test_get_sections_by_user(userid):
    """Test getting sections for a specific user"""
    print(f"\n=== Testing Get Sections for User: {userid} ===")
    
    try:
        factory = RequestFactory()
        request = factory.get(f'/api/get-sections-by-user/{userid}/')
        
        response = get_sections_by_user(request, userid)
        
        if response.status_code == 200:
            print("✅ Get sections by user endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ User ID: {response_data.get('userid')}")
            print(f"✅ Total sections: {response_data.get('total_sections')}")
            
            sections = response_data.get('sections', [])
            if sections:
                print("✅ Sections found:")
                for i, section in enumerate(sections[:5]):  # Show first 5 sections
                    print(f"  {i+1}. {section.get('title', 'No title')}")
                if len(sections) > 5:
                    print(f"  ... and {len(sections) - 5} more sections")
            else:
                print("⚠️  No sections found")
            
            return True
        else:
            print(f"❌ Get sections by user failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing get sections by user: {e}")
        return False

def test_get_sections_from_user_folder(userid):
    """Test the direct function to get sections from user folder"""
    print(f"\n=== Testing Direct Function for User: {userid} ===")
    
    try:
        sections = get_sections_from_user_folder(userid)
        
        if sections:
            print(f"✅ Found {len(sections)} sections")
            print("✅ First few sections:")
            for i, section in enumerate(sections[:3]):  # Show first 3 sections
                print(f"  {i+1}. {section.get('title', 'No title')}")
                print(f"     Folder: {section.get('folder', 'No folder')}")
                print(f"     Level: {section.get('level', 'No level')}")
        else:
            print("⚠️  No sections found")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing direct function: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Starting Sections Endpoint Tests")
    print("=" * 50)
    
    # Test 1: List user folders
    user_folders = test_list_user_folders()
    
    # Test 2: Test with user "1" (which we know exists)
    if user_folders:
        test_user = user_folders[0]  # Use the first available user
        print(f"\nUsing test user: {test_user}")
        
        # Test 3: Get sections by user
        sections_success = test_get_sections_by_user(test_user)
        
        # Test 4: Test direct function
        direct_success = test_get_sections_from_user_folder(test_user)
        
        print("\n" + "=" * 50)
        print("🏁 Test completed!")
        
        if sections_success and direct_success:
            print("✅ All tests passed!")
        else:
            print("❌ Some tests failed!")
    else:
        print("⚠️  No user folders found to test with")

if __name__ == "__main__":
    main()
