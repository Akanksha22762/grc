#!/usr/bin/env python3
"""
Test script for PDF viewer feature
"""

import requests
import json
import os
from pathlib import Path

# Test configuration
BASE_URL = "http://localhost:8000/api"
USER_ID = "1"  # Test with user ID 1

def test_pdf_viewer_feature():
    """Test the PDF viewer feature"""
    print("🧪 Testing PDF Viewer Feature")
    print("=" * 50)
    
    # Test 1: Get sections by user
    print("\n1. Testing get sections by user...")
    try:
        response = requests.get(f"{BASE_URL}/get-sections-by-user/{USER_ID}/")
        if response.status_code == 200:
            data = response.json()
            sections = data.get('sections', [])
            print(f"✅ Found {len(sections)} sections")
            
            # Check if sections have subsections with control_id
            for section in sections:
                if section.get('subsections'):
                    print(f"   📁 Section '{section['title']}' has {len(section['subsections'])} subsections")
                    for subsection in section['subsections']:
                        if subsection.get('control_id'):
                            print(f"      🔗 Control: {subsection['title']} (ID: {subsection['control_id']})")
                            
                            # Test PDF path construction
                            pdf_path = f"/media/upload_{USER_ID}/extracted_sections/sections/{section['folder']}/extracted_controls/{subsection['control_id']}/{subsection['control_id']}.pdf"
                            print(f"      📄 PDF Path: {pdf_path}")
                            
                            # Check if PDF file exists
                            full_pdf_path = os.path.join("MEDIA_ROOT", f"upload_{USER_ID}", "extracted_sections", "sections", section['folder'], "extracted_controls", subsection['control_id'], f"{subsection['control_id']}.pdf")
                            if os.path.exists(full_pdf_path):
                                print(f"      ✅ PDF file exists: {full_pdf_path}")
                            else:
                                print(f"      ❌ PDF file not found: {full_pdf_path}")
        else:
            print(f"❌ Failed to get sections: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Error testing get sections: {e}")
    
    # Test 2: Check media URL configuration
    print("\n2. Testing media URL configuration...")
    try:
        # Test if media files are accessible
        test_pdf_url = f"http://localhost:8000/media/upload_{USER_ID}/extracted_sections/sections/015-3_1_ACCESS_CONTROL/extracted_controls/AC-1_POLICY_AND_PROCEDURES/AC-1_POLICY_AND_PROCEDURES.pdf"
        response = requests.head(test_pdf_url)
        if response.status_code == 200:
            print(f"✅ Media files are accessible: {test_pdf_url}")
        else:
            print(f"❌ Media files not accessible: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing media URL: {e}")
    
    # Test 3: Check specific PDF files
    print("\n3. Checking specific PDF files...")
    try:
        # Check if the test PDF file exists
        test_pdf_path = os.path.join("MEDIA_ROOT", "upload_1", "extracted_sections", "sections", "015-3_1_ACCESS_CONTROL", "extracted_controls", "AC-1_POLICY_AND_PROCEDURES", "AC-1_POLICY_AND_PROCEDURES.pdf")
        if os.path.exists(test_pdf_path):
            file_size = os.path.getsize(test_pdf_path)
            print(f"✅ Test PDF exists: {test_pdf_path} ({file_size} bytes)")
        else:
            print(f"❌ Test PDF not found: {test_pdf_path}")
            
        # List some available PDF files
        controls_dir = os.path.join("MEDIA_ROOT", "upload_1", "extracted_sections", "sections", "015-3_1_ACCESS_CONTROL", "extracted_controls")
        if os.path.exists(controls_dir):
            print(f"📁 Available controls in {controls_dir}:")
            for item in os.listdir(controls_dir):
                item_path = os.path.join(controls_dir, item)
                if os.path.isdir(item_path):
                    pdf_file = os.path.join(item_path, f"{item}.pdf")
                    if os.path.exists(pdf_file):
                        file_size = os.path.getsize(pdf_file)
                        print(f"   📄 {item}.pdf ({file_size} bytes)")
                    else:
                        print(f"   ❌ {item}.pdf (not found)")
    except Exception as e:
        print(f"❌ Error checking PDF files: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 PDF Viewer Feature Test Complete!")

if __name__ == "__main__":
    test_pdf_viewer_feature()
