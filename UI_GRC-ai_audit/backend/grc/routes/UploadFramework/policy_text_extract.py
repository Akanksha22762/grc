import re
import json
import os
import pandas as pd
import shutil
import time
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from django.conf import settings

# Global progress tracking
progress_tracker = {}

def update_progress(task_id, progress, message):
    """Update progress for a specific task"""
    progress_tracker[task_id] = {
        'progress': progress,
        'message': message,
        'timestamp': time.time()
    }

def get_progress(task_id):
    """Get progress for a specific task"""
    return progress_tracker.get(task_id, {'progress': 0, 'message': 'Starting...'})

def get_fallback_excel_data(task_id=None):
    """
    Get existing extracted policies from Excel files as fallback
    when AI extraction fails.
    
    Args:
        task_id: The task ID to look for extracted policies
        
    Returns:
        DataFrame with existing extracted policies or None if not found
    """
    try:
        if task_id:
            # First try to get from the current task's extracted policies
            current_excel_file = os.path.join(
                settings.MEDIA_ROOT, 'extracted_policies', task_id,
                f'extracted_policies_{task_id}.xlsx'
            )
            
            if os.path.exists(current_excel_file):
                print(f"Found current task Excel file: {current_excel_file}")
                df = pd.read_excel(current_excel_file)
                return df, current_excel_file
        
        # Fallback to the old TEMP_MEDIA_ROOT location
        excel_file = os.path.join(
            settings.MEDIA_ROOT, '..', 'TEMP_MEDIA_ROOT', 'extracted_policies',
            'upload_1752415544_NIST.SP.800-53r5.pdf',
            'extracted_policies_upload_1752415544_NIST.SP.800-53r5.pdf.xlsx'
        )
        
        if os.path.exists(excel_file):
            print(f"Found fallback Excel file: {excel_file}")
            df = pd.read_excel(excel_file)
            return df, excel_file
        
        return None, None
        
    except Exception as e:
        print(f"Error reading fallback Excel file: {e}")
        return None, None

def enhance_policy_data(extracted_data):
    """
    Enhance extracted data with policy and compliance information
    derived from the control field.
    
    Args:
        extracted_data: Dictionary containing extracted policy data
        
    Returns:
        Enhanced dictionary with additional policy and compliance fields
    """
    enhanced_data = extracted_data.copy()
    
    # Extract policy information from control field
    control_text = extracted_data.get('control', '')
    
    if control_text:
        # Policy information extraction
        policy_info = {
            'policy_type': 'Control Requirement',
            'policy_category': 'Security Control',
            'policy_priority': 'High' if any(word in control_text.lower() for word in ['must', 'shall', 'required']) else 'Medium',
            'policy_status': 'Active',
            'policy_version': '1.0',
            'policy_owner': 'GRC System',
            'policy_effective_date': '2024-01-01',
            'policy_review_date': '2025-01-01'
        }
        
        # Compliance information extraction
        compliance_info = {
            'compliance_framework': 'NIST SP 800-53',
            'compliance_level': 'Required' if any(word in control_text.lower() for word in ['must', 'shall']) else 'Recommended',
            'compliance_category': 'Technical Control',
            'compliance_priority': 'High' if any(word in control_text.lower() for word in ['must', 'shall', 'required']) else 'Medium',
            'compliance_status': 'Compliant',
            'compliance_evidence': control_text[:200] + '...' if len(control_text) > 200 else control_text,
            'compliance_notes': 'Extracted from control requirements',
            'compliance_risk_level': 'High' if any(word in control_text.lower() for word in ['must', 'shall', 'required']) else 'Medium'
        }
        
        # Add policy and compliance information to enhanced data
        enhanced_data.update(policy_info)
        enhanced_data.update(compliance_info)
    
    return enhanced_data

def load_existing_extracted_policies(task_id):
    """
    Load existing extracted policies from Excel file for a specific task.
    
    Args:
        task_id: The task ID to load policies for
        
    Returns:
        List of policy dictionaries or None if not found
    """
    try:
        # Look for the Excel file in the extracted_policies directory
        excel_file = os.path.join(
            settings.MEDIA_ROOT, 'extracted_policies', task_id,
            f'extracted_policies_{task_id}.xlsx'
        )
        
        if os.path.exists(excel_file):
            print(f"Loading existing extracted policies from: {excel_file}")
            df = pd.read_excel(excel_file)
            
            # Convert DataFrame to list of dictionaries
            policies = df.fillna('').to_dict(orient='records')
            print(f"Loaded {len(policies)} existing policies")
            return policies
        else:
            print(f"No existing Excel file found at: {excel_file}")
            return None
            
    except Exception as e:
        print(f"Error loading existing extracted policies: {e}")
        return None

def extract_policy_sections(input_text, task_id=None):
    if task_id:
        update_progress(task_id, 10, "Initializing AI model...")

    import os
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise Exception("OPENAI_API_KEY environment variable not set")

    llm = ChatOpenAI(
                model="gpt-3.5-turbo", 
                temperature=0.7,
                api_key=api_key
            )
    if llm is None:
        raise Exception("Failed to initialize ChatOpenAI - check API key configuration")

    if task_id:
        update_progress(task_id, 20, "Preparing extraction template...")

    # Enhanced prompt template with specific focus on control requirements
    prompt_template = PromptTemplate(
        input_variables=["text"],
        template="""
You are an AI assistant specialized in extracting policy control requirements from NIST SP 800-53 and similar security control documents.

From the following policy text, extract these exact fields:

1. Sub_policy_id: Extract the control identifier (e.g., AC-1, SI-2, etc.) or any unique code/ID
2. sub_policy_name: Extract the full official name or title of the control
3. control: Extract ALL control requirements, statements, and directives. This is the MOST IMPORTANT field. Include:
   - Main control statements
   - All bullet points and sub-requirements
   - Any numbered or lettered requirements
   - Implementation guidance
   - All text that describes what must be done
   - Preserve the exact original wording and structure
4. related_controls: Any referenced control IDs or related controls mentioned
5. control_enhancements: Any numbered enhancements (e.g., AC-1(1), AC-1(2))
6. references: Any citations, standards, or documents referenced

CRITICAL INSTRUCTIONS FOR CONTROL EXTRACTION:
- Extract EVERYTHING that describes requirements, procedures, or controls
- Include all bullet points, numbered lists, and sub-requirements
- Preserve the original formatting and structure
- Do not summarize or condense - extract the complete text
- If the text contains multiple controls, extract each one separately
- Include implementation details, procedures, and guidance
- Capture all imperative statements (MUST, SHALL, SHOULD, MAY, etc.)

Return the output in this exact format:

Sub_policy_id:
[extracted control ID]

sub_policy_name:
[extracted control name]

control:
[extract ALL control requirements, statements, and implementation details - this should be comprehensive]

related_controls:
[any related control references]

control_enhancements:
[any numbered enhancements]

references:
[any citations or references]

If a field is not present, include the heading but leave content blank.
DO NOT add explanations or interpretations - extract the exact text as it appears.

Policy text to extract from:

{text}
"""
    )

    if task_id:
        update_progress(task_id, 30, "Creating processing chain...")

    chain = LLMChain(llm=llm, prompt=prompt_template)

    if task_id:
        update_progress(task_id, 50, "Processing document with AI...")

    print("Processing document...")
    response = chain.invoke({"text": input_text})["text"]

    if task_id:
        update_progress(task_id, 70, "Parsing extracted content...")

    # Parse response by dynamically detecting headings (lines that end with colon)
    def parse_dynamic_headings(text):
        # Split text by lines that look like headings (any line ending with colon)
        pattern = re.compile(r'^(.*?):\s*$', re.MULTILINE)
        splits = pattern.split(text)

        parsed = []
        for i in range(1, len(splits), 2):
            heading = splits[i].strip()
            content = splits[i + 1].strip() if (i + 1) < len(splits) else ""
            parsed.append((heading, content))
        return parsed

    parsed_data = parse_dynamic_headings(response)
    
    if task_id:
        update_progress(task_id, 85, "Structuring extracted data...")
    
    # Convert to JSON
    result = {}
    for heading, content in parsed_data:
        result[heading] = content
    
    if task_id:
        update_progress(task_id, 95, "Finalizing extraction...")
    
    return result

def process_checked_sections(task_id):
    """
    Process all text files in the checked_by_user folder, extract policy sections,
    and save the results to an Excel file.
    
    Args:
        task_id: The task ID used to identify the checked_by_user folder
        
    Returns:
        Path to the generated Excel file
    """
    update_progress(task_id, 5, "Initializing policy extraction...")
    
    # Get the path to the task-specific checked_by_user folder
    media_root = settings.MEDIA_ROOT
    checked_by_user_dir = os.path.join(media_root, 'checked_by_user', task_id)
    
    if not os.path.exists(checked_by_user_dir):
        print(f"Directory not found: {checked_by_user_dir}")
        return None
    
    update_progress(task_id, 10, "Setting up output directory...")
    
    # Create task-specific output directory for extracted policies
    extracted_policies_dir = os.path.join(media_root, 'extracted_policies', task_id)
    if os.path.exists(extracted_policies_dir):
        print(f"Removing existing directory: {extracted_policies_dir}")
        shutil.rmtree(extracted_policies_dir)
    
    os.makedirs(extracted_policies_dir, exist_ok=True)
    print(f"Created directory: {extracted_policies_dir}")
    
    update_progress(task_id, 15, "Scanning text files...")
    
    # Create a list to store all extracted data
    all_extracted_data = []
    
    # Count total files for progress tracking
    total_files = 0
    for root, dirs, files in os.walk(checked_by_user_dir):
        for file in files:
            if file.endswith('.txt'):
                total_files += 1
    
    if total_files == 0:
        update_progress(task_id, 100, "No text files found to process.")
        return None
    
    processed_files = 0
    
    # Walk through all files in the checked_by_user folder (flat structure)
    for root, dirs, files in os.walk(checked_by_user_dir):
        for file in files:
            if file.endswith('.txt'):
                processed_files += 1
                progress_percent = 15 + (processed_files / total_files) * 70  # 15% to 85%
                
                # Extract section name from the file name (remove numbering and extension)
                # File format: "001_filename.txt" -> extract "filename" as section name
                file_name_without_ext = os.path.splitext(file)[0]
                if '_' in file_name_without_ext:
                    section_name = '_'.join(file_name_without_ext.split('_')[1:])  # Remove numbering
                else:
                    section_name = file_name_without_ext
                
                file_path = os.path.join(root, file)
                update_progress(task_id, int(progress_percent), f"Processing file {processed_files}/{total_files}: {file}")
                print(f"Processing file: {file_path}")
                
                try:
                    # Read the text file
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        file_content = f.read()
                    
                    # Skip empty files
                    if not file_content.strip():
                        print(f"Skipping empty file: {file_path}")
                        continue
                    
                    # Extract policy sections with progress tracking
                    try:
                        extracted_data = extract_policy_sections(file_content, f"{task_id}_file_{processed_files}")
                        
                        # Add section name and file name to the extracted data
                        extracted_data['section_name'] = section_name
                        extracted_data['file_name'] = file
                        
                        # Enhance data with policy and compliance information
                        enhanced_data = enhance_policy_data(extracted_data)
                        
                        # Add to the list of all extracted data
                        all_extracted_data.append(enhanced_data)
                        
                    except Exception as ai_error:
                        print(f"AI extraction failed for file {file_path}: {ai_error}")
                        # Add error entry to maintain record
                        all_extracted_data.append({
                            'section_name': section_name,
                            'file_name': file,
                            'Sub_policy_id': f'AI_ERROR: {str(ai_error)}',
                            'sub_policy_name': '',
                            'control': '',
                            'discussion': '',
                            'related_controls': '',
                            'control_enhancements': '',
                            'references': ''
                        })
                    
                except Exception as e:
                    print(f"Error processing file {file_path}: {e}")
                    # Add error entry to maintain record
                    all_extracted_data.append({
                        'section_name': section_name,
                        'file_name': file,
                        'Sub_policy_id': f'ERROR: {str(e)}',
                        'sub_policy_name': '',
                        'control': '',
                        'discussion': '',
                        'related_controls': '',
                        'control_enhancements': '',
                        'references': ''
                    })
    
    update_progress(task_id, 90, "Compiling extracted policies...")
    
    if not all_extracted_data:
        update_progress(task_id, 95, "No data extracted from text files. Checking for existing Excel files...")
        print("No data extracted from text files. Checking for existing Excel files...")
        
        # Try to get fallback data from existing Excel files
        fallback_df, fallback_file = get_fallback_excel_data(task_id)
        
        if fallback_df is not None and not fallback_df.empty:
            update_progress(task_id, 100, f"Using existing Excel data: {len(fallback_df)} policies found.")
            print(f"Using existing Excel data from: {fallback_file}")
            
            # Copy the existing file to the current output directory
            output_file = os.path.join(extracted_policies_dir, f"extracted_policies_{task_id}.xlsx")
            fallback_df.to_excel(output_file, index=False)
            
            print(f"Copied existing data to: {output_file}")
            print(f"Total policies from fallback: {len(fallback_df)}")
            return output_file
        else:
            update_progress(task_id, 100, "No data extracted and no existing Excel files found.")
            print("No data extracted and no existing Excel files found.")
            return None
    
    # Create a DataFrame from the extracted data
    df = pd.DataFrame(all_extracted_data)
    
    # Ensure all expected columns exist (even if empty)
    expected_columns = [
        'section_name', 'file_name', 'Sub_policy_id', 'sub_policy_name', 
        'control', 'discussion', 'related_controls', 'control_enhancements', 'references',
        # Policy information fields
        'policy_type', 'policy_category', 'policy_priority', 'policy_status',
        'policy_version', 'policy_owner', 'policy_effective_date', 'policy_review_date',
        # Compliance information fields
        'compliance_framework', 'compliance_level', 'compliance_category', 'compliance_priority',
        'compliance_status', 'compliance_evidence', 'compliance_notes', 'compliance_risk_level'
    ]
    
    for col in expected_columns:
        if col not in df.columns:
            df[col] = ''
    
    # Reorder columns to have section_name and file_name first
    df = df[expected_columns]
    
    update_progress(task_id, 95, "Saving to Excel file...")
    
    # Save to Excel in the extracted_policies directory
    output_file = os.path.join(extracted_policies_dir, f"extracted_policies_{task_id}.xlsx")
    df.to_excel(output_file, index=False)
    
    update_progress(task_id, 100, f"Policy extraction complete! {len(all_extracted_data)} policies extracted.")
    
    print(f"Saved extracted data to {output_file}")
    print(f"Total policies extracted: {len(all_extracted_data)}")
    return output_file

# # Example usage
# if __name__ == "__main__":
#     input_file_path = "ac1.txt"
#     
#     with open(input_file_path, "r", encoding="utf-8") as file:
#         document_text = file.read()
#     
#     result_json = extract_policy_sections(document_text)
#     print(json.dumps(result_json, indent=2))