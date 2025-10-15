from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
import json
import os
import shutil
import time
import threading
from pathlib import Path

# Import the processing modules
from ..uploadNist.all_integrated_upload import upload_pdf_and_extract_complete

# Global progress tracking
processing_status = {}

def update_progress(task_id, progress, message):
    """Update processing progress"""
    processing_status[task_id] = {
        'progress': progress,
        'message': message,
        'timestamp': time.time()
    }

def create_user_folder(userid):
    """
    Creates a folder with the name 'upload_userid' where userid is the provided user ID.
    If folder exists, deletes it and creates a new one.
    
    Args:
        userid (str): The user ID to create the folder for
        
    Returns:
        str: The path of the created folder
        
    Raises:
        OSError: If there's an error creating the folder
    """
    # Create folder name with the user ID
    folder_name = f"upload_{userid}"
    
    # Create the folder path in MEDIA_ROOT
    folder_path = os.path.join(settings.MEDIA_ROOT, folder_name)
    
    try:
        # Delete folder if it exists
        if os.path.exists(folder_path):
            shutil.rmtree(folder_path)
            print(f"Deleted existing folder: {folder_path}")
        
        # Create the new folder
        os.makedirs(folder_path)
        print(f"Created new folder: {folder_path}")
        
        return folder_path
        
    except OSError as e:
        print(f"Error creating folder '{folder_name}': {e}")
        raise

def save_uploaded_file(uploaded_file, user_folder):
    """
    Save the uploaded file to the user's folder.
    
    Args:
        uploaded_file: The uploaded file object
        user_folder (str): Path to the user's folder
        
    Returns:
        str: Path to the saved file
    """
    try:
        # Create the full file path
        file_path = os.path.join(user_folder, uploaded_file.name)
        
        # Save the file
        with open(file_path, 'wb+') as destination:
            for chunk in uploaded_file.chunks():
                destination.write(chunk)
        
        print(f"File saved successfully to: {file_path}")
        return file_path
        
    except Exception as e:
        print(f"Error saving file: {e}")
        raise

def process_document_background(userid, file_path, task_id):
    """
    Background processing function that calls the document processing steps.
    
    Args:
        userid (str): The user ID
        file_path (str): Path to the uploaded file
        task_id (str): Task ID for progress tracking
    """
    try:
        update_progress(task_id, 10, "Starting document processing...")
        
        # Call the integrated upload function from all_integrated_upload.py
        # This will execute the 4 steps as defined in the file
        result = upload_pdf_and_extract_complete(userid, file_path)
        
        if result["status"] == "success":
            update_progress(task_id, 100, "Document processing completed successfully!")
            # Store the result for later retrieval
            processing_status[task_id]["result"] = result
        else:
            update_progress(task_id, 100, f"Processing failed: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        update_progress(task_id, 100, f"Error during processing: {str(e)}")

@csrf_exempt
@require_http_methods(["POST"])
def upload_framework_file(request):
    """
    Main upload endpoint that handles file upload and starts processing.
    
    Expected request:
    - file: The uploaded file
    - userid: The user ID (optional, defaults to 'default')
    """
    try:
        # Check if file is provided
        if 'file' not in request.FILES:
            return JsonResponse({'error': 'No file provided'}, status=400)
        
        uploaded_file = request.FILES['file']
        
        # Get user ID from request, default to 'default' if not provided
        userid = request.POST.get('userid', 'default')
        
        # Validate file type
        allowed_extensions = ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls']
        file_extension = os.path.splitext(uploaded_file.name)[1].lower()
        
        if file_extension not in allowed_extensions:
            return JsonResponse({
                'error': f'File type not allowed. Allowed types: {", ".join(allowed_extensions)}'
            }, status=400)
        
        # Generate task ID for progress tracking
        task_id = f"upload_{int(time.time())}_{uploaded_file.name}"
        
        # Step 1: Create user folder (delete if exists, create new)
        try:
            user_folder = create_user_folder(userid)
        except Exception as e:
            return JsonResponse({'error': f'Failed to create user folder: {str(e)}'}, status=500)
        
        # Step 2: Save uploaded file to user folder
        try:
            file_path = save_uploaded_file(uploaded_file, user_folder)
        except Exception as e:
            return JsonResponse({'error': f'Failed to save uploaded file: {str(e)}'}, status=500)
        
        # Step 3: Start background processing
        update_progress(task_id, 5, "File uploaded successfully. Starting processing...")
        
        # Start processing in background thread
        thread = threading.Thread(
            target=process_document_background,
            args=(userid, file_path, task_id)
        )
        thread.daemon = True
        thread.start()
        
        return JsonResponse({
            'message': 'File uploaded successfully. Processing started.',
            'filename': uploaded_file.name,
            'file_path': file_path,
            'file_size': uploaded_file.size,
            'task_id': task_id,
            'processing': True,
            'file_type': file_extension,
            'user_folder': user_folder
        }, status=200)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def get_processing_status(request, task_id):
    """
    Get processing status for a task.
    
    Args:
        request: Django request object
        task_id (str): Task ID to get status for
    """
    try:
        if task_id in processing_status:
            status_data = processing_status[task_id]
            return JsonResponse({
                'task_id': task_id,
                'progress': status_data.get('progress', 0),
                'message': status_data.get('message', ''),
                'timestamp': status_data.get('timestamp', 0),
                'result': status_data.get('result', None)
            })
        else:
            return JsonResponse({
                'error': 'Task not found'
            }, status=404)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def get_sections(request, task_id):
    """
    Get extracted sections for a task.
    
    Args:
        request: Django request object
        task_id (str): Task ID to get sections for
    """
    try:
        if task_id not in processing_status:
            return JsonResponse({'error': 'Task not found'}, status=404)
        
        status_data = processing_status[task_id]
        result = status_data.get('result')
        
        if not result or result.get('status') != 'success':
            return JsonResponse({'error': 'Processing not completed or failed'}, status=400)
        
        # Extract sections from the result
        sections = []
        
        # If we have extracted sections directory
        if 'extracted_sections_dir' in result:
            sections_dir = result['extracted_sections_dir']
            if os.path.exists(sections_dir):
                # Read sections from the directory structure
                sections = read_sections_from_directory(sections_dir)
        
        return JsonResponse({
            'task_id': task_id,
            'sections': sections
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def get_sections_by_user(request, userid):
    """
    Get extracted sections for a specific user.
    
    Args:
        request: Django request object
        userid (str): User ID to get sections for
    """
    try:
        # Get sections from user folder
        sections = get_sections_from_user_folder(userid)
        
        if not sections:
            return JsonResponse({'error': 'No sections found for this user'}, status=404)
        
        return JsonResponse({
            'userid': userid,
            'sections': sections,
            'total_sections': len(sections)
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def list_user_folders(request):
    """
    List all available user folders.
    
    Args:
        request: Django request object
    """
    try:
        user_folders = find_user_folders()
        
        return JsonResponse({
            'user_folders': user_folders,
            'total_users': len(user_folders)
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def read_sections_from_directory(sections_dir):
    """
    Read sections from the extracted sections directory.
    
    Args:
        sections_dir (str): Path to the sections directory
        
    Returns:
        list: List of sections with their subsections
    """
    sections = []
    
    try:
        # Look for sections_index.json file
        index_file = os.path.join(sections_dir, 'sections_index.json')
        if os.path.exists(index_file):
            with open(index_file, 'r', encoding='utf-8') as f:
                index_data = json.load(f)
                
            # Extract sections from the index
            for section_info in index_data.get('sections_written', []):
                section = {
                    'id': len(sections),
                    'title': section_info.get('title', ''),
                    'selected': False,
                    'expanded': False,
                    'subsections': []
                }
                
                # Add subsections if they exist
                section_folder = os.path.join(sections_dir, 'sections', section_info.get('folder', ''))
                if os.path.exists(section_folder):
                    # Read content.json for section details
                    content_file = os.path.join(section_folder, 'content.json')
                    if os.path.exists(content_file):
                        with open(content_file, 'r', encoding='utf-8') as f:
                            content_data = json.load(f)
                            section['content'] = content_data.get('content', '')
                
                sections.append(section)
        
        return sections
        
    except Exception as e:
        print(f"Error reading sections from directory: {e}")
        return []

def get_sections_from_user_folder(userid):
    """
    Get sections from a user's folder by searching for the sections_index.json file.
    
    Args:
        userid (str): The user ID to search for
        
    Returns:
        list: List of sections with their titles and metadata
    """
    try:
        # Create the user folder path
        user_folder = os.path.join(settings.MEDIA_ROOT, f"upload_{userid}")
        
        if not os.path.exists(user_folder):
            print(f"User folder not found: {user_folder}")
            return []
        
        # Look for sections_index.json in the extracted_sections folder
        sections_index_path = os.path.join(user_folder, 'extracted_sections', 'sections_index.json')
        
        if not os.path.exists(sections_index_path):
            print(f"Sections index file not found: {sections_index_path}")
            return []
        
        # Read the sections index file
        with open(sections_index_path, 'r', encoding='utf-8') as f:
            sections_data = json.load(f)
        
        # Extract sections from the sections_written array
        sections = []
        for section_info in sections_data.get('sections_written', []):
            section = {
                'id': len(sections),
                'title': section_info.get('title', ''),
                'folder': section_info.get('folder', ''),
                'level': section_info.get('level', 1),
                'selected': False,
                'expanded': False,
                'subsections': []
            }
            
            # Check if there's a content.json file in the section folder
            section_folder = os.path.join(user_folder, 'extracted_sections', 'sections', section_info.get('folder', ''))
            content_file = os.path.join(section_folder, 'content.json')
            
            if os.path.exists(content_file):
                try:
                    with open(content_file, 'r', encoding='utf-8') as f:
                        content_data = json.load(f)
                        section['content'] = content_data.get('content', '')
                except Exception as e:
                    print(f"Error reading content file {content_file}: {e}")
                    section['content'] = ''
            else:
                section['content'] = ''
            
            # Check for extracted controls in the section folder
            extracted_controls_folder = os.path.join(section_folder, 'extracted_controls')
            if os.path.exists(extracted_controls_folder):
                try:
                    # Read control headings from control_headings.json
                    control_headings_file = os.path.join(extracted_controls_folder, 'control_headings.json')
                    if os.path.exists(control_headings_file):
                        with open(control_headings_file, 'r', encoding='utf-8') as f:
                            control_data = json.load(f)
                            
                        # Extract control names from the JSON structure
                        controls = control_data.get('controls', [])
                        for control in controls:
                            control_name = control.get('name', '')
                            if control_name:
                                subsection = {
                                    'id': len(section['subsections']),
                                    'title': control_name,
                                    'selected': False,
                                    'content': control.get('description', ''),
                                    'control_id': control.get('id', ''),
                                    'type': 'control'
                                }
                                section['subsections'].append(subsection)
                    
                    # Also check for subdirectories in extracted_controls
                    for item in os.listdir(extracted_controls_folder):
                        item_path = os.path.join(extracted_controls_folder, item)
                        if os.path.isdir(item_path):
                            # This is a control subfolder
                            subsection = {
                                'id': len(section['subsections']),
                                'title': item.replace('_', ' '),
                                'selected': False,
                                'content': f'Control folder: {item}',
                                'control_id': item,
                                'type': 'control_folder'
                            }
                            section['subsections'].append(subsection)
                            
                except Exception as e:
                    print(f"Error reading extracted controls from {extracted_controls_folder}: {e}")
            
            sections.append(section)
        
        print(f"Found {len(sections)} sections in user folder: {user_folder}")
        return sections
        
    except Exception as e:
        print(f"Error getting sections from user folder: {e}")
        return []

def find_user_folders():
    """
    Find all user folders in MEDIA_ROOT.
    
    Returns:
        list: List of user IDs that have folders
    """
    try:
        user_folders = []
        media_root = settings.MEDIA_ROOT
        
        if not os.path.exists(media_root):
            return user_folders
        
        # Look for folders that start with 'upload_'
        for item in os.listdir(media_root):
            item_path = os.path.join(media_root, item)
            if os.path.isdir(item_path) and item.startswith('upload_'):
                userid = item.replace('upload_', '')
                user_folders.append(userid)
        
        return user_folders
        
    except Exception as e:
        print(f"Error finding user folders: {e}")
        return []

@csrf_exempt
@require_http_methods(["POST"])
def load_default_data(request):
    """
    Load default framework data from main_default folder.
    
    Args:
        request: Django request object
    """
    try:
        # Path to the main_default folder
        main_default_folder = os.path.join(settings.MEDIA_ROOT, 'main_default')
        
        if not os.path.exists(main_default_folder):
            return JsonResponse({'error': 'Default data folder not found'}, status=404)
        
        # Check for extracted_sections folder
        extracted_sections_folder = os.path.join(main_default_folder, 'extracted_sections')
        if not os.path.exists(extracted_sections_folder):
            return JsonResponse({'error': 'Default extracted sections not found'}, status=404)
        
        # Read sections from the main_default folder
        sections = get_sections_from_main_default()
        
        if not sections:
            return JsonResponse({'error': 'No sections found in default data'}, status=404)
        
        # Generate a default task ID
        default_task_id = f"default_{int(time.time())}"
        
        return JsonResponse({
            'message': 'Default framework data loaded successfully',
            'task_id': default_task_id,
            'processing': False,
            'sections': sections,
            'total_sections': len(sections),
            'source': 'main_default'
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_sections_from_main_default():
    """
    Get sections from the main_default folder.
    
    Returns:
        list: List of sections with their titles and metadata
    """
    try:
        # Path to the main_default folder
        main_default_folder = os.path.join(settings.MEDIA_ROOT, 'main_default')
        
        if not os.path.exists(main_default_folder):
            print(f"Main default folder not found: {main_default_folder}")
            return []
        
        # Look for sections_index.json in the extracted_sections folder
        sections_index_path = os.path.join(main_default_folder, 'extracted_sections', 'sections_index.json')
        
        if not os.path.exists(sections_index_path):
            print(f"Sections index file not found: {sections_index_path}")
            return []
        
        # Read the sections index file
        with open(sections_index_path, 'r', encoding='utf-8') as f:
            sections_data = json.load(f)
        
        # Extract sections from the sections_written array
        sections = []
        for section_info in sections_data.get('sections_written', []):
            section = {
                'id': len(sections),
                'title': section_info.get('title', ''),
                'folder': section_info.get('folder', ''),
                'level': section_info.get('level', 1),
                'selected': False,
                'expanded': False,
                'subsections': []
            }
            
            # Check if there's a content.json file in the section folder
            section_folder = os.path.join(main_default_folder, 'extracted_sections', 'sections', section_info.get('folder', ''))
            content_file = os.path.join(section_folder, 'content.json')
            
            if os.path.exists(content_file):
                try:
                    with open(content_file, 'r', encoding='utf-8') as f:
                        content_data = json.load(f)
                        section['content'] = content_data.get('content', '')
                except Exception as e:
                    print(f"Error reading content file {content_file}: {e}")
                    section['content'] = ''
            else:
                section['content'] = ''
            
            # Check for extracted controls in the section folder
            extracted_controls_folder = os.path.join(section_folder, 'extracted_controls')
            if os.path.exists(extracted_controls_folder):
                try:
                    # Read control headings from control_headings.json
                    control_headings_file = os.path.join(extracted_controls_folder, 'control_headings.json')
                    if os.path.exists(control_headings_file):
                        with open(control_headings_file, 'r', encoding='utf-8') as f:
                            control_data = json.load(f)
                            
                        # Extract control names from the JSON structure
                        controls = control_data.get('controls', [])
                        for control in controls:
                            control_name = control.get('name', '')
                            if control_name:
                                subsection = {
                                    'id': len(section['subsections']),
                                    'title': control_name,
                                    'selected': False,
                                    'content': control.get('description', ''),
                                    'control_id': control.get('id', ''),
                                    'type': 'control'
                                }
                                section['subsections'].append(subsection)
                    
                    # Also check for subdirectories in extracted_controls
                    for item in os.listdir(extracted_controls_folder):
                        item_path = os.path.join(extracted_controls_folder, item)
                        if os.path.isdir(item_path):
                            # This is a control subfolder
                            subsection = {
                                'id': len(section['subsections']),
                                'title': item.replace('_', ' '),
                                'selected': False,
                                'content': f'Control folder: {item}',
                                'control_id': item,
                                'type': 'control_folder'
                            }
                            section['subsections'].append(subsection)
                            
                except Exception as e:
                    print(f"Error reading extracted controls from {extracted_controls_folder}: {e}")
            
            sections.append(section)
        
        print(f"Found {len(sections)} sections in main_default folder: {main_default_folder}")
        return sections
        
    except Exception as e:
        print(f"Error getting sections from main_default folder: {e}")
        return []
