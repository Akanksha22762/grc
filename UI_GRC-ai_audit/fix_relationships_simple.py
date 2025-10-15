#!/usr/bin/env python
"""
Simple Policy-Subpolicy Relationship Fix Script
==============================================

This script fixes the incorrect policy-subpolicy relationships in the database.
"""

import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

def show_current_relationships():
    """Show current relationships"""
    print("🔍 Current Policy-Subpolicy Relationships:")
    print("=" * 50)
    
    for policy in Policy.objects.all()[:10]:  # Show first 10 policies
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        print(f"\nPolicy: {policy.PolicyName or 'Unknown'} (ID: {policy.PolicyId})")
        print(f"  Category: {policy.PolicyCategory or 'Unknown'}")
        print(f"  Subpolicies: {subpolicies.count()}")
        for sp in subpolicies[:3]:  # Show first 3 subpolicies
            print(f"    - {sp.SubPolicyName or 'Unknown'}")

def fix_relationships():
    """Fix the relationships based on logical matching"""
    print("\n🔧 Fixing relationships...")
    
    changes_made = 0
    
    # Get all subpolicies
    subpolicies = SubPolicy.objects.all()
    
    for subpolicy in subpolicies:
        subpolicy_name = (subpolicy.SubPolicyName or '').lower()
        current_policy_id = subpolicy.PolicyId
        
        # Find the best matching policy
        best_policy = None
        best_score = 0
        
        for policy in Policy.objects.all():
            score = 0
            policy_name = (policy.PolicyName or '').lower()
            policy_category = (policy.PolicyCategory or '').lower()
            
            # Define keyword matching rules
            if 'physical' in policy_name or 'facility' in policy_name:
                if any(word in subpolicy_name for word in ['physical', 'facility', 'access', 'visitor', 'building']):
                    score += 3
            
            if 'data' in policy_name or 'privacy' in policy_name:
                if any(word in subpolicy_name for word in ['data', 'privacy', 'personal', 'gdpr', 'pii']):
                    score += 3
            
            if 'access' in policy_name or 'control' in policy_name:
                if any(word in subpolicy_name for word in ['access', 'authentication', 'authorization', 'user', 'role']):
                    score += 3
            
            if 'business' in policy_name or 'continuity' in policy_name:
                if any(word in subpolicy_name for word in ['continuity', 'disaster', 'recovery', 'backup', 'soar']):
                    score += 3
            
            if 'compliance' in policy_name or 'regulatory' in policy_name:
                if any(word in subpolicy_name for word in ['compliance', 'regulatory', 'audit', 'governance', 'records']):
                    score += 3
            
            if 'risk' in policy_name or 'management' in policy_name:
                if any(word in subpolicy_name for word in ['risk', 'assessment', 'mitigation', 'monitoring']):
                    score += 3
            
            if 'supplier' in policy_name or 'vendor' in policy_name:
                if any(word in subpolicy_name for word in ['supplier', 'vendor', 'third-party', 'outsourcing']):
                    score += 3
            
            if 'development' in policy_name or 'secure' in policy_name:
                if any(word in subpolicy_name for word in ['development', 'code', 'sdlc', 'secure', 'application']):
                    score += 3
            
            if 'operations' in policy_name:
                if any(word in subpolicy_name for word in ['operations', 'operational', 'monitoring', 'maintenance']):
                    score += 3
            
            if 'awareness' in policy_name or 'training' in policy_name:
                if any(word in subpolicy_name for word in ['awareness', 'training', 'education']):
                    score += 3
            
            if score > best_score:
                best_score = score
                best_policy = policy
        
        # If we found a better match and it's different from current
        if best_policy and best_score > 0 and best_policy.PolicyId != current_policy_id:
            print(f"\nMoving: {subpolicy.SubPolicyName}")
            print(f"  From: Policy ID {current_policy_id}")
            print(f"  To: {best_policy.PolicyName} (ID: {best_policy.PolicyId}) [Score: {best_score}]")
            
            subpolicy.PolicyId = best_policy.PolicyId
            subpolicy.save()
            changes_made += 1
    
    print(f"\n✅ Made {changes_made} changes")
    return changes_made

def validate_fixes():
    """Validate the fixes"""
    print("\n✅ Validated Relationships:")
    print("=" * 50)
    
    for policy in Policy.objects.all()[:10]:  # Show first 10 policies
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        if subpolicies.count() > 0:
            print(f"\nPolicy: {policy.PolicyName or 'Unknown'} (ID: {policy.PolicyId})")
            print(f"  Category: {policy.PolicyCategory or 'Unknown'}")
            print(f"  Subpolicies: {subpolicies.count()}")
            for sp in subpolicies[:3]:  # Show first 3 subpolicies
                print(f"    - {sp.SubPolicyName or 'Unknown'}")

def main():
    """Main function"""
    print("🚀 Starting Policy-Subpolicy Relationship Fix")
    print("=" * 50)
    
    try:
        # Show current state
        show_current_relationships()
        
        # Fix relationships
        changes = fix_relationships()
        
        # Validate fixes
        validate_fixes()
        
        print(f"\n🎉 Fix completed! Made {changes} changes.")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
