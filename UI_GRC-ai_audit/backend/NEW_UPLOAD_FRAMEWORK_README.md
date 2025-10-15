# New Upload Framework Backend

This document describes the new upload framework backend that has been rewritten from scratch based on the step-by-step process requirements.

## Overview

The new upload framework backend provides a clean, modular approach to handling document uploads and processing. It follows a 4-step process as defined in the `all_integrated_upload.py` file.

## Architecture

### Core Components

1. **new_upload_framework.py** - Main backend file containing all the upload and processing logic
2. **all_integrated_upload.py** - Contains the 4-step document processing workflow
3. **index_extractor_claude.py** - Handles index extraction from PDFs
4. **index_txt_extrcator_claude.py** - Handles text section extraction
5. **json_Policy_extractor.py** - Handles policy extraction from documents
6. **sub_policy_extraction.py** - Handles sub-policy extraction

### File Structure

```
backend/
├── grc/
│   └── routes/
│       └── UploadFramework/
│           ├── new_upload_framework.py      # New main backend file
│           ├── all_integrated_upload.py     # 4-step processing workflow
│           ├── index_extractor_claude.py    # Index extraction
│           ├── index_txt_extrcator_claude.py # Text section extraction
│           ├── json_Policy_extractor.py     # Policy extraction
│           └── sub_policy_extraction.py     # Sub-policy extraction
└── test_new_upload_framework.py            # Test script
```

## Step 1: File Upload and Folder Creation

### Function: `create_user_folder(userid)`

- **Purpose**: Creates a folder with the name `upload_userid` where userid is the provided user ID
- **Behavior**: If folder exists, deletes it and creates a new one
- **Location**: `new_upload_framework.py`
- **Returns**: Path to the created folder

### Function: `save_uploaded_file(uploaded_file, user_folder)`

- **Purpose**: Saves the uploaded file to the user's folder
- **Location**: `new_upload_framework.py`
- **Returns**: Path to the saved file

### Endpoint: `upload_framework_file`

- **URL**: `/api/upload-framework/`
- **Method**: POST
- **Parameters**:
  - `file`: The uploaded file (required)
  - `userid`: The user ID (optional, defaults to 'default')
- **Response**: JSON with task_id, file information, and processing status

## Step 2: Document Processing

### Function: `process_document_background(userid, file_path, task_id)`

- **Purpose**: Background processing function that calls the document processing steps
- **Location**: `new_upload_framework.py`
- **Calls**: `upload_pdf_and_extract_complete()` from `all_integrated_upload.py`

### The 4-Step Process (from all_integrated_upload.py)

1. **Upload PDF and Extract Index** - Uses `index_extractor_claude.py`
2. **Check for Appendix and Extract Policies** - Uses `json_Policy_extractor.py`
3. **Extract Text Sections** - Uses `index_txt_extrcator_claude.py`
4. **Extract Sub-Policies** - Uses `sub_policy_extraction.py`

## API Endpoints

### 1. Upload Framework File
```
POST /api/upload-framework/
Content-Type: multipart/form-data

Parameters:
- file: The uploaded file
- userid: User ID (optional)

Response:
{
  "message": "File uploaded successfully. Processing started.",
  "filename": "document.pdf",
  "file_path": "/path/to/file",
  "file_size": 12345,
  "task_id": "upload_1234567890_document.pdf",
  "processing": true,
  "file_type": ".pdf",
  "user_folder": "/path/to/user/folder"
}
```

### 2. Get Processing Status
```
GET /api/processing-status/{task_id}/

Response:
{
  "task_id": "upload_1234567890_document.pdf",
  "progress": 75,
  "message": "Processing document sections...",
  "timestamp": 1234567890.123,
  "result": {
    "status": "success",
    "user_folder": "/path/to/user/folder",
    "extracted_sections_dir": "/path/to/sections",
    "message": "Processing completed successfully"
  }
}
```

### 3. Get Sections
```
GET /api/get-sections/{task_id}/

Response:
{
  "task_id": "upload_1234567890_document.pdf",
  "sections": [
    {
      "id": 0,
      "title": "Section Title",
      "selected": false,
      "expanded": false,
      "subsections": [],
      "content": "Section content..."
    }
  ]
}
```

### 4. Load Default Data
```
POST /api/load-default-data/

Response:
{
  "message": "Default framework data loaded successfully",
  "task_id": "default_1234567890",
  "processing": false,
  "result": {
    "status": "success",
    "user_folder": "/path/to/user/folder",
    "uploaded_pdf_path": "NIST.SP.800-53r5.pdf",
    "extracted_index_path": "default_index.json",
    "message": "Default framework data loaded successfully"
  }
}
```

## Frontend Integration

The frontend has been updated to use the new backend endpoints:

### API Configuration (frontend/src/config/api.js)
```javascript
// Framework Upload and Processing (New Backend)
FRAMEWORK_UPLOAD: `${API_BASE_URL}/api/upload-framework/`,
FRAMEWORK_LOAD_DEFAULT_DATA: `${API_BASE_URL}/api/load-default-data/`,
FRAMEWORK_PROCESSING_STATUS: (taskId) => `${API_BASE_URL}/api/processing-status/${taskId}/`,
FRAMEWORK_GET_SECTIONS: (taskId) => `${API_BASE_URL}/api/get-sections/${taskId}/`,
```

### Component Updates (UploadFramework.vue)
- Updated to use new API endpoints
- Temporarily disabled advanced features (to be implemented in next steps)
- Maintains backward compatibility with existing UI

## Testing

### Test Script
Run the test script to verify the new backend is working:

```bash
cd backend
python test_new_upload_framework.py
```

The test script will:
1. Test folder creation and cleanup
2. Test file upload and saving
3. Test the upload framework endpoint
4. Test processing status endpoint
5. Test load default data endpoint

## Next Steps

The following features are planned for implementation in subsequent steps:

1. **Section Selection and Processing** - Implement the section selection workflow
2. **Policy Extraction and Management** - Implement policy extraction and editing
3. **Database Integration** - Save processed data to the database
4. **Advanced Features** - Implement additional processing features

## Migration from Old Backend

The old upload framework backend (`upload_framework.py`) has been replaced with the new implementation. The URLs have been updated to use the new endpoints while maintaining the same API structure for frontend compatibility.

## Error Handling

The new backend includes comprehensive error handling:

- File validation (type, size)
- Folder creation/deletion errors
- Processing errors with detailed messages
- Network and system errors

## Security Considerations

- File type validation
- User ID validation
- Secure file storage in user-specific folders
- Background processing to prevent timeout issues
- Proper cleanup of temporary files and folders

## Performance

- Background processing to prevent UI blocking
- Efficient file handling with chunked uploads
- Progress tracking for long-running operations
- Memory-efficient processing of large documents
