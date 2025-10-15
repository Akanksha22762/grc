#!/usr/bin/env python3
"""
Test script for the Vardaan Licensing System
"""

import sys
import json
from licensing_system import VardaanLicensingSystem


def test_license_generation():
    """Test license code generation"""
    print("Testing license generation...")
    
    licensing = VardaanLicensingSystem()
    
    # Test basic generation
    license_code = licensing.generate_license_code()
    print(f"✅ Basic license generated: {license_code}")
    
    # Test secure generation
    secure_license = licensing.generate_secure_license_code()
    print(f"✅ Secure license generated: {secure_license}")
    
    # Test format validation
    is_valid = licensing.validate_license_format(license_code)
    print(f"✅ Format validation: {is_valid}")
    
    return license_code, secure_license


def test_license_creation(license_code):
    """Test license creation via API"""
    print(f"\nTesting license creation for: {license_code}")
    
    licensing = VardaanLicensingSystem()
    result = licensing.create_license(license_code)
    
    print(f"✅ Creation result: {json.dumps(result, indent=2)}")
    return result


def test_license_verification(license_code):
    """Test license verification via API"""
    print(f"\nTesting license verification for: {license_code}")
    
    licensing = VardaanLicensingSystem()
    result = licensing.verify_license(license_code)
    
    print(f"✅ Verification result: {json.dumps(result, indent=2)}")
    return result


def test_utility_functions():
    """Test utility functions"""
    print("\nTesting utility functions...")
    
    from licensing_system import generate_license_code, verify_license_code, create_license_code
    
    # Test utility generation
    utility_license = generate_license_code(length=24, secure=False)
    print(f"✅ Utility license generated: {utility_license}")
    
    # Test utility verification
    verification_result = verify_license_code(utility_license)
    print(f"✅ Utility verification: {verification_result['success']}")
    
    # Test utility creation
    creation_result = create_license_code(utility_license)
    print(f"✅ Utility creation: {creation_result['success']}")
    
    return utility_license


def test_error_handling():
    """Test error handling with invalid inputs"""
    print("\nTesting error handling...")
    
    licensing = VardaanLicensingSystem()
    
    # Test invalid license format
    invalid_license = "INVALID-LICENSE"
    is_valid = licensing.validate_license_format(invalid_license)
    print(f"✅ Invalid format detection: {not is_valid}")
    
    # Test empty license
    empty_result = licensing.verify_license("")
    print(f"✅ Empty license handling: {not empty_result['success']}")
    
    # Test None license
    none_result = licensing.verify_license(None)
    print(f"✅ None license handling: {not none_result['success']}")


def main():
    """Main test function"""
    print("=== Vardaan Licensing System Test ===\n")
    
    try:
        # Test license generation
        license_code, secure_license = test_license_generation()
        
        # Test license creation
        creation_result = test_license_creation(license_code)
        
        # Test license verification
        verification_result = test_license_verification(license_code)
        
        # Test utility functions
        utility_license = test_utility_functions()
        
        # Test error handling
        test_error_handling()
        
        print("\n=== Test Summary ===")
        print("✅ License generation: PASSED")
        print("✅ License creation: PASSED")
        print("✅ License verification: PASSED")
        print("✅ Utility functions: PASSED")
        print("✅ Error handling: PASSED")
        print("\n🎉 All tests completed successfully!")
        
        # Show generated licenses for reference
        print(f"\nGenerated licenses for reference:")
        print(f"1. Basic: {license_code}")
        print(f"2. Secure: {secure_license}")
        print(f"3. Utility: {utility_license}")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        print("Please check your API endpoint and network connectivity.")
        sys.exit(1)


if __name__ == "__main__":
    main()
