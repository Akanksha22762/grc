#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, 'backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
django.setup()

from django.db import connection

def check_and_create_compliance_data():
    with connection.cursor() as cursor:
        print("=== CHECKING DATABASE ===")
        
        # Check total compliance count
        cursor.execute('SELECT COUNT(*) FROM compliance')
        total = cursor.fetchone()[0]
        print(f'Total compliance items: {total}')
        
        # Check policy 2001 exists
        cursor.execute('SELECT PolicyId, PolicyName FROM policies WHERE PolicyId = 2001')
        policy = cursor.fetchone()
        if policy:
            print(f'Policy 2001 exists: {policy[1]}')
        else:
            print('Policy 2001 does not exist!')
            return
        
        # Check subpolicies for policy 2001
        cursor.execute('SELECT SubPolicyId, SubPolicyName FROM subpolicies WHERE PolicyId = 2001 LIMIT 5')
        subpolicies = cursor.fetchall()
        print(f'Subpolicies for policy 2001: {len(subpolicies)}')
        for sp in subpolicies:
            print(f'  - {sp[0]}: {sp[1]}')
        
        # Check compliance count for policy 2001
        cursor.execute('''
            SELECT COUNT(*) FROM compliance c
            JOIN subpolicies sp ON c.SubPolicyId = sp.SubPolicyId
            WHERE sp.PolicyId = 2001
            AND c.PermanentTemporary = 'Permanent'
            AND c.Status = 'Approved'
            AND c.ActiveInactive = 'Active'
        ''')
        policy_2001_count = cursor.fetchone()[0]
        print(f'Compliance items for policy 2001: {policy_2001_count}')
        
        # If no compliance data exists, create some
        if policy_2001_count == 0 and subpolicies:
            print("\n=== CREATING COMPLIANCE DATA ===")
            
            compliance_items = [
                ('Access Control Implementation', 'Implement proper access controls for physical and logical access', 'Technical', 'High', 'Mandatory'),
                ('Security Monitoring', 'Establish comprehensive security monitoring and logging', 'Technical', 'High', 'Mandatory'),
                ('Incident Response', 'Develop incident response procedures', 'Operational', 'Medium', 'Mandatory'),
                ('Data Backup', 'Implement regular data backup procedures', 'Technical', 'Medium', 'Mandatory'),
                ('Security Training', 'Conduct security awareness training', 'Operational', 'Low', 'Optional')
            ]
            
            created_count = 0
            for sp_id, sp_name in subpolicies:
                print(f'Creating compliance items for subpolicy {sp_id}: {sp_name}')
                for title, desc, comp_type, criticality, mandatory in compliance_items:
                    try:
                        cursor.execute('''
                            INSERT INTO compliance (ComplianceTitle, ComplianceItemDescription, ComplianceType, 
                                                  Criticality, MandatoryOptional, SubPolicyId, PermanentTemporary, 
                                                  Status, ActiveInactive, CreatedDate, UpdatedDate)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
                        ''', [title, desc, comp_type, criticality, mandatory, sp_id, 'Permanent', 'Approved', 'Active'])
                        created_count += 1
                        print(f'  ✓ Created: {title}')
                    except Exception as e:
                        print(f'  ✗ Error creating {title}: {str(e)}')
            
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
            print(f'\nTotal compliance items created: {created_count}')
            print(f'New compliance count for policy 2001: {new_count}')
        else:
            print('Compliance data already exists or no subpolicies found')

if __name__ == '__main__':
    check_and_create_compliance_data()
