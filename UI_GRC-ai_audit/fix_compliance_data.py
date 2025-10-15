#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, 'backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
django.setup()

from django.db import connection

def fix_compliance_data():
    with connection.cursor() as cursor:
        print("=== FIXING COMPLIANCE DATA ===")
        
        # Check if policy 2001 exists
        cursor.execute('SELECT PolicyId, PolicyName FROM policies WHERE PolicyId = 2001')
        policy = cursor.fetchone()
        if not policy:
            print("ERROR: Policy 2001 does not exist!")
            return
        
        print(f"Found policy: {policy[1]}")
        
        # Get subpolicies for policy 2001
        cursor.execute('SELECT SubPolicyId, SubPolicyName FROM subpolicies WHERE PolicyId = 2001 LIMIT 3')
        subpolicies = cursor.fetchall()
        
        if not subpolicies:
            print("ERROR: No subpolicies found for policy 2001!")
            return
        
        print(f"Found {len(subpolicies)} subpolicies")
        
        # Check current compliance count
        cursor.execute('''
            SELECT COUNT(*) FROM compliance c
            JOIN subpolicies sp ON c.SubPolicyId = sp.SubPolicyId
            WHERE sp.PolicyId = 2001
            AND c.PermanentTemporary = 'Permanent'
            AND c.Status = 'Approved'
            AND c.ActiveInactive = 'Active'
        ''')
        current_count = cursor.fetchone()[0]
        print(f"Current compliance count: {current_count}")
        
        if current_count > 0:
            print("Compliance data already exists!")
            return
        
        # Create compliance items
        compliance_items = [
            ('Access Control Implementation', 'Implement proper access controls for physical and logical access to facilities and systems', 'Technical', 'High', 'Mandatory'),
            ('Security Monitoring and Logging', 'Establish comprehensive security monitoring and logging mechanisms', 'Technical', 'High', 'Mandatory'),
            ('Incident Response Procedures', 'Develop and maintain incident response procedures for security incidents', 'Operational', 'Medium', 'Mandatory'),
            ('Data Backup and Recovery', 'Implement regular data backup and recovery procedures', 'Technical', 'Medium', 'Mandatory'),
            ('Security Awareness Training', 'Conduct regular security awareness training for all employees', 'Operational', 'Low', 'Optional')
        ]
        
        created_count = 0
        for sp_id, sp_name in subpolicies:
            print(f"\nCreating compliance items for subpolicy {sp_id}: {sp_name}")
            for title, desc, comp_type, criticality, mandatory in compliance_items:
                try:
                    cursor.execute('''
                        INSERT INTO compliance (ComplianceTitle, ComplianceItemDescription, ComplianceType, 
                                              Criticality, MandatoryOptional, SubPolicyId, PermanentTemporary, 
                                              Status, ActiveInactive, CreatedDate, UpdatedDate)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
                    ''', [title, desc, comp_type, criticality, mandatory, sp_id, 'Permanent', 'Approved', 'Active'])
                    created_count += 1
                    print(f"  ✓ Created: {title}")
                except Exception as e:
                    print(f"  ✗ Error creating {title}: {str(e)}")
        
        # Verify creation
        cursor.execute('''
            SELECT COUNT(*) FROM compliance c
            JOIN subpolicies sp ON c.SubPolicyId = sp.SubPolicyId
            WHERE sp.PolicyId = 2001
            AND c.PermanentTemporary = 'Permanent'
            AND c.Status = 'Approved'
            AND c.ActiveInactive = 'Active'
        ''')
        new_count = cursor.fetchone()[0]
        
        print(f"\n=== RESULTS ===")
        print(f"Total compliance items created: {created_count}")
        print(f"New compliance count for policy 2001: {new_count}")
        
        if new_count > 0:
            print("✅ SUCCESS: Compliance data has been created!")
        else:
            print("❌ ERROR: No compliance data was created!")

if __name__ == '__main__':
    fix_compliance_data()
