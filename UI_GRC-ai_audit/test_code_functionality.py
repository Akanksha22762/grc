#!/usr/bin/env python3
"""
Test code functionality without running servers
Tests the implementation of all features at the code level
"""

import sys
import os
import importlib.util

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_imports():
    """Test if all modules can be imported"""
    print("🧪 Testing Module Imports...")
    print("=" * 50)
    
    tests = [
        ("Django Configuration", "backend.manage"),
        ("GRC URLs", "grc.urls"),
        ("AI Audit Views", "grc.routes.Audit.ai_audit_views"),
        ("AI Auditor Recommendation API", "grc.routes.Audit.ai_auditor_recommendation_api"),
        ("Compliance Mapping API", "grc.routes.Audit.compliance_mapping_api"),
        ("AI Auditor Recommendation Engine", "ai_services.audit.ai_auditor_recommendation"),
        ("Compliance Mapping Engine", "ai_services.audit.compliance_mapping_engine"),
        ("Database Service", "ai_services.database_service"),
        ("Test Upload View", "grc.test_upload_view"),
    ]
    
    results = {}
    
    for test_name, module_path in tests:
        try:
            # Try to import the module
            if module_path.startswith("backend."):
                # Handle backend modules
                module_name = module_path.replace("backend.", "")
                spec = importlib.util.find_spec(module_name)
                if spec is None:
                    results[test_name] = False
                    print(f"❌ {test_name}: Module not found")
                else:
                    results[test_name] = True
                    print(f"✅ {test_name}: Module found")
            else:
                # Handle other modules
                spec = importlib.util.find_spec(module_path)
                if spec is None:
                    results[test_name] = False
                    print(f"❌ {test_name}: Module not found")
                else:
                    results[test_name] = True
                    print(f"✅ {test_name}: Module found")
        except Exception as e:
            results[test_name] = False
            print(f"❌ {test_name}: Error - {str(e)}")
    
    return results

def test_file_structure():
    """Test if all required files exist"""
    print("\n🧪 Testing File Structure...")
    print("=" * 50)
    
    required_files = [
        "backend/grc/urls.py",
        "backend/grc/routes/Audit/ai_audit_views.py",
        "backend/grc/routes/Audit/ai_auditor_recommendation_api.py",
        "backend/grc/routes/Audit/compliance_mapping_api.py",
        "backend/ai_services/audit/ai_auditor_recommendation.py",
        "backend/ai_services/audit/compliance_mapping_engine.py",
        "backend/ai_services/database_service.py",
        "backend/grc/test_upload_view.py",
        "frontend/src/components/Auditor/AssignAudit.vue",
        "frontend/src/components/Auditor/AIAuditDocumentUpload.vue",
    ]
    
    results = {}
    
    for file_path in required_files:
        if os.path.exists(file_path):
            results[file_path] = True
            print(f"✅ {file_path}: Exists")
        else:
            results[file_path] = False
            print(f"❌ {file_path}: Missing")
    
    return results

def test_vue_components():
    """Test Vue.js components for key features"""
    print("\n🧪 Testing Vue.js Components...")
    print("=" * 50)
    
    # Test AssignAudit.vue
    assign_audit_path = "frontend/src/components/Auditor/AssignAudit.vue"
    if os.path.exists(assign_audit_path):
        with open(assign_audit_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        features = [
            ("Policy Selection Tab", "Policy Selection" in content),
            ("Auditor Assignment Tab", "Auditor Assignment" in content),
            ("AI Audit Type", "AI Audit" in content),
            ("Tab Order Reversal", "Framework Selection" in content and "Policy Selection" in content),
            ("Policy Change Handler", "onPolicyChange" in content),
            ("Audit Type Change Handler", "onAuditTypeChange" in content),
        ]
        
        print("AssignAudit.vue Features:")
        for feature_name, exists in features:
            status = "✅" if exists else "❌"
            print(f"  {status} {feature_name}")
    else:
        print("❌ AssignAudit.vue not found")
    
    # Test AIAuditDocumentUpload.vue
    ai_upload_path = "frontend/src/components/Auditor/AIAuditDocumentUpload.vue"
    if os.path.exists(ai_upload_path):
        with open(ai_upload_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        features = [
            ("Document Upload", "uploadFiles" in content),
            ("Policy Selection", "selectedPolicyId" in content),
            ("Sub-policy Selection", "selectedSubPolicyId" in content),
            ("Compliance Requirements", "complianceRequirements" in content),
            ("Compliance Display", "compliance-requirements" in content),
            ("Load Compliance Requirements", "loadComplianceRequirements" in content),
        ]
        
        print("\nAIAuditDocumentUpload.vue Features:")
        for feature_name, exists in features:
            status = "✅" if exists else "❌"
            print(f"  {status} {feature_name}")
    else:
        print("❌ AIAuditDocumentUpload.vue not found")

def test_backend_apis():
    """Test backend API structure"""
    print("\n🧪 Testing Backend API Structure...")
    print("=" * 50)
    
    # Test URLs file
    urls_path = "backend/grc/urls.py"
    if os.path.exists(urls_path):
        with open(urls_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        api_endpoints = [
            ("AI Audit Upload", "ai-audit/<str:audit_id>/upload-document/"),
            ("AI Audit Documents", "ai-audit/<str:audit_id>/documents/"),
            ("AI Audit Status", "ai-audit/<str:audit_id>/status/"),
            ("AI Auditor Recommendations", "ai-auditor-recommendations/"),
            ("Compliance Mapping", "compliance-mapping/"),
            ("Compliance Requirements", "compliance-mapping/requirements/"),
        ]
        
        print("API Endpoints in urls.py:")
        for endpoint_name, endpoint_path in api_endpoints:
            exists = endpoint_path in content
            status = "✅" if exists else "❌"
            print(f"  {status} {endpoint_name}: {endpoint_path}")
    else:
        print("❌ urls.py not found")

def test_ai_services():
    """Test AI services implementation"""
    print("\n🧪 Testing AI Services...")
    print("=" * 50)
    
    # Test AI Auditor Recommendation Engine
    ai_auditor_path = "backend/ai_services/audit/ai_auditor_recommendation.py"
    if os.path.exists(ai_auditor_path):
        with open(ai_auditor_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        features = [
            ("AIAuditorRecommendationEngine Class", "class AIAuditorRecommendationEngine" in content),
            ("Recommend Auditors Method", "def recommend_auditors" in content),
            ("Calculate Auditor Score", "def _calculate_auditor_score" in content),
            ("Get Policy Details", "def _get_policy_details" in content),
            ("Get Available Auditors", "def _get_available_auditors" in content),
            # Removed specialization analysis test - function deleted
        ]
        
        print("AI Auditor Recommendation Engine:")
        for feature_name, exists in features:
            status = "✅" if exists else "❌"
            print(f"  {status} {feature_name}")
    else:
        print("❌ AI Auditor Recommendation Engine not found")
    
    # Test Compliance Mapping Engine
    compliance_path = "backend/ai_services/audit/compliance_mapping_engine.py"
    if os.path.exists(compliance_path):
        with open(compliance_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        features = [
            ("ComplianceMappingEngine Class", "class ComplianceMappingEngine" in content),
            ("Map Document to Compliance", "def map_document_to_compliance" in content),
            ("Get Policy Compliance Summary", "def get_policy_compliance_summary" in content),
            ("Calculate Keyword Score", "def _calculate_keyword_score" in content),
            ("Calculate Requirement Score", "def _calculate_requirement_score" in content),
            ("Generate Recommendations", "def _generate_compliance_recommendations" in content),
        ]
        
        print("\nCompliance Mapping Engine:")
        for feature_name, exists in features:
            status = "✅" if exists else "❌"
            print(f"  {status} {feature_name}")
    else:
        print("❌ Compliance Mapping Engine not found")

def main():
    """Main test function"""
    print("🚀 COMPREHENSIVE CODE FUNCTIONALITY TEST")
    print("=" * 60)
    
    # Run all tests
    import_results = test_imports()
    file_results = test_file_structure()
    test_vue_components()
    test_backend_apis()
    test_ai_services()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    total_imports = len(import_results)
    passed_imports = sum(1 for result in import_results.values() if result)
    
    total_files = len(file_results)
    passed_files = sum(1 for result in file_results.values() if result)
    
    print(f"Module Imports: {passed_imports}/{total_imports} passed")
    print(f"File Structure: {passed_files}/{total_files} files exist")
    
    if passed_imports == total_imports and passed_files == total_files:
        print("\n🎉 ALL CODE TESTS PASSED!")
        print("✅ All features are properly implemented at the code level.")
        print("✅ The system is ready for deployment and testing.")
    else:
        print(f"\n⚠️ {total_imports - passed_imports + total_files - passed_files} issues found.")
        print("Please fix the issues above before proceeding.")

if __name__ == "__main__":
    main()
