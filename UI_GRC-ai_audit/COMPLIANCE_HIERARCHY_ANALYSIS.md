# COMPLETE COMPLIANCE HIERARCHY ANALYSIS

## Overview
This document provides a complete breakdown of the compliance hierarchy:
- Framework → Policy → SubPolicy → Compliance

Based on the analysis of your existing data structure, here's what we found:

## Data Structure Analysis

### 1. Framework Level
**Fields Available:**
- FrameworkId (Primary Key)
- FrameworkName
- FrameworkType
- Description
- Version
- Status

### 2. Policy Level
**Fields Available:**
- PolicyId (Primary Key)
- FrameworkId (Foreign Key to Framework)
- PolicyName
- PolicyDescription
- PolicyCategory
- PolicySubCategory
- PolicyType
- Department
- Status
- Scope
- Objective
- Applicability
- DocURL
- StartDate/EndDate
- CreatedByName/CreatedByDate
- Reviewer
- CoverageRate
- AcknowledgedUserIds (JSON)
- AcknowledgementCount
- PermanentTemporary
- ActiveInactive
- Entities (JSON)

### 3. SubPolicy Level
**Fields Available:**
- SubPolicyId (Primary Key)
- PolicyId (Foreign Key to Policy)
- SubPolicyName
- Description
- Control
- Status
- Identifier
- CreatedByName/CreatedByDate
- PermanentTemporary

### 4. Compliance Level
**Fields Available:**
- ComplianceId (Primary Key)
- SubPolicy (Foreign Key to SubPolicy)
- ComplianceTitle
- ComplianceItemDescription
- ComplianceType
- Scope
- Objective
- BusinessUnitsCovered
- IsRisk (Boolean)
- PossibleDamage
- mitigation (JSON)
- Criticality
- MandatoryOptional
- ManualAutomatic
- Impact
- Probability
- MaturityLevel (Initial/Developing/Defined/Managed/Optimizing)
- ActiveInactive
- PermanentTemporary
- CreatedByName/CreatedByDate
- ComplianceVersion
- Status

## Key Insights for AI Audit Document Processing

### What Data Should Be Captured During Document Upload:

1. **Document Mapping Context:**
   - Framework selection (determines overall compliance scope)
   - Policy selection (determines specific policy area)
   - SubPolicy selection (determines specific control area)
   - Compliance item selection (determines specific requirement)

2. **Document Classification:**
   - DocumentType (evidence, policy_doc, compliance_doc, audit_doc, other)
   - ExternalSource (manual, jira, log360, teams)
   - ExternalId (for external system integration)

3. **AI Processing Requirements:**
   - Extract text content for analysis
   - Map document sections to compliance requirements
   - Generate compliance status assessment
   - Identify risk levels and recommendations
   - Create confidence scores for AI analysis

4. **Compliance Assessment Data:**
   - ComplianceStatus (compliant, non_compliant, partially_compliant, not_applicable, requires_review)
   - ConfidenceScore (AI confidence in mapping)
   - RiskLevel (low, medium, high, critical)
   - AIRecommendations
   - ReviewComments (human reviewer input)

## Recommended AI Audit Document Processing Flow:

1. **Document Upload:**
   - User selects Framework → Policy → SubPolicy → Compliance
   - System captures document metadata
   - AI extracts text content

2. **AI Analysis:**
   - Map document content to compliance requirements
   - Assess compliance status based on content analysis
   - Generate risk assessment and recommendations
   - Create confidence scores

3. **Review Process:**
   - Human reviewer validates AI findings
   - Can override AI recommendations
   - Add review comments
   - Final compliance status determination

4. **Reporting:**
   - Generate compliance reports
   - Track audit progress
   - Identify gaps and recommendations

## Next Steps for Implementation:

1. **Enhance Document Upload Form:**
   - Add Framework selection dropdown
   - Add Policy selection (filtered by Framework)
   - Add SubPolicy selection (filtered by Policy)
   - Add Compliance selection (filtered by SubPolicy)

2. **Implement AI Processing Engine:**
   - Document content extraction
   - Compliance requirement mapping
   - AI-powered compliance assessment
   - Risk analysis and recommendations

3. **Create Review Interface:**
   - Display AI findings
   - Allow reviewer overrides
   - Track review progress
   - Generate final reports

This structure provides a comprehensive foundation for implementing AI-powered audit document processing with proper compliance mapping and assessment capabilities.
