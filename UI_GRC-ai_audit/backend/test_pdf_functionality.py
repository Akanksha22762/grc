#!/usr/bin/env python3
"""
Test script for PDF viewer functionality
"""

import os
import requests

def test_pdf_functionality():
    """Test the PDF viewer functionality"""
    print("🧪 Testing PDF Viewer Functionality")
    print("=" * 50)
    
    # Test 1: Check if PDF files exist
    print("\n1. Checking PDF file existence...")
    
    # Test with a known PDF file
    test_pdf_path = os.path.join("MEDIA_ROOT", "upload_1", "extracted_sections", "sections", "015-3_1_ACCESS_CONTROL", "extracted_controls", "AC-1_POLICY_AND_PROCEDURES", "AC-1_POLICY_AND_PROCEDURES.pdf")
    
    if os.path.exists(test_pdf_path):
        file_size = os.path.getsize(test_pdf_path)
        print(f"✅ Test PDF exists: {test_pdf_path} ({file_size} bytes)")
        
        # Test the URL path that the frontend would use
        pdf_url = "/media/upload_1/extracted_sections/sections/015-3_1_ACCESS_CONTROL/extracted_controls/AC-1_POLICY_AND_PROCEDURES/AC-1_POLICY_AND_PROCEDURES.pdf"
        print(f"📄 Frontend URL path: {pdf_url}")
        
        # Test if the file is accessible via HTTP (if server is running)
        try:
            full_url = f"http://localhost:8000{pdf_url}"
            response = requests.head(full_url, timeout=5)
            if response.status_code == 200:
                print(f"✅ PDF accessible via HTTP: {full_url}")
            else:
                print(f"❌ PDF not accessible via HTTP: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Could not test HTTP access (server may not be running): {e}")
    else:
        print(f"❌ Test PDF not found: {test_pdf_path}")
    
    # Test 2: Check multiple PDF files
    print("\n2. Checking multiple PDF files...")
    
    controls_dir = os.path.join("MEDIA_ROOT", "upload_1", "extracted_sections", "sections", "015-3_1_ACCESS_CONTROL", "extracted_controls")
    if os.path.exists(controls_dir):
        pdf_count = 0
        for item in os.listdir(controls_dir):
            item_path = os.path.join(controls_dir, item)
            if os.path.isdir(item_path):
                pdf_file = os.path.join(item_path, f"{item}.pdf")
                if os.path.exists(pdf_file):
                    pdf_count += 1
                    file_size = os.path.getsize(pdf_file)
                    print(f"   📄 {item}.pdf ({file_size} bytes)")
        
        print(f"✅ Found {pdf_count} PDF files in controls directory")
    else:
        print(f"❌ Controls directory not found: {controls_dir}")
    
    # Test 3: Test path construction logic
    print("\n3. Testing path construction logic...")
    
    # Simulate the frontend logic
    test_cases = [
        {
            "task_id": "default_1234567890",
            "section_folder": "015-3_1_ACCESS_CONTROL",
            "control_id": "AC-1_POLICY_AND_PROCEDURES",
            "expected_user_id": "1"
        },
        {
            "task_id": "user_123_4567890",
            "section_folder": "015-3_1_ACCESS_CONTROL", 
            "control_id": "AC-2_ACCOUNT_MANAGEMENT",
            "expected_user_id": "user"
        },
        {
            "task_id": "123_4567890",
            "section_folder": "015-3_1_ACCESS_CONTROL",
            "control_id": "AC-3_ACCESS_ENFORCEMENT", 
            "expected_user_id": "123"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        task_id = test_case["task_id"]
        section_folder = test_case["section_folder"]
        control_id = test_case["control_id"]
        expected_user_id = test_case["expected_user_id"]
        
        # Simulate frontend logic
        if task_id.startswith('default_'):
            current_user_id = '1'
        else:
            parts = task_id.split('_')
            current_user_id = parts[0] if len(parts) > 1 else '1'
        
        pdf_path = f"/media/upload_{current_user_id}/extracted_sections/sections/{section_folder}/extracted_controls/{control_id}/{control_id}.pdf"
        
        print(f"   Test {i}:")
        print(f"     Task ID: {task_id}")
        print(f"     Expected User ID: {expected_user_id}")
        print(f"     Calculated User ID: {current_user_id}")
        print(f"     PDF Path: {pdf_path}")
        
        if current_user_id == expected_user_id:
            print(f"     ✅ User ID calculation correct")
        else:
            print(f"     ❌ User ID calculation incorrect")
    
    print("\n" + "=" * 50)
    print("🎯 PDF Viewer Functionality Test Complete!")

if __name__ == "__main__":
    test_pdf_functionality()
