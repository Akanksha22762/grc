#!/usr/bin/env python3
"""
Test script to check data structure for PDF viewer
"""

import requests
import json

def test_data_structure():
    """Test the data structure returned by the backend"""
    print("🧪 Testing Data Structure for PDF Viewer")
    print("=" * 50)
    
    # Test 1: Check load default data endpoint
    print("\n1. Testing load default data endpoint...")
    
    try:
        response = requests.post("http://localhost:8000/api/load-default-data/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Load default data successful")
            print(f"   Task ID: {data.get('task_id')}")
            print(f"   Total sections: {data.get('total_sections')}")
            print(f"   Source: {data.get('source')}")
            
            # Check the first section structure
            if data.get('sections') and len(data['sections']) > 0:
                first_section = data['sections'][0]
                print(f"\n   First section structure:")
                print(f"     Title: {first_section.get('title')}")
                print(f"     Folder: {first_section.get('folder')}")
                print(f"     Level: {first_section.get('level')}")
                print(f"     Subsections count: {len(first_section.get('subsections', []))}")
                
                # Check first subsection structure
                if first_section.get('subsections') and len(first_section['subsections']) > 0:
                    first_subsection = first_section['subsections'][0]
                    print(f"\n   First subsection structure:")
                    print(f"     Title: {first_subsection.get('title')}")
                    print(f"     Control ID: {first_subsection.get('control_id')}")
                    print(f"     Type: {first_subsection.get('type')}")
                    print(f"     Content: {first_subsection.get('content', '')[:100]}...")
                else:
                    print(f"   ❌ No subsections found in first section")
            else:
                print(f"   ❌ No sections found in response")
        else:
            print(f"❌ Load default data failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error testing load default data: {e}")
    
    # Test 2: Check get sections by user endpoint
    print("\n2. Testing get sections by user endpoint...")
    
    try:
        response = requests.get("http://localhost:8000/api/get-sections-by-user/1/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Get sections by user successful")
            print(f"   Sections count: {len(data.get('sections', []))}")
            
            # Check the first section structure
            if data.get('sections') and len(data['sections']) > 0:
                first_section = data['sections'][0]
                print(f"\n   First section structure:")
                print(f"     Title: {first_section.get('title')}")
                print(f"     Folder: {first_section.get('folder')}")
                print(f"     Level: {first_section.get('level')}")
                print(f"     Subsections count: {len(first_section.get('subsections', []))}")
                
                # Check first subsection structure
                if first_section.get('subsections') and len(first_section['subsections']) > 0:
                    first_subsection = first_section['subsections'][0]
                    print(f"\n   First subsection structure:")
                    print(f"     Title: {first_subsection.get('title')}")
                    print(f"     Control ID: {first_subsection.get('control_id')}")
                    print(f"     Type: {first_subsection.get('type')}")
                    print(f"     Content: {first_subsection.get('content', '')[:100]}...")
                else:
                    print(f"   ❌ No subsections found in first section")
            else:
                print(f"   ❌ No sections found in response")
        else:
            print(f"❌ Get sections by user failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error testing get sections by user: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 Data Structure Test Complete!")

if __name__ == "__main__":
    test_data_structure()
