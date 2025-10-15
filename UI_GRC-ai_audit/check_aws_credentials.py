#!/usr/bin/env python3
"""
Check AWS credentials in database and test different formats
"""

import os
import sys
import django
from django.db import connection

# Setup Django
sys.path.append('backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    django.setup()
    print("✅ Django setup successful")
except Exception as e:
    print(f"❌ Django setup failed: {e}")
    exit(1)

def check_aws_credentials():
    """Check what AWS credentials are actually stored in the database"""
    try:
        cursor = connection.cursor()
        
        # Check if table exists
        cursor.execute("SHOW TABLES LIKE 'aws_credentials'")
        table_exists = cursor.fetchone()
        
        if not table_exists:
            print("❌ Table 'aws_credentials' does not exist")
            return None
        
        print("✅ Table 'aws_credentials' exists")
        
        # Get all credentials
        cursor.execute("SELECT * FROM aws_credentials")
        results = cursor.fetchall()
        
        if not results:
            print("⚠️ No AWS credentials found in database")
            return None
        
        # Get column names
        cursor.execute("DESCRIBE aws_credentials")
        columns = [row[0] for row in cursor.fetchall()]
        
        print(f"📋 Found {len(results)} credential record(s)")
        print(f"📋 Columns: {columns}")
        
        for i, row in enumerate(results):
            print(f"\n🔑 Credential Record {i+1}:")
            for j, column in enumerate(columns):
                value = row[j] if j < len(row) else None
                if column in ['accessKey', 'awsAccessKey'] and value:
                    print(f"   {column}: {value[:10]}...")
                elif column in ['secretKey', 'awsSecretKey'] and value:
                    print(f"   {column}: {value[:10]}...")
                else:
                    print(f"   {column}: {value}")
        
        # Return the first record for testing
        if results:
            first_record = {}
            for j, column in enumerate(columns):
                if j < len(results[0]):
                    first_record[column] = results[0][j]
            return first_record
        
        return None
        
    except Exception as e:
        print(f"❌ Error checking credentials: {e}")
        return None

if __name__ == "__main__":
    credentials = check_aws_credentials()
    
    if credentials:
        print(f"\n✅ Database credentials retrieved successfully")
        
        # Try to create test formats
        formats = []
        
        # Format 1: Direct column names
        if 'accessKey' in credentials and 'secretKey' in credentials:
            formats.append({
                'name': 'Direct DB Format',
                'data': {
                    'awsAccessKey': credentials['accessKey'],
                    'awsSecretKey': credentials['secretKey'],
                    'awsRegion': credentials.get('region', 'ap-south-1'),
                    'bucketName': credentials.get('bucketName', 'vardaanwebsites')
                }
            })
        
        # Format 2: Alternative naming
        formats.append({
            'name': 'Alternative Format',
            'data': {
                'accessKey': credentials.get('accessKey', ''),
                'secretKey': credentials.get('secretKey', ''),
                'region': credentials.get('region', ''),
                'bucketName': credentials.get('bucketName', '')
            }
        })
        
        # Format 3: AWS SDK format
        formats.append({
            'name': 'AWS SDK Format',
            'data': {
                'AWS_ACCESS_KEY_ID': credentials.get('accessKey', ''),
                'AWS_SECRET_ACCESS_KEY': credentials.get('secretKey', ''),
                'AWS_REGION': credentials.get('region', ''),
                'S3_BUCKET': credentials.get('bucketName', '')
            }
        })
        
        print(f"\n📋 Generated {len(formats)} credential formats to test:")
        for i, fmt in enumerate(formats, 1):
            print(f"\n{i}. {fmt['name']}:")
            for key, value in fmt['data'].items():
                if 'secret' in key.lower() or 'Secret' in key:
                    print(f"   {key}: {value[:10] if value else 'None'}...")
                else:
                    print(f"   {key}: {value}")
    else:
        print("❌ Could not retrieve credentials from database")
