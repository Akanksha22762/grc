#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grc.settings')
django.setup()

from django.db import connection

def run_sql_file(path='create_perfect_ai_audit_table.sql'):
    try:
        # Read the SQL file
        with open(path, 'r') as f:
            sql_content = f.read()
        
        # Split by semicolon and execute each statement
        statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
        
        with connection.cursor() as cursor:
            for statement in statements:
                if statement:
                    print(f"Executing: {statement[:50]}...")
                    cursor.execute(statement)
                    print("✅ Success")
        
        print("\n🎉 All SQL statements executed successfully!")
        
        # Verify the table was created
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM ai_audit_data WHERE audit_id = 2082")
            count = cursor.fetchone()[0]
            print(f"📊 Found {count} records for audit 2082")
            
            cursor.execute("SELECT ai_processing_status, COUNT(*) FROM ai_audit_data WHERE audit_id = 2082 GROUP BY ai_processing_status")
            status_counts = cursor.fetchall()
            print(f"📈 Status counts: {status_counts}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Default to our audit type fix if provided via args
    path = sys.argv[1] if len(sys.argv) > 1 else 'fix_audit_audittype.sql'
    run_sql_file(path)
