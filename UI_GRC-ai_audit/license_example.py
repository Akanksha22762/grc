#!/usr/bin/env python3
"""
Example usage of the Vardaan Licensing System
"""

from licensing_system import VardaanLicensingSystem, generate_license_code, verify_license_code, create_license_code
import json


def main():
    """
    Main function demonstrating the licensing system usage
    """
    print("=== Vardaan Licensing System Demo ===\n")
    
    # Initialize the licensing system
    licensing_system = VardaanLicensingSystem()
    
    # Example 1: Generate a license code
    print("1. Generating a license code...")
    license_code = licensing_system.generate_license_code()
    print(f"Generated license: {license_code}")
    
    # Example 2: Generate a secure license code
    print("\n2. Generating a secure license code...")
    secure_license = licensing_system.generate_secure_license_code()
    print(f"Generated secure license: {secure_license}")
    
    # Example 3: Validate license format
    print("\n3. Validating license format...")
    is_valid = licensing_system.validate_license_format(license_code)
    print(f"License format valid: {is_valid}")
    
    # Example 4: Create a license via API
    print("\n4. Creating a license via API...")
    creation_result = licensing_system.create_license(license_code)
    print(f"Creation result: {json.dumps(creation_result, indent=2)}")
    
    # Example 5: Verify a license via API
    print("\n5. Verifying a license via API...")
    verification_result = licensing_system.verify_license(license_code)
    print(f"Verification result: {json.dumps(verification_result, indent=2)}")
    
    # Example 6: Generate and create license in one step
    print("\n6. Generating and creating a license in one step...")
    combined_result = licensing_system.generate_and_create_license()
    print(f"Combined result: {json.dumps(combined_result, indent=2)}")
    
    # Example 7: Get detailed license information
    print("\n7. Getting detailed license information...")
    license_info = licensing_system.get_license_info(license_code)
    print(f"License info: {json.dumps(license_info, indent=2)}")
    
    # Example 8: Using utility functions
    print("\n8. Using utility functions...")
    utility_license = generate_license_code(length=24, secure=False)
    print(f"Utility generated license: {utility_license}")
    
    utility_verification = verify_license_code(utility_license)
    print(f"Utility verification: {json.dumps(utility_verification, indent=2)}")
    
    utility_creation = create_license_code(utility_license)
    print(f"Utility creation: {json.dumps(utility_creation, indent=2)}")


def integration_example():
    """
    Example of how to integrate the licensing system into your application
    """
    print("\n=== Integration Example ===\n")
    
    # Initialize the system
    licensing = VardaanLicensingSystem()
    
    # Simulate a user entering a license
    user_license = "ABCD-1234-EFGH-5678-IJKL-9012-MNOP-3456"
    
    # Validate the license format first
    if not licensing.validate_license_format(user_license):
        print("Invalid license format!")
        return
    
    # Verify the license
    verification = licensing.verify_license(user_license)
    
    if verification.get("success"):
        print("✅ License is valid!")
        print(f"License data: {verification.get('data')}")
        
        # Your application logic here
        print("Application unlocked successfully!")
    else:
        print("❌ License verification failed!")
        print(f"Error: {verification.get('error', 'Unknown error')}")
        
        # Handle invalid license
        print("Please enter a valid license key.")


def batch_license_generation():
    """
    Example of generating multiple licenses for distribution
    """
    print("\n=== Batch License Generation ===\n")
    
    licensing = VardaanLicensingSystem()
    licenses_to_generate = 5
    
    print(f"Generating {licenses_to_generate} licenses...")
    
    generated_licenses = []
    
    for i in range(licenses_to_generate):
        result = licensing.generate_and_create_license(secure=True)
        
        if result.get("success"):
            license_code = result.get("license_code")
            generated_licenses.append(license_code)
            print(f"✅ License {i+1}: {license_code}")
        else:
            print(f"❌ Failed to generate license {i+1}")
    
    print(f"\nSuccessfully generated {len(generated_licenses)} licenses:")
    for i, license_code in enumerate(generated_licenses, 1):
        print(f"{i}. {license_code}")


if __name__ == "__main__":
    try:
        main()
        integration_example()
        batch_license_generation()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the API endpoint is accessible and the server is running.")
