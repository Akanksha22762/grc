#!/usr/bin/env python3
"""
Test script to verify risk dashboard filtering functionality
"""

import requests
import json

# Configuration
BASE_URL = "http://127.0.0.1:8000"
API_BASE = f"{BASE_URL}/api"

def test_risk_dashboard_filtering():
    """Test the risk dashboard filtering functionality"""
    
    print("🧪 Testing Risk Dashboard Filtering")
    print("=" * 60)
    
    # Test 1: Get frameworks for filter dropdown
    print("\n1. Fetching frameworks for filter dropdown...")
    try:
        frameworks_response = requests.get(f"{API_BASE}/risk/frameworks-for-filter/")
        if frameworks_response.status_code == 200:
            frameworks_data = frameworks_response.json()
            print(f"✅ Frameworks fetched successfully")
            print(f"   Response: {json.dumps(frameworks_data, indent=2)}")
            
            frameworks = []
            if frameworks_data.get('success') and frameworks_data.get('data'):
                frameworks = frameworks_data['data']
                print(f"   Found {len(frameworks)} frameworks")
            else:
                print("   ⚠️ No frameworks found")
                
        else:
            print(f"❌ Failed to fetch frameworks: {frameworks_response.status_code}")
            print(f"   Response: {frameworks_response.text}")
            return
            
    except Exception as e:
        print(f"❌ Error fetching frameworks: {e}")
        return
    
    # Test 2: Get policies for filter dropdown
    print("\n2. Fetching policies for filter dropdown...")
    try:
        policies_response = requests.get(f"{API_BASE}/risk/policies-for-filter/")
        if policies_response.status_code == 200:
            policies_data = policies_response.json()
            print(f"✅ Policies fetched successfully")
            print(f"   Response: {json.dumps(policies_data, indent=2)}")
            
            policies = []
            if policies_data.get('success') and policies_data.get('data'):
                policies = policies_data['data']
                print(f"   Found {len(policies)} policies")
            else:
                print("   ⚠️ No policies found")
                
        else:
            print(f"❌ Failed to fetch policies: {policies_response.status_code}")
            print(f"   Response: {policies_response.text}")
            return
            
    except Exception as e:
        print(f"❌ Error fetching policies: {e}")
        return
    
    # Test 3: Get dashboard data without filters
    print("\n3. Testing dashboard without filters...")
    try:
        dashboard_response = requests.get(f"{API_BASE}/risk/dashboard-with-filters/")
        if dashboard_response.status_code == 200:
            dashboard_data = dashboard_response.json()
            print(f"✅ Dashboard data fetched successfully")
            if dashboard_data.get('success') and dashboard_data.get('data'):
                summary = dashboard_data['data']['summary']
                print(f"   Total risks: {summary.get('total_count', 'N/A')}")
                print(f"   Accepted risks: {summary.get('accepted_count', 'N/A')}")
                print(f"   Rejected risks: {summary.get('rejected_count', 'N/A')}")
                print(f"   Mitigated risks: {summary.get('mitigated_count', 'N/A')}")
                print(f"   In progress risks: {summary.get('in_progress_count', 'N/A')}")
            else:
                print("   ⚠️ No dashboard data found")
        else:
            print(f"❌ Failed to fetch dashboard: {dashboard_response.status_code}")
            print(f"   Response: {dashboard_response.text}")
            return
    except Exception as e:
        print(f"❌ Error fetching dashboard: {e}")
        return
    
    # Test 4: Test with framework filter (if frameworks exist)
    if frameworks:
        test_framework_id = frameworks[0]['id']
        print(f"\n4. Testing dashboard with framework filter (ID: {test_framework_id})...")
        try:
            filtered_response = requests.get(
                f"{API_BASE}/risk/dashboard-with-filters/",
                params={'framework_id': test_framework_id}
            )
            if filtered_response.status_code == 200:
                filtered_data = filtered_response.json()
                print(f"✅ Filtered dashboard data fetched successfully")
                if filtered_data.get('success') and filtered_data.get('data'):
                    summary = filtered_data['data']['summary']
                    print(f"   Total risks: {summary.get('total_count', 'N/A')}")
                    
                    # Compare counts
                    original_count = dashboard_data.get('data', {}).get('summary', {}).get('total_count', 0)
                    filtered_count = summary.get('total_count', 0)
                    
                    if filtered_count <= original_count:
                        print(f"   ✅ Filter working correctly: {filtered_count} <= {original_count}")
                    else:
                        print(f"   ⚠️ Unexpected result: {filtered_count} > {original_count}")
                else:
                    print("   ⚠️ No filtered dashboard data found")
            else:
                print(f"❌ Failed to fetch filtered dashboard: {filtered_response.status_code}")
                print(f"   Response: {filtered_response.text}")
        except Exception as e:
            print(f"❌ Error fetching filtered dashboard: {e}")
    
    # Test 5: Test analytics endpoint
    print(f"\n5. Testing analytics endpoint...")
    try:
        analytics_data = {
            'xAxis': 'category',
            'yAxis': 'count',
            'frameworkId': test_framework_id if frameworks else 'all',
            'policyId': 'all',
            'timeRange': '6months',
            'category': 'all',
            'priority': 'all'
        }
        
        analytics_response = requests.post(
            f"{API_BASE}/risk/analytics-with-filters/",
            json=analytics_data
        )
        
        if analytics_response.status_code == 200:
            analytics_result = analytics_response.json()
            print(f"✅ Analytics data fetched successfully")
            if analytics_result.get('success') and analytics_result.get('chartData'):
                chart_data = analytics_result['chartData']
                print(f"   Labels: {chart_data.get('labels', [])}")
                print(f"   Datasets: {len(chart_data.get('datasets', []))}")
            else:
                print("   ⚠️ No analytics data found")
        else:
            print(f"❌ Failed to fetch analytics: {analytics_response.status_code}")
            print(f"   Response: {analytics_response.text}")
    except Exception as e:
        print(f"❌ Error fetching analytics: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Risk dashboard filtering test completed!")

if __name__ == "__main__":
    test_risk_dashboard_filtering()
