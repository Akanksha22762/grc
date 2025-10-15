#!/usr/bin/env python3
"""
Test script to verify extracted controls reading functionality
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

from grc.routes.UploadFramework.new_upload_framework import get_sections_from_user_folder

def test_extracted_controls():
    """Test reading extracted controls from user folder"""
    print("=== Testing Extracted Controls Reading ===")
    
    try:
        # Test with existing user folder (user ID: 1)
        userid = "1"
        sections = get_sections_from_user_folder(userid)
        
        print(f"✅ Found {len(sections)} sections for user {userid}")
        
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
        print(f"❌ Error testing extracted controls: {e}")
        return False

def main():
    """Main test function"""
    print("🔍 Testing Extracted Controls Functionality")
    print("=" * 50)
    
    success = test_extracted_controls()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ Extracted controls test completed successfully!")
    else:
        print("❌ Extracted controls test failed!")
    
    return success

if __name__ == "__main__":
    main()
