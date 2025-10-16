#!/usr/bin/env python3
"""
Dependency Track Helper Functions
Utility functions for interacting with Dependency Track API
"""

import requests
import json
import base64
import time
from datetime import datetime
from typing import Dict, List, Optional, Any


class DependencyTrackClient:
    """Client for interacting with Dependency Track API"""
    
    def __init__(self, base_url: str, api_key: str):
        """
        Initialize DT client
        
        Args:
            base_url: Dependency Track server URL (e.g., http://localhost:8081)
            api_key: API key for authentication
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.headers = {
            "X-API-Key": api_key,
            "Content-Type": "application/json"
        }
        self.session = requests.Session()
        self.session.headers.update({"X-API-Key": api_key})
    
    def test_connection(self) -> bool:
        """Test connection to Dependency Track"""
        try:
            response = self.session.get(f"{self.base_url}/api/version")
            if response.status_code == 200:
                version = response.json().get('version', 'Unknown')
                print(f"✓ Connected to Dependency Track v{version}")
                return True
            else:
                print(f"✗ Connection failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ Connection error: {e}")
            return False
    
    def upload_sbom(self, sbom_file: str, project_name: str, project_version: str, auto_create: bool = True) -> Optional[str]:
        """
        Upload SBOM to Dependency Track
        
        Args:
            sbom_file: Path to SBOM file
            project_name: Project name
            project_version: Project version
            auto_create: Auto-create project if it doesn't exist
            
        Returns:
            Upload token if successful, None otherwise
        """
        try:
            with open(sbom_file, 'rb') as f:
                sbom_content = f.read()
                sbom_base64 = base64.b64encode(sbom_content).decode('utf-8')
            
            payload = {
                "projectName": project_name,
                "projectVersion": project_version,
                "autoCreate": auto_create,
                "bom": sbom_base64
            }
            
            response = self.session.put(
                f"{self.base_url}/api/v1/bom",
                json=payload,
                headers=self.headers
            )
            
            if response.status_code == 200:
                result = response.json()
                token = result.get('token', 'N/A')
                print(f"✓ SBOM uploaded successfully (token: {token})")
                return token
            else:
                print(f"✗ Upload failed: {response.status_code}")
                print(f"  Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"✗ Upload error: {e}")
            return None
    
    def get_project(self, project_name: str, project_version: str) -> Optional[Dict]:
        """Get project details"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/project/lookup",
                params={"name": project_name, "version": project_version}
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except Exception as e:
            print(f"✗ Error fetching project: {e}")
            return None
    
    def get_project_metrics(self, project_uuid: str) -> Optional[Dict]:
        """Get project metrics"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/metrics/project/{project_uuid}/current"
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except Exception as e:
            print(f"✗ Error fetching metrics: {e}")
            return None
    
    def get_vulnerabilities(self, project_uuid: str) -> List[Dict]:
        """Get project vulnerabilities"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/vulnerability/project/{project_uuid}"
            )
            
            if response.status_code == 200:
                return response.json()
            return []
            
        except Exception as e:
            print(f"✗ Error fetching vulnerabilities: {e}")
            return []
    
    def get_policy_violations(self, project_uuid: str) -> List[Dict]:
        """Get policy violations for a project"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/violation/project/{project_uuid}"
            )
            
            if response.status_code == 200:
                return response.json()
            return []
            
        except Exception as e:
            print(f"✗ Error fetching violations: {e}")
            return []
    
    def create_policy(self, policy: Dict) -> bool:
        """Create a security policy"""
        try:
            # Check if policy already exists
            existing_policies = self.get_policies()
            if any(p['name'] == policy['name'] for p in existing_policies):
                print(f"⚠️ Policy '{policy['name']}' already exists")
                return False
            
            response = self.session.put(
                f"{self.base_url}/api/v1/policy",
                json=policy,
                headers=self.headers
            )
            
            if response.status_code in [200, 201]:
                print(f"✓ Policy '{policy['name']}' created")
                return True
            else:
                print(f"✗ Failed to create policy: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"✗ Error creating policy: {e}")
            return False
    
    def get_policies(self) -> List[Dict]:
        """Get all policies"""
        try:
            response = self.session.get(f"{self.base_url}/api/v1/policy")
            
            if response.status_code == 200:
                return response.json()
            return []
            
        except Exception as e:
            print(f"✗ Error fetching policies: {e}")
            return []
    
    def wait_for_analysis(self, project_uuid: str, timeout: int = 120) -> bool:
        """
        Wait for project analysis to complete
        
        Args:
            project_uuid: Project UUID
            timeout: Maximum wait time in seconds
            
        Returns:
            True if analysis completed, False otherwise
        """
        print(f"⏳ Waiting for analysis to complete (max {timeout}s)...")
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                response = self.session.get(
                    f"{self.base_url}/api/v1/project/{project_uuid}"
                )
                
                if response.status_code == 200:
                    project = response.json()
                    if project.get('lastBomImportProcessingFinished'):
                        print("✓ Analysis complete")
                        return True
                
                time.sleep(5)
                print(".", end="", flush=True)
                
            except Exception:
                pass
        
        print("\n⚠️ Analysis timeout - results may be incomplete")
        return False
    
    def generate_vulnerability_report(self, project_uuid: str) -> Dict:
        """Generate comprehensive vulnerability report"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "project_uuid": project_uuid,
            "metrics": {},
            "vulnerabilities": [],
            "violations": [],
            "summary": {}
        }
        
        # Get metrics
        metrics = self.get_project_metrics(project_uuid)
        if metrics:
            report["metrics"] = metrics
        
        # Get vulnerabilities
        vulnerabilities = self.get_vulnerabilities(project_uuid)
        report["vulnerabilities"] = vulnerabilities
        
        # Create summary
        severity_count = {}
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'UNKNOWN')
            severity_count[severity] = severity_count.get(severity, 0) + 1
        report["summary"]["vulnerabilities"] = severity_count
        
        # Get policy violations
        violations = self.get_policy_violations(project_uuid)
        report["violations"] = violations
        
        return report
    
    def print_analysis_summary(self, project_name: str, project_version: str):
        """Print a comprehensive analysis summary"""
        project = self.get_project(project_name, project_version)
        
        if not project:
            print(f"✗ Project '{project_name} v{project_version}' not found")
            return
        
        project_uuid = project['uuid']
        
        print(f"\n📊 ANALYSIS SUMMARY: {project_name} v{project_version}")
        print("="*60)
        
        # Get and display metrics
        metrics = self.get_project_metrics(project_uuid)
        if metrics:
            print("\n📈 Risk Metrics:")
            print(f"  Inherited Risk Score: {metrics.get('inheritedRiskScore', 0)}")
            print(f"  Total Components: {metrics.get('components', 0)}")
            print(f"  Vulnerable Components: {metrics.get('vulnerableComponents', 0)}")
            print(f"  Total Vulnerabilities: {metrics.get('vulnerabilities', 0)}")
            print(f"  Policy Violations: {metrics.get('policyViolations', 0)}")
        
        # Get and display vulnerabilities
        vulnerabilities = self.get_vulnerabilities(project_uuid)
        if vulnerabilities:
            severity_count = {}
            for vuln in vulnerabilities:
                severity = vuln.get('severity', 'UNKNOWN')
                severity_count[severity] = severity_count.get(severity, 0) + 1
            
            print("\n🚨 Vulnerabilities by Severity:")
            for sev in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'UNASSIGNED']:
                if sev in severity_count:
                    print(f"  {sev}: {severity_count[sev]}")
            
            # Show top vulnerabilities
            print("\n📝 Top Vulnerabilities:")
            for vuln in vulnerabilities[:5]:
                component = vuln.get('component', {})
                print(f"  • {vuln.get('vulnId')} ({vuln.get('severity')})")
                print(f"    Component: {component.get('name')} v{component.get('version')}")
        
        # Get and display policy violations
        violations = self.get_policy_violations(project_uuid)
        if violations:
            print(f"\n📋 Policy Violations: {len(violations)} found")
            
            # Group by policy
            by_policy = {}
            for violation in violations:
                if 'policyViolation' in violation:
                    policy_name = violation['policyViolation'].get('policy', {}).get('name', 'Unknown')
                else:
                    policy_name = 'Unknown'
                
                if policy_name not in by_policy:
                    by_policy[policy_name] = 0
                by_policy[policy_name] += 1
            
            for policy_name, count in by_policy.items():
                print(f"  • {policy_name}: {count} violation(s)")
        
        print(f"\n🌐 View in Dependency Track:")
        print(f"  {self.base_url}/projects/{project_uuid}")


def create_default_policies(dt_client: DependencyTrackClient) -> int:
    """Create a set of default security policies"""
    policies = [
        {
            "name": "No Critical Vulnerabilities",
            "operator": "ALL",
            "violationState": "FAIL",
            "conditions": [
                {
                    "subject": "SEVERITY",
                    "operator": "IS",
                    "value": "CRITICAL"
                }
            ]
        },
        {
            "name": "Limit High Vulnerabilities",
            "operator": "ALL",
            "violationState": "WARN",
            "conditions": [
                {
                    "subject": "SEVERITY",
                    "operator": "IS",
                    "value": "HIGH"
                }
            ]
        },
        {
            "name": "No GPL Licensed Components",
            "operator": "ANY",
            "violationState": "WARN",
            "conditions": [
                {"subject": "LICENSE", "operator": "IS", "value": "GPL-2.0"},
                {"subject": "LICENSE", "operator": "IS", "value": "GPL-3.0"},
                {"subject": "LICENSE", "operator": "IS", "value": "AGPL-3.0"}
            ]
        },
        {
            "name": "Components Must Have License",
            "operator": "ALL",
            "violationState": "INFO",
            "conditions": [
                {
                    "subject": "LICENSE",
                    "operator": "IS",
                    "value": "UNRESOLVED"
                }
            ]
        },
        {
            "name": "No High CVSS Scores",
            "operator": "ALL",
            "violationState": "FAIL",
            "conditions": [
                {
                    "subject": "CVSS",
                    "operator": "NUMERIC_GREATER_THAN",
                    "value": "7.0"
                }
            ]
        }
    ]
    
    created = 0
    print("\n📋 Creating default security policies...")
    for policy in policies:
        if dt_client.create_policy(policy):
            created += 1
    
    print(f"✓ Created {created} new policies")
    return created


def main():
    """Example usage of DependencyTrackClient"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Dependency Track Client')
    parser.add_argument('--dt-url', default='http://10.88.20.80:8081', help='DT server URL')
    parser.add_argument('--api-key', required=True, help='API key')
    parser.add_argument('--project-name', help='Project name')
    parser.add_argument('--project-version', help='Project version')
    parser.add_argument('--sbom', help='SBOM file to upload')
    parser.add_argument('--create-policies', action='store_true', help='Create default policies')
    parser.add_argument('--summary', action='store_true', help='Show project summary')
    
    args = parser.parse_args()
    
    # Create client
    client = DependencyTrackClient(args.dt_url, args.api_key)
    
    # Test connection
    if not client.test_connection():
        print("Failed to connect to Dependency Track")
        return
    
    # Create policies if requested
    if args.create_policies:
        create_default_policies(client)
    
    # Upload SBOM if provided
    if args.sbom and args.project_name and args.project_version:
        token = client.upload_sbom(args.sbom, args.project_name, args.project_version)
        if token:
            project = client.get_project(args.project_name, args.project_version)
            if project:
                client.wait_for_analysis(project['uuid'])
    
    # Show summary if requested
    if args.summary and args.project_name and args.project_version:
        client.print_analysis_summary(args.project_name, args.project_version)


if __name__ == "__main__":
    main()
