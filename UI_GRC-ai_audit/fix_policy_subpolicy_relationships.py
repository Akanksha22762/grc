#!/usr/bin/env python
"""
Policy-Subpolicy Relationship Fix Script
========================================

This script fixes the incorrect policy-subpolicy relationships in the database
by matching subpolicies to their logically appropriate policies based on:
- Subpolicy name keywords
- Policy category and type
- Logical domain matching

Usage: python fix_policy_subpolicy_relationships.py
"""

import os
import sys
import django
import json
from datetime import datetime

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Policy, SubPolicy

def create_backup():
    """Create a backup of current relationships"""
    print("📋 Creating backup of current relationships...")
    
    backup_data = {
        'timestamp': datetime.now().isoformat(),
        'policies': [],
        'subpolicies': []
    }
    
    # Backup policies
    for policy in Policy.objects.all():
        backup_data['policies'].append({
            'PolicyId': policy.PolicyId,
            'PolicyName': str(policy.PolicyName),
            'PolicyCategory': str(policy.PolicyCategory),
            'PolicyType': str(policy.PolicyType)
        })
    
    # Backup subpolicies with current relationships
    for subpolicy in SubPolicy.objects.all():
        backup_data['subpolicies'].append({
            'SubPolicyId': subpolicy.SubPolicyId,
            'SubPolicyName': str(subpolicy.SubPolicyName),
            'CurrentPolicyId': subpolicy.PolicyId,
            'Status': str(subpolicy.Status)
        })
    
    # Save backup
    with open('policy_subpolicy_backup.json', 'w') as f:
        json.dump(backup_data, f, indent=2)
    
    print(f"✅ Backup saved to policy_subpolicy_backup.json")
    return backup_data

def analyze_relationships():
    """Analyze current relationships and identify issues"""
    print("\n🔍 Analyzing current relationships...")
    
    issues = []
    for policy in Policy.objects.all():
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        print(f"\nPolicy: {policy.PolicyName} (ID: {policy.PolicyId})")
        print(f"  Category: {policy.PolicyCategory}")
        print(f"  Type: {policy.PolicyType}")
        print(f"  Subpolicies: {subpolicies.count()}")
        
        for sp in subpolicies[:3]:
            print(f"    - {sp.SubPolicyName}")
            # Check if subpolicy name matches policy domain
            if not is_logical_match(sp.SubPolicyName, policy.PolicyName, policy.PolicyCategory):
                issues.append({
                    'subpolicy_id': sp.SubPolicyId,
                    'subpolicy_name': sp.SubPolicyName,
                    'current_policy_id': policy.PolicyId,
                    'current_policy_name': policy.PolicyName,
                    'issue': 'Subpolicy name does not match policy domain'
                })
    
    print(f"\n❌ Found {len(issues)} relationship issues")
    return issues

def is_logical_match(subpolicy_name, policy_name, policy_category):
    """Check if a subpolicy logically belongs to a policy"""
    subpolicy_lower = subpolicy_name.lower()
    policy_lower = policy_name.lower()
    category_lower = policy_category.lower()
    
    # Define keyword mappings
    domain_keywords = {
        'physical security': ['facility', 'physical', 'access', 'visitor', 'building', 'premises', 'security'],
        'data privacy': ['privacy', 'data', 'personal', 'gdpr', 'pii', 'classification'],
        'access control': ['access', 'authentication', 'authorization', 'user', 'role', 'permission'],
        'business continuity': ['continuity', 'disaster', 'recovery', 'backup', 'resilience'],
        'compliance': ['compliance', 'regulatory', 'audit', 'governance', 'standard'],
        'risk management': ['risk', 'assessment', 'mitigation', 'monitoring'],
        'supplier security': ['supplier', 'vendor', 'third-party', 'outsourcing'],
        'secure development': ['development', 'code', 'sdlc', 'secure coding', 'application'],
        'operations': ['operations', 'operational', 'monitoring', 'maintenance'],
        'awareness': ['awareness', 'training', 'education', 'security awareness']
    }
    
    # Check if subpolicy keywords match policy domain
    for domain, keywords in domain_keywords.items():
        if any(keyword in policy_lower or keyword in category_lower for keyword in keywords):
            if any(keyword in subpolicy_lower for keyword in keywords):
                return True
    
    return False

def find_correct_policy(subpolicy_name):
    """Find the most appropriate policy for a subpolicy"""
    subpolicy_lower = subpolicy_name.lower()
    
    # Define subpolicy to policy mapping rules
    mapping_rules = {
        'physical security': ['facility', 'physical', 'access', 'visitor', 'building', 'premises'],
        'data privacy': ['privacy', 'data', 'personal', 'gdpr', 'pii', 'classification'],
        'access control': ['access', 'authentication', 'authorization', 'user', 'role', 'permission'],
        'business continuity': ['continuity', 'disaster', 'recovery', 'backup', 'resilience', 'soar'],
        'compliance': ['compliance', 'regulatory', 'audit', 'governance', 'standard', 'records'],
        'risk management': ['risk', 'assessment', 'mitigation', 'monitoring'],
        'supplier security': ['supplier', 'vendor', 'third-party', 'outsourcing'],
        'secure development': ['development', 'code', 'sdlc', 'secure coding', 'application'],
        'operations': ['operations', 'operational', 'monitoring', 'maintenance'],
        'awareness': ['awareness', 'training', 'education', 'security awareness']
    }
    
    # Find the best matching policy
    best_match = None
    best_score = 0
    
    for policy in Policy.objects.all():
        score = 0
        policy_lower = policy.PolicyName.lower()
        category_lower = policy.PolicyCategory.lower()
        
        # Check against mapping rules
        for domain, keywords in mapping_rules.items():
            if any(keyword in policy_lower or keyword in category_lower for keyword in keywords):
                if any(keyword in subpolicy_lower for keyword in keywords):
                    score += 2  # High score for direct keyword match
        
        # Additional scoring based on policy name similarity
        if any(word in policy_lower for word in subpolicy_lower.split() if len(word) > 3):
            score += 1
        
        if score > best_score:
            best_score = score
            best_match = policy
    
    return best_match, best_score

def fix_relationships():
    """Fix the policy-subpolicy relationships"""
    print("\n🔧 Fixing policy-subpolicy relationships...")
    
    changes_made = []
    subpolicies = SubPolicy.objects.all()
    
    for subpolicy in subpolicies:
        print(f"\nProcessing: {subpolicy.SubPolicyName}")
        print(f"  Current Policy ID: {subpolicy.PolicyId}")
        
        # Find the correct policy
        correct_policy, score = find_correct_policy(subpolicy.SubPolicyName)
        
        if correct_policy and score > 0:
            if correct_policy.PolicyId != subpolicy.PolicyId:
                old_policy_id = subpolicy.PolicyId
                subpolicy.PolicyId = correct_policy.PolicyId
                subpolicy.save()
                
                changes_made.append({
                    'subpolicy_id': subpolicy.SubPolicyId,
                    'subpolicy_name': subpolicy.SubPolicyName,
                    'old_policy_id': old_policy_id,
                    'new_policy_id': correct_policy.PolicyId,
                    'new_policy_name': correct_policy.PolicyName,
                    'confidence_score': score
                })
                
                print(f"  ✅ Moved to: {correct_policy.PolicyName} (ID: {correct_policy.PolicyId}) [Score: {score}]")
            else:
                print(f"  ✅ Already correctly assigned")
        else:
            print(f"  ⚠️  No clear match found (keeping current assignment)")
    
    return changes_made

def validate_fixes(changes_made):
    """Validate the fixes by checking the new relationships"""
    print("\n✅ Validating fixes...")
    
    print("\nNew Policy-Subpolicy Relationships:")
    for policy in Policy.objects.all():
        subpolicies = SubPolicy.objects.filter(PolicyId=policy.PolicyId)
        if subpolicies.count() > 0:
            print(f"\nPolicy: {policy.PolicyName} (ID: {policy.PolicyId})")
            print(f"  Category: {policy.PolicyCategory}")
            print(f"  Subpolicies: {subpolicies.count()}")
            for sp in subpolicies:
                print(f"    - {sp.SubPolicyName}")
    
    print(f"\n📊 Summary:")
    print(f"  - Total changes made: {len(changes_made)}")
    print(f"  - Subpolicies with high confidence (>2): {len([c for c in changes_made if c['confidence_score'] > 2])}")
    print(f"  - Subpolicies with medium confidence (1-2): {len([c for c in changes_made if c['confidence_score'] <= 2])}")

def main():
    """Main function to run the fix process"""
    print("🚀 Starting Policy-Subpolicy Relationship Fix")
    print("=" * 50)
    
    try:
        # Step 1: Create backup
        backup_data = create_backup()
        
        # Step 2: Analyze current relationships
        issues = analyze_relationships()
        
        # Step 3: Fix relationships
        changes_made = fix_relationships()
        
        # Step 4: Validate fixes
        validate_fixes(changes_made)
        
        # Step 5: Save change log
        change_log = {
            'timestamp': datetime.now().isoformat(),
            'changes_made': changes_made,
            'total_changes': len(changes_made)
        }
        
        with open('policy_subpolicy_fix_log.json', 'w') as f:
            json.dump(change_log, f, indent=2)
        
        print(f"\n🎉 Fix completed successfully!")
        print(f"📋 Change log saved to: policy_subpolicy_fix_log.json")
        print(f"💾 Backup saved to: policy_subpolicy_backup.json")
        
    except Exception as e:
        print(f"\n❌ Error during fix process: {e}")
        print("💾 Backup is available to restore if needed")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
