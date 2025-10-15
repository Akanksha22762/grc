#!/usr/bin/env python3
"""
Test if we can access Policy objects correctly
"""

import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy, Compliance, Users, Audit

def test_policy_access():
    """Test if we can access Policy objects correctly"""
    try:
        print("🔍 Testing Policy access...")
        
        # Test Policy access
        policy = Policy.objects.get(PolicyId=2015)
        print(f"✅ Policy found: {policy.PolicyId} - {policy.PolicyName}")
        
        # Test SubPolicy access
        subpolicies = SubPolicy.objects.filter(PolicyId=2015)
        print(f"✅ SubPolicies for policy 2015: {subpolicies.count()}")
        
        # Test User access
        user = Users.objects.first()
        print(f"✅ User found: {user.UserId} - {user.UserName}")
        
        # Test Audit access
        audit = Audit.objects.get(AuditId=2075)
        print(f"✅ Audit found: {audit.AuditId} - {audit.Title}")
        
        print("✅ All model access tests passed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_policy_access()
