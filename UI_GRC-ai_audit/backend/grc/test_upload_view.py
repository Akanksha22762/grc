"""
Test upload view for AI audit document upload testing
"""

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@csrf_exempt
@require_http_methods(["POST"])
def test_upload_view(request, audit_id):
    """
    Test endpoint for AI audit document upload
    """
    try:
        # Get uploaded file
        if 'file' not in request.FILES:
            return JsonResponse({
                'success': False,
                'error': 'No file provided'
            }, status=400)
        
        file = request.FILES['file']
        
        # Get additional data
        policy_id = request.POST.get('policy_id')
        subpolicy_id = request.POST.get('subpolicy_id')
        document_type = request.POST.get('document_type', 'document')
        
        # Simulate file processing
        file_info = {
            'filename': file.name,
            'size': file.size,
            'content_type': file.content_type,
            'audit_id': audit_id,
            'policy_id': policy_id,
            'subpolicy_id': subpolicy_id,
            'document_type': document_type
        }
        
        return JsonResponse({
            'success': True,
            'message': 'File uploaded successfully',
            'file_info': file_info,
            'audit_id': audit_id
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)
