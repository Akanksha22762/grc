#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

def fix_relationships():
    """Fix the policy-subpolicy relationships"""
    print("🔧 Fixing Policy-Subpolicy Relationships...")
    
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
            
            # Physical Security matching
            if 'physical' in policy_name or 'facility' in policy_name or 'visitor' in policy_name:
                if any(word in subpolicy_name for word in ['physical', 'facility', 'visitor', 'building', 'premises']):
                    score += 5
            
            # Data Privacy matching
            if 'data' in policy_name or 'privacy' in policy_name or 'protection' in policy_name:
                if any(word in subpolicy_name for word in ['data', 'privacy', 'personal', 'gdpr', 'pii', 'classification']):
                    score += 5
            
            # Access Control matching
            if 'access' in policy_name or 'control' in policy_name or 'authorization' in policy_name:
                if any(word in subpolicy_name for word in ['access', 'authentication', 'authorization', 'user', 'role', 'permission']):
                    score += 5
            
            # Business Continuity matching
            if 'business' in policy_name or 'continuity' in policy_name:
                if any(word in subpolicy_name for word in ['continuity', 'disaster', 'recovery', 'backup', 'soar', 'business']):
                    score += 5
            
            # Compliance matching
            if 'compliance' in policy_name or 'regulatory' in policy_name or 'records' in policy_name:
                if any(word in subpolicy_name for word in ['compliance', 'regulatory', 'audit', 'governance', 'records', 'retention']):
                    score += 5
            
            # Risk Management matching
            if 'risk' in policy_name or 'management' in policy_name:
                if any(word in subpolicy_name for word in ['risk', 'assessment', 'mitigation', 'monitoring', 'management']):
                    score += 5
            
            # Supplier Security matching
            if 'supplier' in policy_name or 'vendor' in policy_name:
                if any(word in subpolicy_name for word in ['supplier', 'vendor', 'third-party', 'outsourcing']):
                    score += 5
            
            # Secure Development matching
            if 'development' in policy_name or 'secure' in policy_name:
                if any(word in subpolicy_name for word in ['development', 'code', 'sdlc', 'secure', 'application']):
                    score += 5
            
            # Operations matching
            if 'operations' in policy_name or 'operational' in policy_name:
                if any(word in subpolicy_name for word in ['operations', 'operational', 'monitoring', 'maintenance']):
                    score += 5
            
            # Awareness matching
            if 'awareness' in policy_name or 'training' in policy_name or 'conduct' in policy_name:
                if any(word in subpolicy_name for word in ['awareness', 'training', 'education', 'conduct']):
                    score += 5
            
            # Information Security matching
            if 'information' in policy_name or 'security' in policy_name:
                if any(word in subpolicy_name for word in ['security', 'information', 'cloud', 'container', 'email', 'media']):
                    score += 3
            
            if score > best_score:
                best_score = score
                best_policy = policy
        
        # If we found a better match and it's different from current
        if best_policy and best_score > 0 and best_policy.PolicyId != current_policy_id:
            print(f"\nMoving: {subpolicy.SubPolicyName}")
            print(f"  From: Policy ID {current_policy_id}")
            print(f"  To: {best_policy.PolicyName} (ID: {best_policy.PolicyId}) [Score: {best_score}]")
            
            subpolicy.PolicyId = best_policy
            subpolicy.save()
            changes_made += 1
    
    print(f"\n✅ Made {changes_made} changes")
    return changes_made

def show_relationships():
    """Show current relationships"""
    print("\n📊 Current Relationships:")
    print("=" * 50)
    
    for policy in Policy.objects.all()[:8]:
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        if subpolicies.count() > 0:
            print(f"\nPolicy: {policy.PolicyName} (ID: {policy.PolicyId})")
            print(f"  Category: {policy.PolicyCategory}")
            print(f"  Subpolicies: {subpolicies.count()}")
            for sp in subpolicies[:3]:
                print(f"    - {sp.SubPolicyName}")

if __name__ == "__main__":
    print("🚀 Policy-Subpolicy Relationship Fix")
    print("=" * 50)
    
    # Show current state
    show_relationships()
    
    # Fix relationships
    changes = fix_relationships()
    
    # Show final state
    show_relationships()
    
    print(f"\n🎉 Fix completed! Made {changes} changes.")
