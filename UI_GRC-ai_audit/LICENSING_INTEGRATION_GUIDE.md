# Vardaan Licensing System Integration Guide

## Overview

This licensing system provides a complete solution for managing software licenses in your application. It includes functions for generating random license codes, verifying licenses via API, and saving new licenses via API.

## Features

- **License Generation**: Generate random or secure license codes
- **License Verification**: Verify licenses via REST API
- **License Creation**: Create new licenses via REST API
- **Format Validation**: Validate license code format
- **Error Handling**: Comprehensive error handling for API calls
- **Utility Functions**: Easy-to-use utility functions for quick operations

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements_licensing.txt
```

2. Import the licensing system:
```python
from licensing_system import VardaanLicensingSystem
```

## Quick Start

### Basic Usage

```python
# Initialize the licensing system
licensing = VardaanLicensingSystem()

# Generate a license code
license_code = licensing.generate_license_code()
print(f"Generated license: {license_code}")

# Create the license via API
result = licensing.create_license(license_code)
if result["success"]:
    print("License created successfully!")
else:
    print(f"Failed to create license: {result['error']}")

# Verify a license
verification = licensing.verify_license(license_code)
if verification["success"]:
    print("License is valid!")
else:
    print("License verification failed!")
```

### Using Utility Functions

```python
from licensing_system import generate_license_code, verify_license_code, create_license_code

# Generate a license code
license_code = generate_license_code(length=32, secure=True)

# Verify a license
result = verify_license_code(license_code)

# Create a license
result = create_license_code(license_code)
```

## API Endpoints

The system uses the following API endpoints based on your Postman collection:

- **License Verification**: `GET /licenseverification?license={license_code}`
- **License Creation**: `POST /license` with JSON body `{"license": "license_code"}`

## Integration Examples

### 1. Application Startup License Check

```python
def check_application_license():
    licensing = VardaanLicensingSystem()
    
    # Get stored license from your application
    stored_license = get_stored_license()  # Your function to get stored license
    
    if not stored_license:
        return False, "No license found"
    
    # Verify the license
    verification = licensing.verify_license(stored_license)
    
    if verification["success"]:
        return True, "License valid"
    else:
        return False, f"License invalid: {verification.get('error', 'Unknown error')}"

# Usage
is_valid, message = check_application_license()
if not is_valid:
    print(f"License check failed: {message}")
    # Handle invalid license (show license input dialog, etc.)
else:
    print("Application licensed successfully!")
```

### 2. License Generation for Distribution

```python
def generate_distribution_licenses(count=10):
    licensing = VardaanLicensingSystem()
    licenses = []
    
    for i in range(count):
        result = licensing.generate_and_create_license(secure=True)
        if result["success"]:
            licenses.append(result["license_code"])
            print(f"Generated license {i+1}: {result['license_code']}")
        else:
            print(f"Failed to generate license {i+1}")
    
    return licenses

# Generate 10 licenses for distribution
distribution_licenses = generate_distribution_licenses(10)
```

### 3. License Validation in Web Application

```python
from flask import Flask, request, jsonify
from licensing_system import VardaanLicensingSystem

app = Flask(__name__)
licensing = VardaanLicensingSystem()

@app.route('/validate-license', methods=['POST'])
def validate_license():
    data = request.get_json()
    license_code = data.get('license')
    
    if not license_code:
        return jsonify({'error': 'License code required'}), 400
    
    # Validate format first
    if not licensing.validate_license_format(license_code):
        return jsonify({'error': 'Invalid license format'}), 400
    
    # Verify via API
    verification = licensing.verify_license(license_code)
    
    if verification["success"]:
        return jsonify({
            'valid': True,
            'message': 'License is valid',
            'data': verification.get('data')
        })
    else:
        return jsonify({
            'valid': False,
            'message': 'License verification failed',
            'error': verification.get('error')
        }), 400

if __name__ == '__main__':
    app.run(debug=True)
```

### 4. Django Integration

```python
# models.py
from django.db import models
from licensing_system import VardaanLicensingSystem

class License(models.Model):
    license_code = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    
    def verify(self):
        licensing = VardaanLicensingSystem()
        verification = licensing.verify_license(self.license_code)
        
        if verification["success"]:
            self.is_active = True
            self.verified_at = timezone.now()
            self.save()
            return True
        else:
            self.is_active = False
            self.save()
            return False

# views.py
from django.http import JsonResponse
from .models import License

def verify_license_view(request):
    license_code = request.POST.get('license_code')
    
    if not license_code:
        return JsonResponse({'error': 'License code required'}, status=400)
    
    license_obj, created = License.objects.get_or_create(license_code=license_code)
    
    if license_obj.verify():
        return JsonResponse({'message': 'License verified successfully'})
    else:
        return JsonResponse({'error': 'License verification failed'}, status=400)
```

## Configuration

### Custom API Endpoint

```python
# Use a different API endpoint
licensing = VardaanLicensingSystem(base_url="https://your-api-server.com/")
```

### Error Handling

```python
def safe_license_verification(license_code):
    try:
        licensing = VardaanLicensingSystem()
        result = licensing.verify_license(license_code)
        
        if result["success"]:
            return True, result.get("data")
        else:
            return False, result.get("error", "Verification failed")
            
    except Exception as e:
        return False, f"System error: {str(e)}"

# Usage
is_valid, data_or_error = safe_license_verification("YOUR-LICENSE-CODE")
```

## Security Considerations

1. **Secure License Generation**: Use `generate_secure_license_code()` for production licenses
2. **API Security**: Ensure your API endpoints are secured with proper authentication
3. **License Storage**: Store licenses securely in your application
4. **Network Security**: Use HTTPS for all API communications
5. **Rate Limiting**: Implement rate limiting for license verification requests

## Troubleshooting

### Common Issues

1. **Connection Errors**: Check if the API endpoint is accessible
2. **Invalid License Format**: Ensure license codes follow the expected format
3. **API Timeout**: Increase timeout values for slow network connections
4. **Authentication Errors**: Verify API credentials if required

### Debug Mode

```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# This will show detailed HTTP requests and responses
licensing = VardaanLicensingSystem()
```

## License Code Format

The system generates license codes in the format: `XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX`

- 32 characters total (excluding hyphens)
- Alphanumeric characters only
- Hyphens for readability
- No confusing characters (0, O, 1, l, I)

## Support

For issues or questions about the licensing system:

1. Check the error messages in the API responses
2. Verify your API endpoint configuration
3. Ensure network connectivity to the licensing server
4. Review the example code for proper usage patterns
