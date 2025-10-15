#!/usr/bin/env python
import os
import sys
import django

sys.path.append('..')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

print("Current Policy-Subpolicy Relationships:")
print("=" * 50)

for policy in Policy.objects.all()[:5]:
    subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
    print(f"\nPolicy: {policy.PolicyName} (ID: {policy.PolicyId})")
    print(f"  Subpolicies: {subpolicies.count()}")
    for sp in subpolicies[:3]:
        print(f"    - {sp.SubPolicyName}")
