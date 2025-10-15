#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    django.setup()
    print("Django setup successful")
    
    from grc.models import Policy, SubPolicy
    
    print(f"Total policies: {Policy.objects.count()}")
    print(f"Total subpolicies: {SubPolicy.objects.count()}")
    
    # Show first few policies
    for policy in Policy.objects.all()[:3]:
        print(f"\nPolicy: {policy.PolicyName} (ID: {policy.PolicyId})")
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        print(f"  Subpolicies: {subpolicies.count()}")
        for sp in subpolicies[:2]:
            print(f"    - {sp.SubPolicyName}")
            
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
