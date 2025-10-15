#!/usr/bin/env python3
"""
Test database connection and model access
"""

import os
import sys
import django

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from grc.models import Audit, AuditDocument, Policy, SubPolicy

def test_database():
    """Test database connection and model access"""
    try:
        print("🔍 Testing database connection...")
        
        # Test Audit model
        print("📊 Testing Audit model...")
        audits = Audit.objects.all()[:5]
        print(f"✅ Found {len(audits)} audits")
        for audit in audits:
            print(f"  - Audit {audit.AuditId}: {audit.Title} (Type: {audit.AuditType})")
        
        # Test Policy model
        print("\n📊 Testing Policy model...")
        policies = Policy.objects.all()[:5]
        print(f"✅ Found {len(policies)} policies")
        for policy in policies:
            print(f"  - Policy {policy.PolicyId}: {policy.PolicyName}")
        
        # Test SubPolicy model
        print("\n📊 Testing SubPolicy model...")
        subpolicies = SubPolicy.objects.all()[:5]
        print(f"✅ Found {len(subpolicies)} subpolicies")
        for subpolicy in subpolicies:
            print(f"  - SubPolicy {subpolicy.SubPolicyId}: {subpolicy.SubPolicyName}")
        
        # Test AuditDocument model
        print("\n📊 Testing AuditDocument model...")
        try:
            documents = AuditDocument.objects.all()[:5]
            print(f"✅ Found {len(documents)} audit documents")
            for doc in documents:
                print(f"  - Document {doc.DocumentId}: {doc.DocumentName}")
        except Exception as e:
            print(f"❌ Error accessing AuditDocument: {e}")
        
        print("\n✅ Database connection test completed successfully!")
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_database()
