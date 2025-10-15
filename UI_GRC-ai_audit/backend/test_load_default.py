#!/usr/bin/env python3
"""
Test script to verify load default data functionality
"""

import os
import sys
import django
import json

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.routes.UploadFramework.new_upload_framework import get_sections_from_main_default, load_default_data
from django.test import RequestFactory

def test_main_default_sections():
    """Test reading sections from main_default folder"""
    print("=== Testing Main Default Sections Reading ===")
    
    try:
        sections = get_sections_from_main_default()
        
        print(f"✅ Found {len(sections)} sections in main_default folder")
        
        # Check if sections have subsections (extracted controls)
        sections_with_controls = 0
        total_controls = 0
        
        for section in sections:
            if section.get('subsections'):
                sections_with_controls += 1
                total_controls += len(section['subsections'])
                print(f"  📁 {section['title']}: {len(section['subsections'])} controls")
                
                # Show first few controls as examples
                for i, control in enumerate(section['subsections'][:3]):
                    print(f"    - {control['title']} ({control.get('control_id', 'N/A')})")
                if len(section['subsections']) > 3:
                    print(f"    ... and {len(section['subsections']) - 3} more")
        
        print(f"\n📊 Summary:")
        print(f"  - Total sections: {len(sections)}")
        print(f"  - Sections with controls: {sections_with_controls}")
        print(f"  - Total controls: {total_controls}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing main default sections: {e}")
        return False

def test_load_default_endpoint():
    """Test the load default data endpoint"""
    print("\n=== Testing Load Default Data Endpoint ===")
    
    try:
        factory = RequestFactory()
        request = factory.post('/api/load-default-data/')
        
        response = load_default_data(request)
        
        if response.status_code == 200:
            print("✅ Load default endpoint successful")
            response_data = json.loads(response.content)
            print(f"✅ Task ID: {response_data.get('task_id')}")
            print(f"✅ Total sections: {response_data.get('total_sections')}")
            print(f"✅ Source: {response_data.get('source')}")
            return True
        else:
            print(f"❌ Load default endpoint failed: {response.status_code}")
            print(f"❌ Response: {response.content}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing load default endpoint: {e}")
        return False

def main():
    """Main test function"""
    print("🔍 Testing Load Default Data Functionality")
    print("=" * 50)
    
    # Test 1: Reading sections from main_default folder
    sections_success = test_main_default_sections()
    
    # Test 2: Testing the endpoint
    endpoint_success = test_load_default_endpoint()
    
    print("\n" + "=" * 50)
    if sections_success and endpoint_success:
        print("✅ All load default tests passed!")
    else:
        print("❌ Some load default tests failed!")
    
    return sections_success and endpoint_success

if __name__ == "__main__":
    main()
