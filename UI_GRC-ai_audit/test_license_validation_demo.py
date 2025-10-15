#!/usr/bin/env python3
"""
Demo script to show the license validation process during login
This script demonstrates how the license key is validated step by step
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:8000"  # Adjust to your Django server URL

def demo_license_validation_process():
    """
    Demo the complete license validation process during login
    """
    print("=" * 60)
    print("🔐 LICENSE VALIDATION PROCESS DEMO")
    print("=" * 60)
    
    # Test user credentials (replace with actual test user)
    test_user = {
        "username": "testuser",  # Replace with actual test username
        "password": "testpass123",  # Replace with actual test password
        "login_type": "username"
    }
    
    print(f"\n📋 Test User: {test_user['username']}")
    print(f"🔑 Login Type: {test_user['login_type']}")
    
    try:
        print("\n" + "=" * 40)
        print("STEP 1: Sending Login Request")
        print("=" * 40)
        print("🔐 LICENSE VALIDATION: Starting login process...")
        print("🔐 LICENSE VALIDATION: Backend will validate credentials and license key")
        
        # Make login request
        response = requests.post(
            f"{BASE_URL}/api/login/",
            json=test_user,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"📡 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            
            print("\n" + "=" * 40)
            print("STEP 2: License Validation Results")
            print("=" * 40)
            
            # Check license validation status
            license_verified = result.get('license_verified', False)
            user_data = result.get('user', {})
            license_key = user_data.get('license_key', 'None')
            
            print(f"✅ Login Status: {result.get('status')}")
            print(f"✅ License Verified: {license_verified}")
            print(f"✅ User ID: {user_data.get('id')}")
            print(f"✅ Username: {user_data.get('username')}")
            print(f"✅ License Key: {license_key[:10] + '...' if license_key and len(license_key) > 10 else license_key}")
            
            if license_verified:
                print("\n🎉 LICENSE VALIDATION SUCCESS!")
                print("   - User credentials validated")
                print("   - License key found in database")
                print("   - License verified via external API")
                print("   - User can now access the system")
                
                # Show what happens in frontend
                print("\n" + "=" * 40)
                print("STEP 3: Frontend License Validation Response")
                print("=" * 40)
                print("🔐 LICENSE VALIDATION: Frontend receives success response")
                print("🔐 LICENSE VALIDATION: Showing 'License Verified' popup")
                print("🔐 LICENSE VALIDATION: Redirecting to dashboard")
                
            else:
                print("\n⚠️ LICENSE VALIDATION ISSUE:")
                print("   - User credentials may be valid")
                print("   - But license validation failed")
                print("   - User will see license error popup")
                
        else:
            print("\n" + "=" * 40)
            print("STEP 2: Login Failed")
            print("=" * 40)
            
            try:
                error_data = response.json()
                print(f"❌ Login Failed: {error_data.get('message', 'Unknown error')}")
                
                # Check if it's a license-related error
                if 'license_error' in error_data:
                    print(f"❌ LICENSE VALIDATION ERROR: {error_data.get('license_error')}")
                    print("🔐 LICENSE VALIDATION: Frontend will show 'License Invalid' popup")
                else:
                    print("❌ This is a credential or other error, not license-related")
                    
            except:
                print(f"❌ Login failed with status: {response.status_code}")
                print(f"❌ Response: {response.text}")
                
    except Exception as e:
        print(f"\n❌ Demo Error: {str(e)}")
        print("Make sure your Django server is running and accessible")

def show_license_validation_flow():
    """
    Show the complete license validation flow diagram
    """
    print("\n" + "=" * 60)
    print("📋 LICENSE VALIDATION FLOW DIAGRAM")
    print("=" * 60)
    
    flow = """
    🔐 USER LOGIN PROCESS WITH LICENSE VALIDATION
    
    1. User enters credentials in frontend
       ↓
    2. Frontend sends login request to backend
       ↓
    3. Backend validates user credentials
       ↓
    4. Backend checks if user has license_key in database
       ↓
    5. If license_key exists:
       - Import VardaanLicensingSystem
       - Call external API to verify license
       - Check API response
       ↓
    6. If license verification successful:
       - Return success with license_verified: true
       - Frontend shows "License Verified" popup
       - User redirected to dashboard
       ↓
    7. If license verification fails:
       - Return error with license_error details
       - Frontend shows "License Invalid" popup
       - User stays on login page
       ↓
    8. If no license_key:
       - Return error: "No license key assigned"
       - Frontend shows license error popup
    """
    
    print(flow)

def main():
    """
    Main demo function
    """
    print("🔐 LICENSE VALIDATION DEMO SCRIPT")
    print("This script demonstrates the license validation process during login")
    
    # Show the flow diagram first
    show_license_validation_flow()
    
    # Ask user if they want to run the demo
    print("\n" + "=" * 60)
    response = input("Do you want to run the license validation demo? (y/n): ")
    
    if response.lower() in ['y', 'yes']:
        demo_license_validation_process()
    else:
        print("Demo skipped. You can run it later with: python test_license_validation_demo.py")
    
    print("\n" + "=" * 60)
    print("🔐 LICENSE VALIDATION DEMO COMPLETE")
    print("=" * 60)
    print("Check your Django logs to see the detailed license validation process:")
    print("🔐 LICENSE VALIDATION: User [username] has license key: [key]...")
    print("🔐 LICENSE VALIDATION: Licensing system initialized for user [username]")
    print("🔐 LICENSE VALIDATION: Calling external API to verify license for user [username]")
    print("✅ LICENSE VALIDATION SUCCESS: User [username] license verified successfully")
    print("✅ LOGIN SUCCESS: User [username] logged in successfully with license verification")

if __name__ == "__main__":
    main()
