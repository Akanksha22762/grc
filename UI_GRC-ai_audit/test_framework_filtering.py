#!/usr/bin/env python3
"""
Test script to verify framework filtering in compliance dashboard
"""

import requests
import json

# Configuration
BASE_URL = "http://127.0.0.1:8000"
API_BASE = f"{BASE_URL}/api"

def test_framework_filtering():
    """Test the framework filtering functionality"""
    
    print("🧪 Testing Framework Filtering in Compliance Dashboard")
    print("=" * 60)
    
    # Test 1: Get all frameworks first
    print("\n1. Fetching available frameworks...")
    try:
        frameworks_response = requests.get(f"{API_BASE}/compliance/frameworks/public/")
        if frameworks_response.status_code == 200:
            frameworks_data = frameworks_response.json()
            print(f"✅ Frameworks fetched successfully")
            print(f"   Response: {json.dumps(frameworks_data, indent=2)}")
            
            # Extract framework IDs for testing
            frameworks = []
            if isinstance(frameworks_data, list):
                frameworks = frameworks_data
            elif isinstance(frameworks_data, dict) and 'data' in frameworks_data:
                frameworks = frameworks_data['data']
            elif isinstance(frameworks_data, dict) and 'frameworks' in frameworks_data:
                frameworks = frameworks_data['frameworks']
            
            if frameworks:
                framework_ids = [f.get('id') or f.get('FrameworkId') for f in frameworks if f.get('id') or f.get('FrameworkId')]
                print(f"   Found {len(framework_ids)} frameworks: {framework_ids}")
            else:
                print("   ⚠️ No frameworks found")
                return
                
        else:
            print(f"❌ Failed to fetch frameworks: {frameworks_response.status_code}")
            print(f"   Response: {frameworks_response.text}")
            return
            
    except Exception as e:
        print(f"❌ Error fetching frameworks: {e}")
        return
    
    # Test 2: Get dashboard data without filters
    print("\n2. Testing dashboard without filters...")
    try:
        dashboard_response = requests.get(f"{API_BASE}/compliance/dashboard-with-filters/")
        if dashboard_response.status_code == 200:
            dashboard_data = dashboard_response.json()
            print(f"✅ Dashboard data fetched successfully")
            print(f"   Total count: {dashboard_data.get('data', {}).get('summary', {}).get('total_count', 'N/A')}")
        else:
            print(f"❌ Failed to fetch dashboard: {dashboard_response.status_code}")
            print(f"   Response: {dashboard_response.text}")
            return
    except Exception as e:
        print(f"❌ Error fetching dashboard: {e}")
        return
    
    # Test 3: Test with framework filter (if frameworks exist)
    if framework_ids:
        test_framework_id = framework_ids[0]
        print(f"\n3. Testing dashboard with framework filter (ID: {test_framework_id})...")
        try:
            filtered_response = requests.get(
                f"{API_BASE}/compliance/dashboard-with-filters/",
                params={'framework_id': test_framework_id}
            )
            if filtered_response.status_code == 200:
                filtered_data = filtered_response.json()
                print(f"✅ Filtered dashboard data fetched successfully")
                print(f"   Total count: {filtered_data.get('data', {}).get('summary', {}).get('total_count', 'N/A')}")
                
                # Compare counts
                original_count = dashboard_data.get('data', {}).get('summary', {}).get('total_count', 0)
                filtered_count = filtered_data.get('data', {}).get('summary', {}).get('total_count', 0)
                
                if filtered_count <= original_count:
                    print(f"   ✅ Filter working correctly: {filtered_count} <= {original_count}")
                else:
                    print(f"   ⚠️ Unexpected result: {filtered_count} > {original_count}")
                    
            else:
                print(f"❌ Failed to fetch filtered dashboard: {filtered_response.status_code}")
                print(f"   Response: {filtered_response.text}")
        except Exception as e:
            print(f"❌ Error fetching filtered dashboard: {e}")
    
    # Test 4: Test analytics endpoint
    print(f"\n4. Testing analytics endpoint...")
    try:
        analytics_data = {
            'xAxis': 'Compliance',
            'yAxis': 'Criticality',
            'frameworkId': test_framework_id if framework_ids else ''
        }
        
        analytics_response = requests.post(
            f"{API_BASE}/compliance/kpi-dashboard/analytics/",
            json=analytics_data
        )
        
        if analytics_response.status_code == 200:
            analytics_result = analytics_response.json()
            print(f"✅ Analytics data fetched successfully")
            print(f"   Chart data: {analytics_result.get('chartData', {}).get('labels', [])}")
        else:
            print(f"❌ Failed to fetch analytics: {analytics_response.status_code}")
            print(f"   Response: {analytics_response.text}")
    except Exception as e:
        print(f"❌ Error fetching analytics: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Framework filtering test completed!")

if __name__ == "__main__":
    test_framework_filtering()

