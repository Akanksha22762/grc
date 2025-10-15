#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

def check_subpolicy_data():
    print("=== CHECKING SUBPOLICY DATA ===")
    
    # Check total policies
    total_policies = Policy.objects.count()
    print(f"Total Policies: {total_policies}")
    
    # Check total subpolicies
    total_subpolicies = SubPolicy.objects.count()
    print(f"Total Subpolicies: {total_subpolicies}")
    
    if total_subpolicies == 0:
        print("❌ NO SUBPOLICIES FOUND IN DATABASE!")
        print("This explains why all policies show 'No results found'")
        return
    
    # Check subpolicies per policy
    print("\n=== SUBPOLICIES BY POLICY ===")
    for policy in Policy.objects.all()[:10]:  # Check first 10 policies
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        print(f"Policy {policy.PolicyId}: {policy.PolicyName}")
        print(f"  Subpolicies: {subpolicies.count()}")
        
        for sp in subpolicies[:3]:  # Show first 3 subpolicies
            print(f"    - {sp.SubPolicyId}: {sp.SubPolicyName} (Status: {sp.Status})")
        if subpolicies.count() > 3:
            print(f"    ... and {subpolicies.count() - 3} more")
        print()

if __name__ == "__main__":
    check_subpolicy_data()
