#!/usr/bin/env python3
"""
Test Script for Structured Compliance Workflow
Demonstrates the new policy → subpolicy → evidence mapping system
"""

import requests
import json
import sys

def test_structured_compliance():
    """Test the structured compliance checking workflow"""
    
    print("🧪 Testing Structured Compliance Workflow")
    print("=" * 50)
    
    # Configuration
    base_url = "http://localhost:8000"  # Adjust if your Django server runs on different port
    audit_id = "1"  # Use an existing audit ID
    
    # Test endpoint
    test_url = f"{base_url}/api/ai-audit/{audit_id}/test-structured-compliance/"
    
    print(f"🔗 Testing endpoint: {test_url}")
    print()
    
    try:
        # Make the test request
        print("📤 Sending test request...")
        response = requests.post(test_url, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            
            if result.get('success'):
                print("✅ Test successful!")
                print()
                
                # Display the compliance matrix
                test_result = result.get('test_result', {})
                compliance_matrix = test_result.get('compliance_matrix', [])
                compliance_summary = test_result.get('compliance_summary', {})
                
                print("📊 COMPLIANCE MATRIX:")
                print("-" * 80)
                print(f"{'Policy':<20} {'Subpolicy':<25} {'Status':<15} {'Evidence':<30}")
                print("-" * 80)
                
                for item in compliance_matrix:
                    policy = item.get('policy_name', 'Unknown')[:19]
                    subpolicy = item.get('subpolicy_name', 'Unknown')[:24]
                    status = item.get('status', 'Unknown')[:14]
                    evidence = item.get('evidence_text', 'No evidence')[:29]
                    
                    print(f"{policy:<20} {subpolicy:<25} {status:<15} {evidence:<30}")
                
                print("-" * 80)
                print()
                
                # Display summary
                print("📈 COMPLIANCE SUMMARY:")
                print(f"Total Requirements: {compliance_summary.get('total_requirements', 0)}")
                print(f"Compliant: {compliance_summary.get('compliant_count', 0)}")
                print(f"Partially Compliant: {compliance_summary.get('partially_compliant_count', 0)}")
                print(f"Non-Compliant: {compliance_summary.get('non_compliant_count', 0)}")
                print(f"Compliance Percentage: {compliance_summary.get('compliance_percentage', 0):.1f}%")
                print(f"Overall Status: {compliance_summary.get('overall_status', 'Unknown')}")
                print()
                
                # Display recommendations
                print("💡 RECOMMENDATIONS:")
                for item in compliance_matrix:
                    recommendations = item.get('recommendations', [])
                    if recommendations:
                        print(f"• {item.get('compliance_title', 'Unknown')}: {recommendations[0]}")
                
                print()
                print("🎉 Structured compliance workflow is working correctly!")
                return True
                
            else:
                print(f"❌ Test failed: {result.get('error', 'Unknown error')}")
                return False
                
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure Django server is running")
        print("   Start server with: python manage.py runserver")
        return False
        
    except requests.exceptions.Timeout:
        print("❌ Timeout Error: Request took too long")
        print("   Make sure Ollama is running: ollama serve")
        return False
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def main():
    """Main function"""
    print("🤖 Structured Compliance Workflow Test")
    print("This tests the new policy → subpolicy → evidence mapping system")
    print()
    
    success = test_structured_compliance()
    
    if success:
        print("\n✅ All tests passed! Your structured compliance workflow is working.")
        print("\n📋 Next steps:")
        print("1. Assign policies/subpolicies to your audit")
        print("2. Upload real audit documents")
        print("3. Click 'START AI ANALYSIS' to see the compliance matrix")
        sys.exit(0)
    else:
        print("\n❌ Tests failed. Check the error messages above.")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Django server is running: python manage.py runserver")
        print("2. Make sure Ollama is running: ollama serve")
        print("3. Check that audit ID exists in your database")
        sys.exit(1)

if __name__ == "__main__":
    main()
