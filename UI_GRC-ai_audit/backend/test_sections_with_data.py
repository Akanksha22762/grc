#!/usr/bin/env python3
"""
Test script to verify the sections endpoint works with test data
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

from grc.routes.UploadFramework.new_upload_framework import get_sections_by_user, get_sections_from_user_folder

def test_sections_with_data():
    """Test getting sections with the test data"""
    print("=== Testing Sections with Test Data ===")
    
    try:
        # Test with user "test_sections"
        userid = "test_sections"
        
        # Test 1: Direct function call
        print(f"\n--- Testing Direct Function for User: {userid} ---")
        sections = get_sections_from_user_folder(userid)
        
        if sections:
            print(f"✅ Found {len(sections)} sections")
            print("✅ First 5 sections:")
            for i, section in enumerate(sections[:5]):
                print(f"  {i+1}. {section.get('title', 'No title')}")
                print(f"     Folder: {section.get('folder', 'No folder')}")
                print(f"     Level: {section.get('level', 'No level')}")
                print(f"     Content length: {len(section.get('content', ''))} chars")
        else:
            print("❌ No sections found")
        
        # Test 2: API endpoint call
        print(f"\n--- Testing API Endpoint for User: {userid} ---")
        factory = RequestFactory()
        request = factory.get(f'/api/get-sections-by-user/{userid}/')
        
        response = get_sections_by_user(request, userid)
        
        if response.status_code == 200:
            print("✅ API endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ User ID: {response_data.get('userid')}")
            print(f"✅ Total sections: {response_data.get('total_sections')}")
            
            sections = response_data.get('sections', [])
            if sections:
                print("✅ First 3 sections from API:")
                for i, section in enumerate(sections[:3]):
                    print(f"  {i+1}. {section.get('title', 'No title')}")
                    print(f"     Folder: {section.get('folder', 'No folder')}")
                    print(f"     Level: {section.get('level', 'No level')}")
            else:
                print("⚠️  No sections found in API response")
            
            return True
        else:
            print(f"❌ API endpoint failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing sections with data: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🚀 Starting Sections with Data Test")
    print("=" * 50)
    
    success = test_sections_with_data()
    
    print("\n" + "=" * 50)
    print("🏁 Test completed!")
    
    if success:
        print("✅ Test passed!")
    else:
        print("❌ Test failed!")

if __name__ == "__main__":
    main()
