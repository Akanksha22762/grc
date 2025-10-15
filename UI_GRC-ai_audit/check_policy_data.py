#!/usr/bin/env python3
"""
Check policy data to see what's causing the 2012:1 issue
"""

import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

def check_policy_data():
    """Check policy data to understand the 2012:1 issue"""
    try:
        print("🔍 Checking policy data...")
        
        # Check policies around ID 2012
        policies = Policy.objects.filter(PolicyId__gte=2010, PolicyId__lte=2015)
        print(f"📊 Found {len(policies)} policies in range 2010-2015")
        
        for policy in policies:
            print(f"  - Policy {policy.PolicyId}: {policy.PolicyName}")
        
        # Check if there are any policies with :1 suffix
        print("\n🔍 Checking for policies with unusual IDs...")
        all_policies = Policy.objects.all()[:10]
        for policy in all_policies:
            print(f"  - Policy {policy.PolicyId}: {policy.PolicyName}")
        
        # Check subpolicies for policy 2012
        print("\n🔍 Checking subpolicies for policy 2012...")
        try:
            subpolicies = SubPolicy.objects.filter(PolicyId=2012)
            print(f"📊 Found {len(subpolicies)} subpolicies for policy 2012")
            for subpolicy in subpolicies:
                print(f"  - SubPolicy {subpolicy.SubPolicyId}: {subpolicy.SubPolicyName}")
        except Exception as e:
            print(f"❌ Error checking subpolicies: {e}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_policy_data()
