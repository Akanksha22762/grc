# Structured Compliance Workflow

## Overview
Your system now works exactly like the example you described! It maps uploaded audit documents to specific policies and subpolicies, providing detailed compliance matrices.

## 🔄 **New Workflow (Like Your Example)**

### **1. Define Policies & Subpolicies**
Your system already has this structure:
- **Policy**: Data Protection Policy
  - **Subpolicy 1**: Data Encryption (AES-256 required)
  - **Subpolicy 2**: Access Controls (Role-based permissions)
  - **Subpolicy 3**: Audit Logging (Comprehensive logs)

### **2. Map Controls/Requirements**
Each subpolicy has specific compliance requirements:
- **Data Encryption**: Keywords like "AES-256", "encryption", "cipher"
- **Access Controls**: Keywords like "authentication", "authorization", "role"
- **Audit Logging**: Keywords like "audit", "log", "timestamp", "access"

### **3. Run Audit File Against Rules**
When you upload a document and click "START AI ANALYSIS":
1. **AI extracts text** from the document
2. **AI checks each requirement** against the document content
3. **AI finds evidence** for each compliance requirement
4. **AI determines status**: Compliant/Partially Compliant/Non-Compliant

### **4. Decision Matrix**
The system now returns a detailed compliance matrix:

| Policy | Subpolicy | Status | Evidence Found | Confidence |
|--------|-----------|--------|----------------|------------|
| Data Protection | Data Encryption (AES-256) | ✅ Compliant | "AES-256 enabled in database" | 95% |
| Data Protection | Access Controls (RBAC) | ✅ Compliant | "Role-based permissions implemented" | 90% |
| Data Protection | Audit Logging | ⚠️ Partially Compliant | "Basic logging found, missing timestamps" | 60% |

### **5. Output Report**
The system provides:
- **Compliance Matrix**: Detailed status for each requirement
- **Evidence Text**: Specific text from document showing compliance
- **Confidence Scores**: How confident the AI is in its assessment
- **Recommendations**: Specific actions to improve compliance
- **Risk Summary**: High/Medium/Low risk issues identified

## 🚀 **How to Use**

### **Step 1: Assign Policies to Audit**
1. Go to your audit management
2. Assign specific policies and subpolicies to the audit
3. Each subpolicy should have compliance requirements defined

### **Step 2: Upload Documents**
1. Upload your audit documents (policies, evidence, reports)
2. The system will automatically map them to assigned policies

### **Step 3: Start AI Analysis**
1. Click "START AI ANALYSIS"
2. The system will:
   - Extract text from documents
   - Check each compliance requirement
   - Generate detailed compliance matrix
   - Provide specific recommendations

### **Step 4: Review Results**
1. View the compliance matrix table
2. See evidence found for each requirement
3. Review recommendations for non-compliant items
4. Take action based on AI insights

## 📊 **Example Output**

```json
{
  "compliance_matrix": [
    {
      "policy_name": "Data Protection Policy",
      "subpolicy_name": "Data Encryption",
      "compliance_title": "AES-256 Encryption Required",
      "status": "Compliant",
      "evidence_found": true,
      "confidence_score": 0.95,
      "evidence_text": "Database encryption: AES-256 enabled",
      "recommendations": ["Maintain current AES-256 encryption standards"]
    },
    {
      "policy_name": "Data Protection Policy", 
      "subpolicy_name": "Audit Logging",
      "compliance_title": "Comprehensive Audit Logs",
      "status": "Partially Compliant",
      "evidence_found": true,
      "confidence_score": 0.60,
      "evidence_text": "Basic logging found, missing timestamps",
      "recommendations": ["Add detailed timestamps to audit logs"]
    }
  ],
  "compliance_summary": {
    "total_requirements": 10,
    "compliant_count": 7,
    "partially_compliant_count": 2,
    "non_compliant_count": 1,
    "compliance_percentage": 70.0,
    "overall_status": "Needs Attention"
  }
}
```

## 🔧 **Technical Details**

### **AI-Powered Evidence Finding**
- Uses Ollama (local AI) to analyze document content
- Searches for specific keywords and patterns
- Provides confidence scores for each finding
- Extracts relevant text as evidence

### **Structured Compliance Checking**
- Maps documents to specific policies/subpolicies
- Checks each compliance requirement individually
- Provides detailed status for each requirement
- Generates specific recommendations

### **Fallback Support**
- If AI is unavailable, uses keyword matching
- Still provides compliance matrix
- Maintains structured approach

## 🎯 **Benefits**

1. **Structured Approach**: Like your example - clear policy → subpolicy → evidence mapping
2. **Detailed Evidence**: Shows exactly what text proves compliance
3. **Confidence Scoring**: Know how reliable each assessment is
4. **Actionable Recommendations**: Specific steps to improve compliance
5. **Risk Assessment**: Identifies high-risk compliance gaps
6. **Audit Trail**: Complete record of compliance checking process

## 🧪 **Testing**

Test the structured compliance checking:
```bash
# Test with sample document
POST /api/ai-audit/{audit_id}/test-structured-compliance/
```

This will run a sample audit document through the structured compliance checker and show you the detailed compliance matrix.

---

**🎉 Your system now works exactly like the structured compliance example you described!**
