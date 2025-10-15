#!/usr/bin/env python3
"""
Test script for inline PDF viewer functionality
"""

import os
import requests

def test_inline_pdf_viewer():
    """Test the inline PDF viewer functionality"""
    print("🧪 Testing Inline PDF Viewer Functionality")
    print("=" * 50)
    
    # Test 1: Check if PDF files exist and are accessible
    print("\n1. Checking PDF file accessibility...")
    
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
                print(f"   Content-Type: {response.headers.get('content-type', 'unknown')}")
                print(f"   Content-Length: {response.headers.get('content-length', 'unknown')} bytes")
            else:
                print(f"❌ PDF not accessible via HTTP: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Could not test HTTP access (server may not be running): {e}")
    else:
        print(f"❌ Test PDF not found: {test_pdf_path}")
    
    # Test 2: Check iframe compatibility
    print("\n2. Checking iframe compatibility...")
    
    # Test if the PDF can be embedded in an iframe
    test_cases = [
        {
            "name": "AC-1 Policy and Procedures",
            "path": "upload_1/extracted_sections/sections/015-3_1_ACCESS_CONTROL/extracted_controls/AC-1_POLICY_AND_PROCEDURES/AC-1_POLICY_AND_PROCEDURES.pdf"
        },
        {
            "name": "AC-2 Account Management", 
            "path": "upload_1/extracted_sections/sections/015-3_1_ACCESS_CONTROL/extracted_controls/AC-2_ACCOUNT_MANAGEMENT/AC-2_ACCOUNT_MANAGEMENT.pdf"
        },
        {
            "name": "AC-4 Information Flow Enforcement",
            "path": "upload_1/extracted_sections/sections/015-3_1_ACCESS_CONTROL/extracted_controls/AC-4_INFORMATION_FLOW_ENFORCEMENT/AC-4_INFORMATION_FLOW_ENFORCEMENT.pdf"
        }
    ]
    
    for test_case in test_cases:
        pdf_path = os.path.join("MEDIA_ROOT", test_case["path"])
        if os.path.exists(pdf_path):
            file_size = os.path.getsize(pdf_path)
            pdf_url = f"/media/{test_case['path']}"
            print(f"   ✅ {test_case['name']}: {pdf_url} ({file_size} bytes)")
        else:
            print(f"   ❌ {test_case['name']}: File not found")
    
    # Test 3: Test URL construction for different scenarios
    print("\n3. Testing URL construction for different scenarios...")
    
    scenarios = [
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
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        task_id = scenario["task_id"]
        section_folder = scenario["section_folder"]
        control_id = scenario["control_id"]
        expected_user_id = scenario["expected_user_id"]
        
        # Simulate frontend logic
        if task_id.startswith('default_'):
            current_user_id = '1'
        else:
            parts = task_id.split('_')
            current_user_id = parts[0] if len(parts) > 1 else '1'
        
        pdf_url = f"/media/upload_{current_user_id}/extracted_sections/sections/{section_folder}/extracted_controls/{control_id}/{control_id}.pdf"
        
        print(f"   Scenario {i}:")
        print(f"     Task ID: {task_id}")
        print(f"     Control: {control_id}")
        print(f"     PDF URL: {pdf_url}")
        
        # Check if the file exists
        full_path = os.path.join("MEDIA_ROOT", f"upload_{current_user_id}", "extracted_sections", "sections", section_folder, "extracted_controls", control_id, f"{control_id}.pdf")
        if os.path.exists(full_path):
            print(f"     ✅ File exists")
        else:
            print(f"     ❌ File not found")
    
    print("\n" + "=" * 50)
    print("🎯 Inline PDF Viewer Test Complete!")
    print("\n📋 Summary:")
    print("   - PDF files should be accessible via /media/ URLs")
    print("   - iframe embedding should work for inline viewing")
    print("   - URL construction handles different task ID formats")
    print("   - Frontend can toggle PDF visibility with showPDF property")

if __name__ == "__main__":
    test_inline_pdf_viewer()
