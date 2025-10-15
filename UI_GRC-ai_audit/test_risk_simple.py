#!/usr/bin/env python3
"""
Simple test script to verify risk dashboard endpoints work
"""

import requests
import json

# Configuration
BASE_URL = "http://127.0.0.1:8000"
API_BASE = f"{BASE_URL}/api"

def test_risk_endpoints():
    """Test the risk dashboard endpoints"""
    
    print("🧪 Testing Risk Dashboard Endpoints")
    print("=" * 60)
    
    # Test 1: Get frameworks for filter dropdown
    print("\n1. Testing frameworks endpoint...")
    try:
        frameworks_response = requests.get(f"{API_BASE}/risk/frameworks-for-filter/")
        print(f"Status Code: {frameworks_response.status_code}")
        if frameworks_response.status_code == 200:
            print("✅ Frameworks endpoint working")
        elif frameworks_response.status_code == 401:
            print("⚠️ Authentication required - this is expected")
        else:
            print(f"❌ Unexpected status: {frameworks_response.status_code}")
            print(f"Response: {frameworks_response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Get policies for filter dropdown
    print("\n2. Testing policies endpoint...")
    try:
        policies_response = requests.get(f"{API_BASE}/risk/policies-for-filter/")
        print(f"Status Code: {policies_response.status_code}")
        if policies_response.status_code == 200:
            print("✅ Policies endpoint working")
        elif policies_response.status_code == 401:
            print("⚠️ Authentication required - this is expected")
        else:
            print(f"❌ Unexpected status: {policies_response.status_code}")
            print(f"Response: {policies_response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: Get dashboard data
    print("\n3. Testing dashboard endpoint...")
    try:
        dashboard_response = requests.get(f"{API_BASE}/risk/dashboard-with-filters/")
        print(f"Status Code: {dashboard_response.status_code}")
        if dashboard_response.status_code == 200:
            print("✅ Dashboard endpoint working")
        elif dashboard_response.status_code == 401:
            print("⚠️ Authentication required - this is expected")
        else:
            print(f"❌ Unexpected status: {dashboard_response.status_code}")
            print(f"Response: {dashboard_response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Risk dashboard endpoint test completed!")
    print("\nNote: If you see 'Authentication required' messages, this means the endpoints are working correctly but require proper authentication.")

if __name__ == "__main__":
    test_risk_endpoints()
