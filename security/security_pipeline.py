#!/usr/bin/env python3
"""
Dependency Track Security Pipeline - Master Orchestrator
A comprehensive security analysis tool for Python projects
"""

import os
import sys
import json
import subprocess
import time
import argparse
from datetime import datetime
from pathlib import Path

# Configuration defaults (can be overridden via config.json or command line)
DEFAULT_CONFIG = {
    "dt_url": "http://10.88.20.80:8081",
    "dt_api_key": "odt_HfT3GMhI_EmU8Kk6cD7lZPsqywDO7SLzqp0QknkG4",
    "project_name": "Obtana",
    "project_version": "2.3.0a",
    "output_dir": "sbom_output",
    "reports_dir": "security_reports"
}

class SecurityPipeline:
    def __init__(self, config_file="config.json"):
        """Initialize the security pipeline with configuration"""
        self.config = self.load_config(config_file)
        self.setup_directories()
        
    def load_config(self, config_file):
        """Load configuration from file or use defaults"""
        config = DEFAULT_CONFIG.copy()
        
        if os.path.exists(config_file):
            print(f"📁 Loading configuration from {config_file}")
            with open(config_file, 'r', encoding='utf-8') as f:
                config.update(json.load(f))
        else:
            print(f"ℹ️ No config file found, using defaults")
            self.save_config(config, config_file)
        
        return config
    
    def save_config(self, config, config_file):
        """Save configuration to file"""
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2)
        print(f"💾 Configuration saved to {config_file}")
    
    def setup_directories(self):
        """Create necessary directories"""
        for dir_name in [self.config['output_dir'], self.config['reports_dir']]:
            os.makedirs(dir_name, exist_ok=True)
    
    def print_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print("🔒 DEPENDENCY TRACK SECURITY PIPELINE")
        print("="*60)
        print(f"Project: {self.config['project_name']} v{self.config['project_version']}")
        print(f"DT Server: {self.config['dt_url']}")
        print("-"*60)
        print("\n📋 MAIN MENU:")
        print("  1. 🚀 Run Complete Analysis (Recommended)")
        print("  2. 📦 Generate SBOM Only")
        print("  3. 🔍 Run Trivy Scan Only")
        print("  4. 📤 Upload SBOM to Dependency Track")
        print("  5. 📊 Check Analysis Results")
        print("  6. 📋 Setup Policies")
        print("  7. 🧪 Run Test with Known Vulnerabilities")
        print("  8. ⚙️  Configure Settings")
        print("  9. 📖 View User Guide")
        print("  0. 🚪 Exit")
        print("-"*60)
    
    def run(self):
        """Main execution loop"""
        while True:
            self.print_menu()
            choice = input("\n👉 Enter your choice (0-9): ").strip()
            
            if choice == '1':
                self.run_complete_analysis()
            elif choice == '2':
                self.generate_sbom()
            elif choice == '3':
                self.run_trivy_scan()
            elif choice == '4':
                self.upload_sbom()
            elif choice == '5':
                self.check_results()
            elif choice == '6':
                self.setup_policies()
            elif choice == '7':
                self.run_vulnerability_test()
            elif choice == '8':
                self.configure_settings()
            elif choice == '9':
                self.show_user_guide()
            elif choice == '0':
                print("\n👋 Goodbye!")
                break
            else:
                print("\n❌ Invalid choice, please try again")
            
            if choice != '0':
                input("\n⏸️  Press Enter to continue...")
    
    def run_complete_analysis(self):
        """Run the complete security analysis pipeline"""
        print("\n🚀 RUNNING COMPLETE ANALYSIS")
        print("="*60)
        
        steps = [
            ("Checking environment", self.check_environment),
            ("Generating SBOM", self.generate_sbom),
            ("Running Trivy scan", self.run_trivy_scan),
            ("Uploading to Dependency Track", self.upload_sbom),
            ("Waiting for analysis", self.wait_for_analysis),
            ("Fetching results", self.check_results),
            ("Generating report", self.generate_report)
        ]
        
        for step_name, step_func in steps:
            print(f"\n▶️ {step_name}...")
            success = step_func()
            if not success:
                print(f"  ⚠️ {step_name} failed, continuing anyway...")
        
        print("\n✅ Complete analysis finished!")
        print(f"📊 Reports saved in: {self.config['reports_dir']}/")
    
    def check_environment(self):
        """Check if all required tools are installed"""
        print("  Checking required tools...")
        
        tools = {
            "Python": (sys.executable, "--version"),
            "pip": (sys.executable, "-m", "pip", "--version"),
            "Trivy": ("trivy", "version")
        }
        
        all_good = True
        for tool_name, cmd in tools.items():
            try:
                result = subprocess.run(cmd, capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"    ✓ {tool_name} found")
                else:
                    print(f"    ✗ {tool_name} not working properly")
                    all_good = False
            except FileNotFoundError:
                print(f"    ✗ {tool_name} not found")
                all_good = False
        
        # Check Python packages
        required_packages = ["cyclonedx-bom", "requests"]
        for package in required_packages:
            try:
                __import__(package.replace("-", "_"))
                print(f"    ✓ {package} installed")
            except ImportError:
                print(f"    ✗ {package} not installed")
                print(f"      Installing {package}...")
                subprocess.run([sys.executable, "-m", "pip", "install", package], 
                             capture_output=True)
        
        return all_good
    
    def generate_sbom(self):
        """Generate SBOM using CycloneDX"""
        print("  Generating SBOM with CycloneDX...")
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        sbom_file = f"{self.config['output_dir']}/sbom_{timestamp}.json"
        
        try:
            # Check if in virtual environment
            in_venv = hasattr(sys, 'real_prefix') or (
                hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
            )
            
            if in_venv:
                print(f"    ✓ Virtual environment detected: {sys.prefix}")
            
            # Use the simplest command that works with all versions
            # CycloneDX auto-detects JSON format from .json extension
            result = subprocess.run(
                [sys.executable, "-m", "cyclonedx_py", "environment", 
                 "-o", sbom_file],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                # Enhance SBOM with metadata
                self.enhance_sbom(sbom_file)
                self.config['last_sbom'] = sbom_file
                print(f"    ✓ SBOM generated: {sbom_file}")
                return True
            else:
                print(f"    ✗ Failed to generate SBOM")
                if result.stderr:
                    # Show cleaner error message
                    error_lines = result.stderr.strip().split('\n')
                    for line in error_lines[:2]:  # Show first 2 lines
                        if line.strip():
                            print(f"      {line.strip()}")
                return False
                
        except Exception as e:
            print(f"    ✗ Error generating SBOM: {e}")
            return False
    
    def enhance_sbom(self, sbom_file):
        """Enhance SBOM with additional metadata"""
        try:
            with open(sbom_file, 'r', encoding='utf-8') as f:
                sbom = json.load(f)
            
            # Add metadata
            if "metadata" not in sbom:
                sbom["metadata"] = {}
            
            sbom["metadata"]["timestamp"] = datetime.utcnow().isoformat() + "Z"
            sbom["metadata"]["component"] = {
                "type": "application",
                "name": self.config['project_name'],
                "version": self.config['project_version']
            }
            
            # Ensure version field exists (required by DT)
            if "version" not in sbom:
                sbom["version"] = 1
            
            # Save enhanced SBOM
            with open(sbom_file, 'w', encoding='utf-8') as f:
                json.dump(sbom, f, indent=2)
            
            print(f"    ✓ SBOM enhanced with metadata")
            
        except Exception as e:
            print(f"    ⚠️ Could not enhance SBOM: {e}")
    
    def run_trivy_scan(self):
        """Run Trivy vulnerability scan"""
        print("  Running Trivy scan...")
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = f"{self.config['reports_dir']}/trivy_report_{timestamp}.json"
        
        # Check if Trivy is available
        trivy_cmd = self.find_trivy()
        if not trivy_cmd:
            print("    ✗ Trivy not found")
            return False
        
        try:
            # Run Trivy scan
            cmd = [
                trivy_cmd, "fs",
                "--format", "json",
                "--output", report_file,
                "--severity", "CRITICAL,HIGH,MEDIUM,LOW",
                "--scanners", "vuln,secret,misconfig",
                "--skip-dirs", "venv,.venv,node_modules,.git",
                "."
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if os.path.exists(report_file):
                self.config['last_trivy_report'] = report_file
                print(f"    ✓ Trivy scan complete: {report_file}")
                self.parse_trivy_report(report_file)
                return True
            else:
                print(f"    ✗ Trivy scan failed")
                return False
                
        except Exception as e:
            print(f"    ✗ Error running Trivy: {e}")
            return False
    
    def find_trivy(self):
        """Find Trivy executable"""
        import platform
        
        is_windows = platform.system() == "Windows"
        trivy_cmd = "trivy.exe" if is_windows else "trivy"
        
        # Check if in PATH
        try:
            result = subprocess.run([trivy_cmd, "version"], 
                                  capture_output=True, 
                                  shell=is_windows)
            if result.returncode == 0:
                return trivy_cmd
        except:
            pass
        
        # Check local directory
        if is_windows:
            local_trivy = os.path.join(os.path.dirname(__file__), "trivy.exe")
            if os.path.exists(local_trivy):
                return local_trivy
        
        return None
    
    def parse_trivy_report(self, report_file):
        """Parse and display Trivy report summary"""
        try:
            with open(report_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            summary = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
            
            for result in data.get("Results", []):
                for vuln in result.get("Vulnerabilities", []):
                    severity = vuln.get("Severity", "UNKNOWN")
                    if severity in summary:
                        summary[severity] += 1
            
            print("    📊 Vulnerability Summary:")
            for sev in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
                if summary[sev] > 0:
                    print(f"      {sev}: {summary[sev]}")
            
        except Exception as e:
            print(f"    ⚠️ Could not parse Trivy report: {e}")
    
    def upload_sbom(self):
        """Upload SBOM to Dependency Track"""
        print("  Uploading SBOM to Dependency Track...")
        
        # Find latest SBOM if not specified
        if 'last_sbom' not in self.config:
            sbom_files = list(Path(self.config['output_dir']).glob("sbom_*.json"))
            if not sbom_files:
                print("    ✗ No SBOM file found. Generate one first.")
                return False
            self.config['last_sbom'] = str(max(sbom_files, key=os.path.getctime))
        
        sbom_file = self.config['last_sbom']
        
        try:
            import requests
            import base64
            
            with open(sbom_file, 'rb') as f:
                sbom_base64 = base64.b64encode(f.read()).decode('utf-8')
            
            headers = {
                "X-API-Key": self.config['dt_api_key'],
                "Content-Type": "application/json"
            }
            
            payload = {
                "projectName": self.config['project_name'],
                "projectVersion": self.config['project_version'],
                "autoCreate": True,
                "bom": sbom_base64
            }
            
            response = requests.put(
                f"{self.config['dt_url']}/api/v1/bom",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                self.config['upload_token'] = result.get('token', 'N/A')
                print(f"    ✓ SBOM uploaded successfully")
                print(f"      Token: {self.config['upload_token']}")
                
                # Get project UUID
                self.fetch_project_uuid()
                return True
            else:
                print(f"    ✗ Upload failed: {response.status_code}")
                print(f"      {response.text}")
                return False
                
        except Exception as e:
            print(f"    ✗ Error uploading SBOM: {e}")
            return False
    
    def fetch_project_uuid(self):
        """Fetch project UUID from Dependency Track"""
        try:
            import requests
            
            headers = {"X-API-Key": self.config['dt_api_key']}
            
            response = requests.get(
                f"{self.config['dt_url']}/api/v1/project/lookup",
                headers=headers,
                params={
                    "name": self.config['project_name'],
                    "version": self.config['project_version']
                }
            )
            
            if response.status_code == 200:
                project = response.json()
                self.config['project_uuid'] = project.get('uuid')
                print(f"      Project UUID: {self.config['project_uuid']}")
                
        except Exception as e:
            print(f"      ⚠️ Could not fetch project UUID: {e}")
    
    def wait_for_analysis(self):
        """Wait for Dependency Track analysis to complete"""
        print("  Waiting for analysis...")
        
        if 'project_uuid' not in self.config:
            print("    ⚠️ No project UUID, skipping wait")
            return False
        
        try:
            import requests
            headers = {"X-API-Key": self.config['dt_api_key']}
            
            for i in range(12):  # Wait up to 60 seconds
                response = requests.get(
                    f"{self.config['dt_url']}/api/v1/project/{self.config['project_uuid']}",
                    headers=headers
                )
                
                if response.status_code == 200:
                    project = response.json()
                    if project.get('lastBomImportProcessingFinished'):
                        print("    ✓ Analysis complete")
                        return True
                
                time.sleep(5)
                print(".", end="", flush=True)
            
            print("\n    ⚠️ Analysis timeout - results may be incomplete")
            return True
            
        except Exception as e:
            print(f"    ✗ Error waiting for analysis: {e}")
            return False
    
    def check_results(self):
        """Check and display analysis results from Dependency Track"""
        print("\n📊 CHECKING ANALYSIS RESULTS")
        print("="*60)
        
        if 'project_uuid' not in self.config:
            self.fetch_project_uuid()
            if 'project_uuid' not in self.config:
                print("  ✗ Project not found in Dependency Track")
                return False
        
        try:
            import requests
            headers = {"X-API-Key": self.config['dt_api_key']}
            
            # Fetch metrics
            response = requests.get(
                f"{self.config['dt_url']}/api/v1/metrics/project/{self.config['project_uuid']}/current",
                headers=headers
            )
            
            if response.status_code == 200:
                metrics = response.json()
                print(f"\n  📈 Risk Metrics:")
                print(f"    Risk Score: {metrics.get('inheritedRiskScore', 0)}")
                print(f"    Components: {metrics.get('components', 0)}")
                print(f"    Vulnerable: {metrics.get('vulnerableComponents', 0)}")
                print(f"    Vulnerabilities: {metrics.get('vulnerabilities', 0)}")
                print(f"    Policy Violations: {metrics.get('policyViolations', 0)}")
            
            # Fetch vulnerabilities
            response = requests.get(
                f"{self.config['dt_url']}/api/v1/vulnerability/project/{self.config['project_uuid']}",
                headers=headers
            )
            
            if response.status_code == 200:
                vulns = response.json()
                if vulns:
                    severity_count = {}
                    for v in vulns:
                        sev = v.get('severity', 'UNKNOWN')
                        severity_count[sev] = severity_count.get(sev, 0) + 1
                    
                    print(f"\n  🚨 Vulnerabilities by Severity:")
                    for sev in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:
                        if sev in severity_count:
                            print(f"    {sev}: {severity_count[sev]}")
            
            # Fetch policy violations
            response = requests.get(
                f"{self.config['dt_url']}/api/v1/violation/project/{self.config['project_uuid']}",
                headers=headers
            )
            
            if response.status_code == 200:
                violations = response.json()
                if violations:
                    print(f"\n  📋 Policy Violations: {len(violations)}")
            
            print(f"\n  🌐 View in Dependency Track:")
            print(f"    {self.config['dt_url']}/projects/{self.config['project_uuid']}")
            
            return True
            
        except Exception as e:
            print(f"  ✗ Error checking results: {e}")
            return False
    
    def generate_report(self):
        """Generate comprehensive HTML report"""
        print("  Generating report...")
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = f"{self.config['reports_dir']}/security_report_{timestamp}.html"
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Security Report - {self.config['project_name']}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 3px solid #007acc; padding-bottom: 10px; }}
        h2 {{ color: #555; margin-top: 30px; }}
        .summary {{ background: #e7f3ff; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        .critical {{ color: #d32f2f; font-weight: bold; }}
        .high {{ color: #f57c00; font-weight: bold; }}
        .medium {{ color: #fbc02d; }}
        .low {{ color: #388e3c; }}
        .success {{ color: green; }}
        .warning {{ color: orange; }}
        .info-box {{ background: #f0f0f0; padding: 10px; border-left: 4px solid #007acc; margin: 10px 0; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background: #007acc; color: white; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔒 Security Analysis Report</h1>
        <div class="summary">
            <p><strong>Project:</strong> {self.config['project_name']} v{self.config['project_version']}</p>
            <p><strong>Analysis Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Dependency Track Server:</strong> {self.config['dt_url']}</p>
"""
        
        if 'project_uuid' in self.config:
            html += f'            <p><strong>View in DT:</strong> <a href="{self.config["dt_url"]}/projects/{self.config["project_uuid"]}" target="_blank">Open Dashboard →</a></p>\n'
        
        html += """        </div>
        
        <h2>📊 Analysis Tools Used</h2>
        <ul>
            <li>CycloneDX - SBOM Generation</li>
            <li>Trivy - Vulnerability Scanning</li>
            <li>Dependency Track - Centralized Management</li>
        </ul>
        
        <h2>📁 Generated Files</h2>
        <div class="info-box">
"""
        
        # List generated files
        for dir_name in [self.config['output_dir'], self.config['reports_dir']]:
            if os.path.exists(dir_name):
                files = os.listdir(dir_name)
                if files:
                    html += f"            <strong>{dir_name}:</strong><br>\n"
                    for file in sorted(files)[-5:]:  # Show last 5 files
                        html += f"            • {file}<br>\n"
        
        html += """        </div>
        
        <div class="info-box">
            <strong>Next Steps:</strong><br>
            • Review vulnerabilities in Dependency Track<br>
            • Address critical and high severity issues<br>
            • Update outdated dependencies<br>
            • Re-run analysis after fixes
        </div>
    </div>
</body>
</html>"""
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"    ✓ Report generated: {report_file}")
        return True
    
    def setup_policies(self):
        """Setup security policies in Dependency Track"""
        print("\n📋 SETTING UP POLICIES")
        print("="*60)
        
        try:
            import requests
            headers = {
                "X-API-Key": self.config['dt_api_key'],
                "Content-Type": "application/json"
            }
            
            policies = [
                {
                    "name": "No Critical Vulnerabilities",
                    "operator": "ALL",
                    "violationState": "FAIL",
                    "conditions": [{"subject": "SEVERITY", "operator": "IS", "value": "CRITICAL"}]
                },
                {
                    "name": "Limit High Vulnerabilities",
                    "operator": "ALL",
                    "violationState": "WARN",
                    "conditions": [{"subject": "SEVERITY", "operator": "IS", "value": "HIGH"}]
                },
                {
                    "name": "No GPL Licenses",
                    "operator": "ANY",
                    "violationState": "WARN",
                    "conditions": [
                        {"subject": "LICENSE", "operator": "IS", "value": "GPL-2.0"},
                        {"subject": "LICENSE", "operator": "IS", "value": "GPL-3.0"}
                    ]
                }
            ]
            
            created = 0
            for policy in policies:
                print(f"  Creating: {policy['name']}")
                
                # Check if exists
                check_response = requests.get(
                    f"{self.config['dt_url']}/api/v1/policy",
                    headers=headers
                )
                
                if check_response.status_code == 200:
                    existing = check_response.json()
                    if any(p['name'] == policy['name'] for p in existing):
                        print(f"    ⚠️ Already exists")
                        continue
                
                # Create policy
                response = requests.put(
                    f"{self.config['dt_url']}/api/v1/policy",
                    headers=headers,
                    json=policy
                )
                
                if response.status_code in [200, 201]:
                    print(f"    ✓ Created")
                    created += 1
                else:
                    print(f"    ✗ Failed: {response.status_code}")
            
            print(f"\n✓ Created {created} new policies")
            return True
            
        except Exception as e:
            print(f"  ✗ Error setting up policies: {e}")
            return False
    
    def run_vulnerability_test(self):
        """Run test with known vulnerable components"""
        print("\n🧪 RUNNING VULNERABILITY TEST")
        print("="*60)
        
        # Create test SBOM with known vulnerabilities
        test_sbom = {
            "bomFormat": "CycloneDX",
            "specVersion": "1.4",
            "version": 1,
            "metadata": {
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "component": {
                    "type": "application",
                    "name": "VulnerabilityTest",
                    "version": "1.0.0"
                }
            },
            "components": [
                {
                    "type": "library",
                    "bom-ref": "pkg:pypi/requests@2.3.0",
                    "name": "requests",
                    "version": "2.3.0",
                    "purl": "pkg:pypi/requests@2.3.0"
                },
                {
                    "type": "library",
                    "bom-ref": "pkg:pypi/django@2.2.0",
                    "name": "django",
                    "version": "2.2.0",
                    "purl": "pkg:pypi/django@2.2.0"
                },
                {
                    "type": "library",
                    "bom-ref": "pkg:pypi/flask@0.12.0",
                    "name": "flask",
                    "version": "0.12.0",
                    "purl": "pkg:pypi/flask@0.12.0"
                }
            ]
        }
        
        test_file = f"{self.config['output_dir']}/test_vulnerabilities.json"
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_sbom, f, indent=2)
        
        print(f"  ✓ Created test SBOM with vulnerable components")
        print(f"    Components: requests 2.3.0, django 2.2.0, flask 0.12.0")
        
        # Upload test SBOM
        original_name = self.config['project_name']
        original_version = self.config['project_version']
        
        self.config['project_name'] = "VulnerabilityTest"
        self.config['project_version'] = "1.0.0"
        self.config['last_sbom'] = test_file
        
        print("\n  Uploading test SBOM...")
        self.upload_sbom()
        
        # Restore original config
        self.config['project_name'] = original_name
        self.config['project_version'] = original_version
        
        print("\n  ⏳ Wait 1-2 minutes then check results in DT")
        return True
    
    def configure_settings(self):
        """Configure pipeline settings"""
        print("\n⚙️ CONFIGURATION")
        print("="*60)
        
        print("\nCurrent Settings:")
        for key, value in self.config.items():
            if key not in ['last_sbom', 'last_trivy_report', 'upload_token', 'project_uuid']:
                print(f"  {key}: {value}")
        
        print("\n1. Change DT URL")
        print("2. Change API Key")
        print("3. Change Project Name")
        print("4. Change Project Version")
        print("5. Reset to Defaults")
        print("0. Back to Main Menu")
        
        choice = input("\nChoice: ").strip()
        
        if choice == '1':
            self.config['dt_url'] = input(f"New DT URL [{self.config['dt_url']}]: ").strip() or self.config['dt_url']
        elif choice == '2':
            self.config['dt_api_key'] = input("New API Key: ").strip() or self.config['dt_api_key']
        elif choice == '3':
            self.config['project_name'] = input(f"New Project Name [{self.config['project_name']}]: ").strip() or self.config['project_name']
        elif choice == '4':
            self.config['project_version'] = input(f"New Version [{self.config['project_version']}]: ").strip() or self.config['project_version']
        elif choice == '5':
            self.config = DEFAULT_CONFIG.copy()
            print("  ✓ Reset to defaults")
        
        self.save_config(self.config, "config.json")
        return True
    
    def show_user_guide(self):
        """Display user guide"""
        print("\n📖 USER GUIDE")
        print("="*60)
        print("""
QUICK START GUIDE:
-----------------
1. First Time Setup:
   - Ensure you're in your Python project directory
   - Activate your virtual environment (if using one)
   - Install requirements: pip install cyclonedx-bom requests
   - Install Trivy (optional but recommended)

2. Run Complete Analysis:
   - Choose option 1 from the main menu
   - This will automatically:
     • Generate SBOM
     • Run vulnerability scans
     • Upload to Dependency Track
     • Generate reports

3. View Results:
   - Check the security_reports/ folder for HTML reports
   - Visit Dependency Track UI to see detailed analysis
   - Review vulnerabilities and policy violations

PREREQUISITES:
-------------
• Python 3.7+
• pip packages: cyclonedx-bom, requests
• Trivy (optional, for enhanced scanning)
• Access to Dependency Track server

TROUBLESHOOTING:
---------------
• No vulnerabilities showing?
  → Check if NVD database is updated in DT
  → Ensure analyzers are enabled in DT
  
• Upload failing?
  → Verify API key has proper permissions
  → Check network connectivity to DT server
  
• SBOM generation failing?
  → Ensure virtual environment is activated
  → Check if all dependencies are installed

DAILY USAGE:
-----------
For daily security scans, simply run option 1 (Complete Analysis)
from the main menu. Results will be automatically tracked in
Dependency Track for trend analysis.

TIPS:
-----
• Run analysis after updating dependencies
• Set up policies to enforce security standards
• Use the test mode to verify everything works
• Configure settings once and they'll be saved
        """)
        return True


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Dependency Track Security Pipeline')
    parser.add_argument('--config', default='config.json', help='Config file path')
    parser.add_argument('--auto', action='store_true', help='Run complete analysis without menu')
    parser.add_argument('--project-name', help='Project name')
    parser.add_argument('--project-version', help='Project version')
    parser.add_argument('--dt-url', help='Dependency Track URL')
    parser.add_argument('--dt-api-key', help='Dependency Track API key')
    
    args = parser.parse_args()
    
    # Create pipeline instance
    pipeline = SecurityPipeline(args.config)
    
    # Override config with command line arguments
    if args.project_name:
        pipeline.config['project_name'] = args.project_name
    if args.project_version:
        pipeline.config['project_version'] = args.project_version
    if args.dt_url:
        pipeline.config['dt_url'] = args.dt_url
    if args.dt_api_key:
        pipeline.config['dt_api_key'] = args.dt_api_key
    
    # Run in auto mode or interactive mode
    if args.auto:
        print("🚀 Running in automatic mode...")
        pipeline.run_complete_analysis()
    else:
        pipeline.run()


if __name__ == "__main__":
    main()
