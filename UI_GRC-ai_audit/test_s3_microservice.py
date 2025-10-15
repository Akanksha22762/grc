#!/usr/bin/env python3
"""
S3 Microservice Test Script
Tests upload, download, and export functionality
Microservice URL: http://13.233.147.73:3000
"""

import requests
import json
import os
import time
from datetime import datetime
from pathlib import Path

class S3MicroserviceClient:
    def __init__(self, base_url="http://13.233.147.73:3000", aws_credentials=None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        
        # Default AWS credentials (you can override these)
        self.aws_credentials = aws_credentials or {
            'awsAccessKey': 'AKIAW76SP14WHQGXV47T',
            'awsSecretKey': 'wJLUGFOQtXYOqzhyvmM2ljZPVbW+LTLJo2ft3A',
            'awsRegion': 'ap-south-1',
            'bucketName': 'vardaanwebsites'
        }
        
    def test_health(self):
        """Test if the microservice is healthy"""
        print("🏥 Testing microservice health...")
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=10)
            response.raise_for_status()
            health_data = response.json()
            
            print(f"✅ Service Status: {health_data.get('status', 'Unknown')}")
            print(f"📋 Service: {health_data.get('service', 'Unknown')}")
            print(f"🔢 Version: {health_data.get('version', 'Unknown')}")
            print(f"⏰ Timestamp: {health_data.get('timestamp', 'Unknown')}")
            
            if 'endpoints' in health_data:
                print("🔗 Available endpoints:")
                for endpoint in health_data['endpoints']:
                    print(f"   - {endpoint}")
            
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Health check failed: {e}")
            return False
    
    def create_test_file(self, filename="test_file.txt", content=None):
        """Create a test file for uploading"""
        if content is None:
            content = f"""Test File Created at {datetime.now()}
This is a test file for S3 microservice upload testing.
Content: Lorem ipsum dolor sit amet, consectetur adipiscing elit.
Timestamp: {time.time()}
Random data: {os.urandom(10).hex()}
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        file_size = os.path.getsize(filename)
        print(f"📄 Created test file: {filename} ({file_size} bytes)")
        return filename, file_size
    
    def test_upload(self, user_id="test_user", filename=None):
        """Test file upload functionality"""
        print("\n📤 Testing file upload...")
        
        # Create test file if not provided
        if filename is None:
            filename, file_size = self.create_test_file("upload_test.txt")
        else:
            file_size = os.path.getsize(filename) if os.path.exists(filename) else 0
        
        try:
            url = f"{self.base_url}/api/upload/{user_id}/{os.path.basename(filename)}"
            print(f"🔗 Upload URL: {url}")
            
            with open(filename, 'rb') as file:
                files = {'file': (os.path.basename(filename), file, 'text/plain')}
                
                # Include AWS credentials in the request
                data = self.aws_credentials.copy()
                
                print(f"📁 Uploading: {os.path.basename(filename)} ({file_size} bytes)")
                print(f"🔑 Using AWS credentials: {self.aws_credentials['awsAccessKey'][:10]}...")
                response = self.session.post(url, files=files, data=data, timeout=120)
                
                print(f"📊 Response Status: {response.status_code}")
                
                if response.status_code == 200:
                    result = response.json()
                    print("✅ Upload successful!")
                    print(f"📋 Response: {json.dumps(result, indent=2)}")
                    
                    # Extract S3 key for download test
                    s3_key = result.get('s3Key') or result.get('key') or result.get('fileKey')
                    return {
                        'success': True,
                        's3_key': s3_key,
                        'filename': os.path.basename(filename),
                        'response': result
                    }
                else:
                    print(f"❌ Upload failed with status {response.status_code}")
                    print(f"📝 Response: {response.text}")
                    return {'success': False, 'error': response.text}
                    
        except requests.exceptions.RequestException as e:
            print(f"❌ Upload request failed: {e}")
            return {'success': False, 'error': str(e)}
        
        except Exception as e:
            print(f"❌ Upload error: {e}")
            return {'success': False, 'error': str(e)}
        
        finally:
            # Clean up test file
            if filename and os.path.exists(filename) and filename.startswith("upload_test"):
                os.remove(filename)
                print(f"🧹 Cleaned up test file: {filename}")
    
    def test_download(self, s3_key, filename, download_path="./downloads"):
        """Test file download functionality"""
        print(f"\n⬇️ Testing file download...")
        print(f"🔑 S3 Key: {s3_key}")
        print(f"📄 Filename: {filename}")
        
        try:
            # Create downloads directory
            os.makedirs(download_path, exist_ok=True)
            
            url = f"{self.base_url}/api/download"
            params = {
                's3Key': s3_key,
                'fileName': filename
            }
            # Include AWS credentials in parameters
            params.update(self.aws_credentials)
            
            print(f"🔗 Download URL: {url}")
            print(f"📋 Parameters: s3Key={s3_key}, fileName={filename}, credentials=***")
            
            response = self.session.get(url, params=params, timeout=60)
            print(f"📊 Response Status: {response.status_code}")
            
            if response.status_code == 200:
                # Save downloaded file
                download_filename = os.path.join(download_path, f"downloaded_{filename}")
                
                with open(download_filename, 'wb') as f:
                    f.write(response.content)
                
                file_size = len(response.content)
                print(f"✅ Download successful!")
                print(f"💾 Saved to: {download_filename} ({file_size} bytes)")
                
                # Display content if it's a text file
                if filename.endswith('.txt') and file_size < 1000:
                    try:
                        with open(download_filename, 'r', encoding='utf-8') as f:
                            content = f.read()
                        print(f"📝 File content preview:\n{content[:500]}...")
                    except:
                        print("📝 File content: (binary data)")
                
                return {
                    'success': True,
                    'download_path': download_filename,
                    'file_size': file_size
                }
            else:
                print(f"❌ Download failed with status {response.status_code}")
                print(f"📝 Response: {response.text}")
                return {'success': False, 'error': response.text}
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Download request failed: {e}")
            return {'success': False, 'error': str(e)}
        
        except Exception as e:
            print(f"❌ Download error: {e}")
            return {'success': False, 'error': str(e)}
    
    def test_export(self, export_type="json", user_id="test_user", filename="export_test"):
        """Test data export functionality"""
        print(f"\n📊 Testing data export ({export_type})...")
        
        # Sample data to export
        test_data = {
            "records": [
                {
                    "id": 1,
                    "name": "Test Record 1",
                    "timestamp": datetime.now().isoformat(),
                    "status": "active",
                    "metadata": {
                        "category": "test",
                        "priority": "high"
                    }
                },
                {
                    "id": 2,
                    "name": "Test Record 2",
                    "timestamp": datetime.now().isoformat(),
                    "status": "pending",
                    "metadata": {
                        "category": "sample",
                        "priority": "medium"
                    }
                },
                {
                    "id": 3,
                    "name": "Test Record 3",
                    "timestamp": datetime.now().isoformat(),
                    "status": "completed",
                    "metadata": {
                        "category": "demo",
                        "priority": "low"
                    }
                }
            ],
            "summary": {
                "total_records": 3,
                "export_timestamp": datetime.now().isoformat(),
                "export_type": export_type
            }
        }
        
        try:
            url = f"{self.base_url}/api/export/{export_type}/{user_id}/{filename}"
            print(f"🔗 Export URL: {url}")
            
            # For CSV/XLSX exports, send just the records array
            if export_type in ['csv', 'xlsx']:
                payload = {
                    "data": test_data['records']
                }
            else:
                payload = {
                    "data": test_data
                }
            # Include AWS credentials in payload
            payload.update(self.aws_credentials)
            
            print(f"📦 Exporting {len(test_data['records'])} records...")
            print(f"🔑 Using AWS credentials: {self.aws_credentials['awsAccessKey'][:10]}...")
            response = self.session.post(url, json=payload, timeout=120)
            
            print(f"📊 Response Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Export successful!")
                print(f"📋 Response: {json.dumps(result, indent=2)}")
                
                return {
                    'success': True,
                    'response': result,
                    'export_type': export_type
                }
            else:
                print(f"❌ Export failed with status {response.status_code}")
                print(f"📝 Response: {response.text}")
                return {'success': False, 'error': response.text}
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Export request failed: {e}")
            return {'success': False, 'error': str(e)}
        
        except Exception as e:
            print(f"❌ Export error: {e}")
            return {'success': False, 'error': str(e)}
    
    def run_full_test(self):
        """Run complete test suite"""
        print("🚀 S3 Microservice Test Suite")
        print("=" * 60)
        print(f"🌐 Testing microservice at: {self.base_url}")
        print(f"⏰ Test started at: {datetime.now()}")
        print("=" * 60)
        
        results = {
            'health': False,
            'upload': False,
            'download': False,
            'export': False
        }
        
        # Test 1: Health Check
        results['health'] = self.test_health()
        
        if not results['health']:
            print("\n❌ Health check failed. Stopping tests.")
            return results
        
        # Test 2: Upload
        print("\n" + "="*60)
        upload_result = self.test_upload()
        results['upload'] = upload_result.get('success', False)
        
        # Test 3: Download (if upload was successful)
        if results['upload'] and upload_result.get('s3_key'):
            print("\n" + "="*60)
            download_result = self.test_download(
                upload_result['s3_key'], 
                upload_result['filename']
            )
            results['download'] = download_result.get('success', False)
        else:
            print("\n⚠️ Skipping download test (upload failed or no S3 key)")
        
        # Test 4: Export
        print("\n" + "="*60)
        export_result = self.test_export("json")
        results['export'] = export_result.get('success', False)
        
        # Test additional export formats
        for export_format in ['csv', 'xlsx']:
            print(f"\n📊 Testing {export_format.upper()} export...")
            additional_export = self.test_export(export_format)
            if additional_export.get('success'):
                print(f"✅ {export_format.upper()} export successful!")
            else:
                print(f"❌ {export_format.upper()} export failed")
        
        # Summary
        print("\n" + "="*60)
        print("📊 TEST SUMMARY")
        print("="*60)
        
        total_tests = len(results)
        passed_tests = sum(1 for result in results.values() if result)
        
        for test_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{test_name.upper():<15} {status}")
        
        print(f"\nOverall: {passed_tests}/{total_tests} tests passed")
        
        if passed_tests == total_tests:
            print("🎉 All tests passed! Microservice is working correctly.")
        else:
            print("⚠️ Some tests failed. Check the logs above for details.")
        
        return results

def main():
    """Main test function"""
    try:
        # Initialize client
        client = S3MicroserviceClient()
        
        # Run full test suite
        results = client.run_full_test()
        
        # Exit with appropriate code
        if all(results.values()):
            exit(0)  # Success
        else:
            exit(1)  # Some tests failed
            
    except KeyboardInterrupt:
        print("\n\n⚠️ Tests interrupted by user")
        exit(130)
    
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        exit(1)

if __name__ == "__main__":
    main()
