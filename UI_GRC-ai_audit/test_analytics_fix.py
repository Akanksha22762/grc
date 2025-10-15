#!/usr/bin/env python3
"""
Test script to verify analytics endpoint works with new permissions
"""

import requests
import json

# Configuration
BASE_URL = "http://127.0.0.1:8000"
API_BASE = f"{BASE_URL}/api"

def test_analytics_endpoint():
    """Test the analytics endpoint"""
    
    print("🧪 Testing Risk Analytics Endpoint")
    print("=" * 60)
    
    # Test analytics endpoint
    print("\n1. Testing analytics endpoint...")
    try:
        analytics_data = {
            'xAxis': 'category',
            'yAxis': 'count',
            'frameworkId': 'all',
            'policyId': 'all',
            'timeRange': '6months',
            'category': 'all',
            'priority': 'all'
        }
        
        analytics_response = requests.post(
            f"{API_BASE}/risk/analytics-with-filters/",
            json=analytics_data
        )
        
        print(f"Status Code: {analytics_response.status_code}")
        if analytics_response.status_code == 200:
            print("✅ Analytics endpoint working")
            response_data = analytics_response.json()
            if response_data.get('success'):
                print("✅ Response is successful")
                chart_data = response_data.get('chartData', {})
                print(f"   Labels: {chart_data.get('labels', [])}")
                print(f"   Datasets: {len(chart_data.get('datasets', []))}")
            else:
                print("❌ Response indicates failure")
                print(f"   Error: {response_data.get('error', 'Unknown error')}")
        elif analytics_response.status_code == 401:
            print("⚠️ Authentication required - this is expected")
        elif analytics_response.status_code == 403:
            print("❌ Forbidden - permission issue")
            print(f"   Response: {analytics_response.text}")
        else:
            print(f"❌ Unexpected status: {analytics_response.status_code}")
            print(f"   Response: {analytics_response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Analytics endpoint test completed!")

if __name__ == "__main__":
    test_analytics_endpoint()
