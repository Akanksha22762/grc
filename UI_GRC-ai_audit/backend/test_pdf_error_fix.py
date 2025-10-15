#!/usr/bin/env python3
"""
Test script to verify PDF viewer error fix
"""

import os

def test_pdf_error_fix():
    """Test that the PDF viewer error has been fixed"""
    print("🧪 Testing PDF Viewer Error Fix")
    print("=" * 50)
    
    # Test 1: Check if the frontend file has been updated correctly
    print("\n1. Checking frontend file updates...")
    
    frontend_file = "../frontend/src/components/Policy/UploadFramework.vue"
    
    if os.path.exists(frontend_file):
        with open(frontend_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for old function reference
        if "openControlPDF" in content:
            print("❌ Old function reference still exists in frontend file")
        else:
            print("✅ Old function reference removed from frontend file")
        
        # Check for new function references
        if "togglePDFView" in content:
            print("✅ New togglePDFView function found")
        else:
            print("❌ New togglePDFView function not found")
        
        if "getPDFUrl" in content:
            print("✅ New getPDFUrl function found")
        else:
            print("❌ New getPDFUrl function not found")
        
        if "closePDFView" in content:
            print("✅ New closePDFView function found")
        else:
            print("❌ New closePDFView function not found")
        
        # Check for inline PDF viewer template
        if "pdf-viewer-container" in content:
            print("✅ Inline PDF viewer template found")
        else:
            print("❌ Inline PDF viewer template not found")
        
        # Check for showPDF property
        if "showPDF" in content:
            print("✅ showPDF property found")
        else:
            print("❌ showPDF property not found")
        
    else:
        print(f"❌ Frontend file not found: {frontend_file}")
    
    # Test 2: Check if PDF files are still accessible
    print("\n2. Checking PDF file accessibility...")
    
    test_pdf_path = os.path.join("MEDIA_ROOT", "upload_1", "extracted_sections", "sections", "015-3_1_ACCESS_CONTROL", "extracted_controls", "AC-1_POLICY_AND_PROCEDURES", "AC-1_POLICY_AND_PROCEDURES.pdf")
    
    if os.path.exists(test_pdf_path):
        file_size = os.path.getsize(test_pdf_path)
        print(f"✅ Test PDF still exists: {test_pdf_path} ({file_size} bytes)")
    else:
        print(f"❌ Test PDF not found: {test_pdf_path}")
    
    # Test 3: Check URL construction logic
    print("\n3. Testing URL construction logic...")
    
    # Simulate the frontend logic
    task_id = "default_1234567890"
    section_folder = "015-3_1_ACCESS_CONTROL"
    control_id = "AC-1_POLICY_AND_PROCEDURES"
    
    # Simulate frontend logic
    if task_id.startswith('default_'):
        current_user_id = '1'
    else:
        parts = task_id.split('_')
        current_user_id = parts[0] if len(parts) > 1 else '1'
    
    pdf_url = f"/media/upload_{current_user_id}/extracted_sections/sections/{section_folder}/extracted_controls/{control_id}/{control_id}.pdf"
    
    print(f"   Task ID: {task_id}")
    print(f"   Section Folder: {section_folder}")
    print(f"   Control ID: {control_id}")
    print(f"   Calculated User ID: {current_user_id}")
    print(f"   PDF URL: {pdf_url}")
    
    # Check if the file exists
    full_path = os.path.join("MEDIA_ROOT", f"upload_{current_user_id}", "extracted_sections", "sections", section_folder, "extracted_controls", control_id, f"{control_id}.pdf")
    if os.path.exists(full_path):
        print("   ✅ File exists")
    else:
        print("   ❌ File not found")
    
    print("\n" + "=" * 50)
    print("🎯 PDF Viewer Error Fix Test Complete!")
    print("\n📋 Summary:")
    print("   - Frontend file should have new functions (togglePDFView, getPDFUrl, closePDFView)")
    print("   - Old openControlPDF function should be removed")
    print("   - Inline PDF viewer template should be present")
    print("   - showPDF property should be added to subsections")
    print("   - PDF files should still be accessible")

if __name__ == "__main__":
    test_pdf_error_fix()
