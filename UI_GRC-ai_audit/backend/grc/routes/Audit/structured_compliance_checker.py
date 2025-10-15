"""
Structured Compliance Checker
Maps uploaded documents to specific policies/subpolicies and provides detailed compliance matrix
"""

import logging
import json
from typing import Dict, List, Any
from django.db import connection
from .ai_audit_api import perform_ai_document_analysis, generate_ai_recommendations

logger = logging.getLogger(__name__)

class StructuredComplianceChecker:
    """Structured compliance checker that maps documents to specific policies/subpolicies"""
    
    def __init__(self, audit_id: str):
        self.audit_id = audit_id
        self.compliance_matrix = []
    
    def check_document_compliance(self, document_id: str, document_text: str, document_name: str) -> Dict[str, Any]:
        """
        Check document compliance against specific policies/subpolicies
        Returns detailed compliance matrix like your example
        """
        try:
            logger.info(f"🔍 Checking compliance for document: {document_name}")
            
            # Get assigned policies and subpolicies for this audit
            policies_subpolicies = self.get_audit_policies_subpolicies()
            
            if not policies_subpolicies:
                return {
                    'success': False,
                    'error': 'No policies/subpolicies assigned to this audit'
                }
            
            # Use AI to analyze the document
            ai_analysis = perform_ai_document_analysis(document_text, document_name, self.audit_id)
            
            # Check compliance against each policy/subpolicy
            compliance_results = []
            
            for policy_data in policies_subpolicies:
                policy_id = policy_data['policy_id']
                policy_name = policy_data['policy_name']
                subpolicies = policy_data['subpolicies']
                
                for subpolicy in subpolicies:
                    subpolicy_id = subpolicy['subpolicy_id']
                    subpolicy_name = subpolicy['subpolicy_name']
                    compliance_requirements = subpolicy['compliance_requirements']
                    
                    # Check each compliance requirement
                    for requirement in compliance_requirements:
                        compliance_result = self.check_single_requirement(
                            document_text, 
                            requirement, 
                            policy_name, 
                            subpolicy_name,
                            ai_analysis
                        )
                        
                        compliance_results.append({
                            'policy_id': policy_id,
                            'policy_name': policy_name,
                            'subpolicy_id': subpolicy_id,
                            'subpolicy_name': subpolicy_name,
                            'compliance_id': requirement['compliance_id'],
                            'compliance_title': requirement['compliance_title'],
                            'compliance_type': requirement['compliance_type'],
                            'risk_level': requirement['risk_level'],
                            'mandatory': requirement['mandatory'],
                            'status': compliance_result['status'],
                            'evidence_found': compliance_result['evidence_found'],
                            'confidence_score': compliance_result['confidence_score'],
                            'evidence_text': compliance_result['evidence_text'],
                            'recommendations': compliance_result['recommendations']
                        })
            
            # Generate overall compliance summary
            summary = self.generate_compliance_summary(compliance_results)
            
            return {
                'success': True,
                'document_id': document_id,
                'document_name': document_name,
                'compliance_matrix': compliance_results,
                'summary': summary,
                'ai_analysis': ai_analysis
            }
            
        except Exception as e:
            logger.error(f"❌ Error checking document compliance: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def check_single_requirement(self, document_text: str, requirement: Dict, 
                                policy_name: str, subpolicy_name: str, 
                                ai_analysis: Dict) -> Dict[str, Any]:
        """
        Check a single compliance requirement against the document
        """
        try:
            # Extract requirement details
            compliance_title = requirement['compliance_title']
            compliance_type = requirement['compliance_type']
            risk_level = requirement['risk_level']
            mandatory = requirement['mandatory']
            
            # Use AI to check specific compliance
            evidence_result = self.find_evidence_for_requirement(
                document_text, 
                compliance_title, 
                compliance_type,
                ai_analysis
            )
            
            # Determine compliance status
            if evidence_result['confidence_score'] >= 0.8:
                status = 'Compliant'
            elif evidence_result['confidence_score'] >= 0.5:
                status = 'Partially Compliant'
            else:
                status = 'Non-Compliant'
            
            # Generate specific recommendations
            recommendations = self.generate_requirement_recommendations(
                status, 
                evidence_result, 
                compliance_title,
                mandatory
            )
            
            return {
                'status': status,
                'evidence_found': evidence_result['evidence_found'],
                'confidence_score': evidence_result['confidence_score'],
                'evidence_text': evidence_result['evidence_text'],
                'recommendations': recommendations
            }
            
        except Exception as e:
            logger.error(f"❌ Error checking single requirement: {e}")
            return {
                'status': 'Error',
                'evidence_found': False,
                'confidence_score': 0.0,
                'evidence_text': '',
                'recommendations': [f'Error checking requirement: {str(e)}']
            }
    
    def find_evidence_for_requirement(self, document_text: str, compliance_title: str, 
                                    compliance_type: str, ai_analysis: Dict) -> Dict[str, Any]:
        """
        Use AI to find evidence for a specific compliance requirement
        """
        try:
            # Create specific prompt for this requirement
            prompt = f"""Analyze this document for evidence of compliance with: "{compliance_title}"

Document Text: {document_text[:2000]}

Compliance Type: {compliance_type}

Return JSON with:
{{
    "evidence_found": true/false,
    "confidence_score": 0.0-1.0,
    "evidence_text": "specific text from document that shows compliance",
    "keywords_found": ["list", "of", "relevant", "keywords"],
    "compliance_indicators": ["list", "of", "indicators", "found"]
}}

Focus on finding specific evidence that demonstrates compliance with this requirement."""
            
            # Send to Ollama for analysis
            import requests
            response = requests.post('http://localhost:11434/api/generate', 
                                   json={
                                       'model': 'llama3.2:3b',
                                       'prompt': prompt,
                                       'stream': False,
                                       'options': {
                                           'temperature': 0.2,
                                           'max_tokens': 300
                                       }
                                   }, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result.get('response', '')
                
                # Parse JSON response
                import re
                json_match = re.search(r'\{.*\}', ai_response, re.DOTALL)
                if json_match:
                    evidence_data = json.loads(json_match.group())
                    return evidence_data
                else:
                    # Fallback to basic keyword matching
                    return self.basic_evidence_search(document_text, compliance_title)
            else:
                return self.basic_evidence_search(document_text, compliance_title)
                
        except Exception as e:
            logger.error(f"❌ Error finding evidence: {e}")
            return self.basic_evidence_search(document_text, compliance_title)
    
    def basic_evidence_search(self, document_text: str, compliance_title: str) -> Dict[str, Any]:
        """
        Basic keyword-based evidence search as fallback
        """
        try:
            document_lower = document_text.lower()
            title_lower = compliance_title.lower()
            
            # Extract keywords from compliance title
            keywords = title_lower.split()
            relevant_keywords = [kw for kw in keywords if len(kw) > 3]
            
            # Check for keyword matches
            matches = [kw for kw in relevant_keywords if kw in document_lower]
            confidence = len(matches) / len(relevant_keywords) if relevant_keywords else 0
            
            # Find evidence text (first sentence containing a keyword)
            evidence_text = ""
            sentences = document_text.split('.')
            for sentence in sentences:
                if any(kw in sentence.lower() for kw in matches):
                    evidence_text = sentence.strip()
                    break
            
            return {
                'evidence_found': confidence > 0.3,
                'confidence_score': confidence,
                'evidence_text': evidence_text,
                'keywords_found': matches,
                'compliance_indicators': matches
            }
            
        except Exception as e:
            logger.error(f"❌ Error in basic evidence search: {e}")
            return {
                'evidence_found': False,
                'confidence_score': 0.0,
                'evidence_text': '',
                'keywords_found': [],
                'compliance_indicators': []
            }
    
    def generate_requirement_recommendations(self, status: str, evidence_result: Dict, 
                                           compliance_title: str, mandatory: bool) -> List[str]:
        """
        Generate specific recommendations for a compliance requirement
        """
        recommendations = []
        
        if status == 'Non-Compliant':
            if mandatory:
                recommendations.append(f"CRITICAL: {compliance_title} is mandatory but not found. Implement immediately.")
            else:
                recommendations.append(f"Consider implementing {compliance_title} to improve compliance posture.")
        
        elif status == 'Partially Compliant':
            recommendations.append(f"Enhance {compliance_title} implementation. Current evidence: {evidence_result.get('evidence_text', 'Limited')}")
        
        else:  # Compliant
            recommendations.append(f"Maintain current {compliance_title} standards. Evidence found: {evidence_result.get('evidence_text', 'Good')}")
        
        return recommendations
    
    def generate_compliance_summary(self, compliance_results: List[Dict]) -> Dict[str, Any]:
        """
        Generate overall compliance summary
        """
        try:
            total_requirements = len(compliance_results)
            compliant_count = len([r for r in compliance_results if r['status'] == 'Compliant'])
            partially_compliant_count = len([r for r in compliance_results if r['status'] == 'Partially Compliant'])
            non_compliant_count = len([r for r in compliance_results if r['status'] == 'Non-Compliant'])
            
            mandatory_requirements = [r for r in compliance_results if r['mandatory']]
            mandatory_compliant = len([r for r in mandatory_requirements if r['status'] == 'Compliant'])
            
            # Calculate risk levels
            high_risk_count = len([r for r in compliance_results if r['risk_level'] == 'High' and r['status'] != 'Compliant'])
            medium_risk_count = len([r for r in compliance_results if r['risk_level'] == 'Medium' and r['status'] != 'Compliant'])
            low_risk_count = len([r for r in compliance_results if r['risk_level'] == 'Low' and r['status'] != 'Compliant'])
            
            return {
                'total_requirements': total_requirements,
                'compliant_count': compliant_count,
                'partially_compliant_count': partially_compliant_count,
                'non_compliant_count': non_compliant_count,
                'compliance_percentage': (compliant_count / total_requirements * 100) if total_requirements > 0 else 0,
                'mandatory_compliance': {
                    'total_mandatory': len(mandatory_requirements),
                    'compliant_mandatory': mandatory_compliant,
                    'mandatory_percentage': (mandatory_compliant / len(mandatory_requirements) * 100) if mandatory_requirements else 0
                },
                'risk_summary': {
                    'high_risk_issues': high_risk_count,
                    'medium_risk_issues': medium_risk_count,
                    'low_risk_issues': low_risk_count
                },
                'overall_status': 'Compliant' if non_compliant_count == 0 and mandatory_compliant == len(mandatory_requirements) else 'Needs Attention'
            }
            
        except Exception as e:
            logger.error(f"❌ Error generating compliance summary: {e}")
            return {'error': str(e)}
    
    def get_audit_policies_subpolicies(self) -> List[Dict]:
        """
        Get policies and subpolicies assigned to this audit
        """
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT DISTINCT 
                        p.PolicyId, p.PolicyName,
                        sp.SubPolicyId, sp.SubPolicyName,
                        c.ComplianceId, c.ComplianceTitle, c.ComplianceItemDescription,
                        c.ComplianceType, c.Criticality, c.MandatoryOptional
                    FROM grc_audit a
                    JOIN grc_auditcompliance ac ON a.AuditId = ac.AuditId
                    JOIN grc_compliance c ON ac.ComplianceId = c.ComplianceId
                    JOIN grc_subpolicy sp ON c.SubPolicyId = sp.SubPolicyId
                    JOIN grc_policy p ON sp.PolicyId = p.PolicyId
                    WHERE a.AuditId = %s
                    ORDER BY p.PolicyId, sp.SubPolicyId, c.ComplianceId
                """, [self.audit_id])
                
                rows = cursor.fetchall()
                
                # Group by policy and subpolicy
                policies = {}
                for row in rows:
                    policy_id, policy_name, subpolicy_id, subpolicy_name, compliance_id, compliance_title, compliance_description, compliance_type, criticality, mandatory = row
                    
                    if policy_id not in policies:
                        policies[policy_id] = {
                            'policy_id': policy_id,
                            'policy_name': policy_name,
                            'subpolicies': {}
                        }
                    
                    if subpolicy_id not in policies[policy_id]['subpolicies']:
                        policies[policy_id]['subpolicies'][subpolicy_id] = {
                            'subpolicy_id': subpolicy_id,
                            'subpolicy_name': subpolicy_name,
                            'compliance_requirements': []
                        }
                    
                    policies[policy_id]['subpolicies'][subpolicy_id]['compliance_requirements'].append({
                        'compliance_id': compliance_id,
                        'compliance_title': compliance_title,
                        'compliance_description': compliance_description,
                        'compliance_type': compliance_type,
                        'risk_level': criticality or 'Medium',
                        'mandatory': mandatory == 'Mandatory'
                    })
                
                # Convert to list format
                result = []
                for policy_data in policies.values():
                    policy_data['subpolicies'] = list(policy_data['subpolicies'].values())
                    result.append(policy_data)
                
                return result
                
        except Exception as e:
            logger.error(f"❌ Error getting audit policies/subpolicies: {e}")
            return []

def check_document_structured_compliance(audit_id: str, document_id: str, document_text: str, document_name: str) -> Dict[str, Any]:
    """
    Main function to check document compliance using structured approach
    """
    checker = StructuredComplianceChecker(audit_id)
    return checker.check_document_compliance(document_id, document_text, document_name)
