#!/usr/bin/env python3
"""
Test script for license integration with the GRC system
"""

import sys
import json
import requests
from licensing_system import VardaanLicensingSystem

# Configuration
BASE_URL = "http://localhost:8000"  # Adjust to your Django server URL
LICENSING_API_URL = "https://backend.orcasho.com/"

def test_license_generation():
    """Test license generation and API creation"""
    print("=== Testing License Generation ===\n")
    
    try:
        licensing = VardaanLicensingSystem(LICENSING_API_URL)
        
        # Generate a secure license
        license_key = licensing.generate_secure_license_code()
        print(f"✅ Generated license key: {license_key}")
        
        # Create license via API
        api_result = licensing.create_license(license_key)
        
        if api_result.get("success"):
            print("✅ License created successfully via API")
            print(f"   Status Code: {api_result.get('status_code')}")
            return license_key
        else:
            print("❌ License creation failed via API")
            print(f"   Error: {api_result.get('error')}")
            return None
            
    except Exception as e:
        print(f"❌ License generation error: {str(e)}")
        return None

def test_user_registration_with_license():
    """Test user registration with license key generation"""
    print("\n=== Testing User Registration with License ===\n")
    
    try:
        # Test data for user registration
        user_data = {
            "username": "testuser_license",
            "password": "testpass123",
            "email": "testuser_license@example.com",
            "firstName": "Test",
            "lastName": "User",
            "departmentId": "IT",
            "isActive": "Y"
        }
        
        # Make registration request
        response = requests.post(
            f"{BASE_URL}/api/register/",
            json=user_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"Registration Response Status: {response.status_code}")
        
        if response.status_code == 201:
            result = response.json()
            print("✅ User registration successful")
            print(f"   User ID: {result.get('user', {}).get('id')}")
            print(f"   Username: {result.get('user', {}).get('username')}")
            print(f"   License Key: {result.get('user', {}).get('license_key')}")
            print(f"   License Message: {result.get('license_message')}")
            return result.get('user', {}).get('license_key')
        else:
            print("❌ User registration failed")
            print(f"   Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Registration error: {str(e)}")
        return None

def test_license_verification():
    """Test license verification"""
    print("\n=== Testing License Verification ===\n")
    
    try:
        licensing = VardaanLicensingSystem(LICENSING_API_URL)
        
        # Test with a valid license (you can replace this with a real one)
        test_license = "ABCD-1234-EFGH-5678-IJKL-9012-MNOP-3456"
        
        verification_result = licensing.verify_license(test_license)
        
        print(f"License: {test_license}")
        print(f"Verification Success: {verification_result.get('success')}")
        print(f"Status Code: {verification_result.get('status_code')}")
        
        if verification_result.get("success"):
            print("✅ License verification successful")
        else:
            print("❌ License verification failed")
            print(f"   Error: {verification_result.get('error')}")
            
        return verification_result.get('success', False)
        
    except Exception as e:
        print(f"❌ License verification error: {str(e)}")
        return False

def test_login_with_license_verification():
    """Test login with license verification"""
    print("\n=== Testing Login with License Verification ===\n")
    
    try:
        # Test login data
        login_data = {
            "username": "testuser_license",
            "password": "testpass123",
            "login_type": "username"
        }
        
        # Make login request
        response = requests.post(
            f"{BASE_URL}/api/login/",
            json=login_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"Login Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Login successful")
            print(f"   User ID: {result.get('user', {}).get('id')}")
            print(f"   Username: {result.get('user', {}).get('username')}")
            print(f"   License Verified: {result.get('license_verified')}")
            print(f"   License Key: {result.get('user', {}).get('license_key')}")
            return True
        else:
            print("❌ Login failed")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Login error: {str(e)}")
        return False

def main():
    """Main test function"""
    print("=== GRC License Integration Test ===\n")
    
    # Test 1: License generation
    license_key = test_license_generation()
    
    # Test 2: User registration with license
    if license_key:
        registered_license = test_user_registration_with_license()
    
    # Test 3: License verification
    verification_success = test_license_verification()
    
    # Test 4: Login with license verification
    login_success = test_login_with_license_verification()
    
    # Summary
    print("\n=== Test Summary ===")
    print(f"✅ License Generation: {'PASSED' if license_key else 'FAILED'}")
    print(f"✅ User Registration: {'PASSED' if 'registered_license' in locals() else 'FAILED'}")
    print(f"✅ License Verification: {'PASSED' if verification_success else 'FAILED'}")
    print(f"✅ Login with License: {'PASSED' if login_success else 'FAILED'}")
    
    if all([license_key, 'registered_license' in locals(), verification_success, login_success]):
        print("\n🎉 All tests passed! License integration is working correctly.")
    else:
        print("\n⚠️  Some tests failed. Please check the configuration and API endpoints.")
        sys.exit(1)

if __name__ == "__main__":
    main()
