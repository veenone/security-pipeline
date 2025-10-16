#!/usr/bin/env python3
"""
Security Pipeline Setup Script
Initial setup and configuration for the security analysis pipeline
"""

import os
import sys
import subprocess
import json
import platform
from pathlib import Path


def print_header():
    """Print welcome header"""
    print("\n" + "="*60)
    print("🔧 SECURITY PIPELINE SETUP")
    print("="*60)
    print("This script will help you set up the security analysis pipeline")
    print("for your Python project.\n")


def check_python_version():
    """Check if Python version is compatible"""
    print("📌 Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 7:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro} found")
        return True
    else:
        print(f"  ✗ Python 3.7+ required (found {version.major}.{version.minor})")
        return False


def check_virtual_environment():
    """Check if running in a virtual environment"""
    print("\n📌 Checking virtual environment...")
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    
    if in_venv:
        print(f"  ✓ Virtual environment detected: {sys.prefix}")
        return True
    else:
        print("  ⚠️ Not in virtual environment")
        print("    Recommendation: Activate your venv before running setup")
        response = input("    Continue anyway? (y/N): ").strip().lower()
        return response == 'y'


def install_python_packages():
    """Install required Python packages"""
    print("\n📌 Installing Python packages...")
    
    packages = [
        ("cyclonedx-bom", "SBOM generation"),
        ("requests", "API communication"),
    ]
    
    for package, description in packages:
        print(f"  Installing {package} ({description})...")
        try:
            # Try to import first
            module_name = package.replace("-", "_")
            __import__(module_name)
            print(f"    ✓ {package} already installed")
        except ImportError:
            # Install package
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", package],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                print(f"    ✓ {package} installed successfully")
            else:
                print(f"    ✗ Failed to install {package}")
                print(f"      Error: {result.stderr}")
                return False
    
    return True


def check_trivy():
    """Check if Trivy is installed"""
    print("\n📌 Checking Trivy installation...")
    
    is_windows = platform.system() == "Windows"
    trivy_cmd = "trivy.exe" if is_windows else "trivy"
    
    # Check if Trivy is in PATH
    try:
        result = subprocess.run(
            [trivy_cmd, "version"],
            capture_output=True,
            text=True,
            shell=is_windows
        )
        if result.returncode == 0:
            print(f"  ✓ Trivy found in PATH")
            return True
    except FileNotFoundError:
        pass
    
    # Check local directory
    local_trivy = os.path.join(os.path.dirname(__file__), trivy_cmd)
    if os.path.exists(local_trivy):
        print(f"  ✓ Trivy found locally: {local_trivy}")
        return True
    
    print("  ⚠️ Trivy not found (optional but recommended)")
    print("    To install Trivy:")
    
    if is_windows:
        print("      Windows: Download from https://github.com/aquasecurity/trivy/releases")
        print("      Or use: choco install trivy")
    elif platform.system() == "Darwin":
        print("      macOS: brew install trivy")
    else:
        print("      Linux: sudo apt-get install trivy")
        print("      Or download from https://github.com/aquasecurity/trivy/releases")
    
    response = input("\n    Continue without Trivy? (y/N): ").strip().lower()
    return response == 'y'


def setup_directories():
    """Create necessary directories"""
    print("\n📌 Setting up directories...")
    
    directories = [
        "sbom_output",
        "security_reports",
        "security"
    ]
    
    for dir_name in directories:
        os.makedirs(dir_name, exist_ok=True)
        print(f"  ✓ Created/verified: {dir_name}/")
    
    return True


def configure_dependency_track():
    """Configure Dependency Track connection"""
    print("\n📌 Configuring Dependency Track connection...")
    
    config = {
        "dt_url": "http://10.88.20.80:8081",
        "dt_api_key": "",
        "project_name": "MyProject",
        "project_version": "1.0.0",
        "output_dir": "sbom_output",
        "reports_dir": "security_reports"
    }
    
    # Check if config already exists
    if os.path.exists("config.json"):
        print("  ℹ️ Existing configuration found")
        with open("config.json", "r", encoding='utf-8') as f:
            config = json.load(f)
        print(f"    DT URL: {config['dt_url']}")
        print(f"    Project: {config['project_name']} v{config['project_version']}")
        
        response = input("\n  Keep existing configuration? (Y/n): ").strip().lower()
        if response != 'n':
            return True
    
    print("\n  Enter Dependency Track configuration:")
    
    # Get DT URL
    default_url = config['dt_url']
    dt_url = input(f"    DT URL [{default_url}]: ").strip()
    config['dt_url'] = dt_url if dt_url else default_url
    
    # Get API key
    print("\n    To get API key:")
    print("    1. Login to Dependency Track")
    print("    2. Go to Administration → Access Management → Teams")
    print("    3. Create/select team with permissions:")
    print("       - BOM_UPLOAD")
    print("       - PROJECT_CREATION_UPLOAD")
    print("       - VIEW_PORTFOLIO")
    print("       - POLICY_MANAGEMENT (optional)")
    print("    4. Go to API Keys tab → Generate Key")
    
    api_key = input("\n    API Key: ").strip()
    if not api_key:
        print("    ⚠️ No API key provided - you'll need to add it later")
    config['dt_api_key'] = api_key
    
    # Get project info
    project_name = input(f"    Project Name [{config['project_name']}]: ").strip()
    config['project_name'] = project_name if project_name else config['project_name']
    
    project_version = input(f"    Project Version [{config['project_version']}]: ").strip()
    config['project_version'] = project_version if project_version else config['project_version']
    
    # Save configuration
    with open("config.json", "w", encoding='utf-8') as f:
        json.dump(config, f, indent=2)
    
    print(f"\n  ✓ Configuration saved to config.json")
    
    # Test connection if API key provided
    if config['dt_api_key']:
        print("\n  Testing connection to Dependency Track...")
        try:
            import requests
            response = requests.get(
                f"{config['dt_url']}/api/version",
                headers={"X-API-Key": config['dt_api_key']},
                timeout=5
            )
            if response.status_code == 200:
                version = response.json().get('version', 'Unknown')
                print(f"    ✓ Successfully connected to DT v{version}")
            else:
                print(f"    ✗ Connection failed: {response.status_code}")
                print("      Please verify URL and API key")
        except Exception as e:
            print(f"    ✗ Connection error: {e}")
            print("      Please verify URL is correct and DT is running")
    
    return True


def download_trivy_windows():
    """Download Trivy for Windows"""
    print("\n📌 Downloading Trivy for Windows...")
    
    import urllib.request
    import zipfile
    
    trivy_url = "https://github.com/aquasecurity/trivy/releases/latest/download/trivy_0.48.1_Windows-64bit.zip"
    zip_file = "trivy.zip"
    
    try:
        print("  Downloading Trivy...")
        urllib.request.urlretrieve(trivy_url, zip_file)
        
        print("  Extracting Trivy...")
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(".")
        
        os.remove(zip_file)
        
        if os.path.exists("trivy.exe"):
            print("  ✓ Trivy downloaded successfully")
            return True
        else:
            print("  ✗ Trivy extraction failed")
            return False
            
    except Exception as e:
        print(f"  ✗ Download failed: {e}")
        return False


def copy_scripts():
    """Copy security scripts to security folder"""
    print("\n📌 Setting up security scripts...")
    
    scripts = [
        "security_pipeline.py",
        "dt_helper.py"
    ]
    
    # The scripts should be in the same directory as this setup script
    source_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = "security"
    
    for script in scripts:
        source_file = os.path.join(source_dir, script)
        target_file = os.path.join(target_dir, script)
        
        if os.path.exists(source_file):
            # Copy content
            with open(source_file, 'r', encoding='utf-8') as f:
                content = f.read()
            with open(target_file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  ✓ Copied {script}")
        else:
            print(f"  ⚠️ {script} not found in source directory")
    
    return True


def create_batch_files():
    """Create convenience batch/shell scripts"""
    print("\n📌 Creating convenience scripts...")
    
    is_windows = platform.system() == "Windows"
    
    if is_windows:
        # Create Windows batch file
        batch_content = """@echo off
echo Starting Security Pipeline...
cd /d "%~dp0"
python security\\security_pipeline.py %*
pause
"""
        with open("run_security.bat", "w", encoding='utf-8') as f:
            f.write(batch_content)
        print("  ✓ Created run_security.bat")
        
        # Create auto-run batch file
        auto_batch = """@echo off
echo Running Complete Security Analysis...
cd /d "%~dp0"
python security\\security_pipeline.py --auto
pause
"""
        with open("run_analysis.bat", "w", encoding='utf-8') as f:
            f.write(auto_batch)
        print("  ✓ Created run_analysis.bat")
    else:
        # Create Unix shell script
        shell_content = """#!/bin/bash
echo "Starting Security Pipeline..."
cd "$(dirname "$0")"
python3 security/security_pipeline.py "$@"
"""
        with open("run_security.sh", "w", encoding='utf-8') as f:
            f.write(shell_content)
        os.chmod("run_security.sh", 0o755)
        print("  ✓ Created run_security.sh")
        
        # Create auto-run shell script
        auto_shell = """#!/bin/bash
echo "Running Complete Security Analysis..."
cd "$(dirname "$0")"
python3 security/security_pipeline.py --auto
"""
        with open("run_analysis.sh", "w", encoding='utf-8') as f:
            f.write(auto_shell)
        os.chmod("run_analysis.sh", 0o755)
        print("  ✓ Created run_analysis.sh")
    
    return True


def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "="*60)
    print("✅ SETUP COMPLETE!")
    print("="*60)
    
    print("\n📋 NEXT STEPS:")
    print("\n1. Verify Configuration:")
    print("   Edit config.json if needed to update:")
    print("   - Dependency Track URL")
    print("   - API Key")
    print("   - Project name and version")
    
    print("\n2. Enable DT Analyzers (Manual - IMPORTANT):")
    print("   a. Login to Dependency Track UI")
    print("   b. Go to Administration → Analyzers")
    print("   c. Enable:")
    print("      - Internal Analyzer")
    print("      - OSS Index Analyzer")
    print("      - CPE Analyzer")
    
    print("\n3. Run Security Analysis:")
    
    is_windows = platform.system() == "Windows"
    if is_windows:
        print("   Option A: Double-click run_security.bat for interactive menu")
        print("   Option B: Double-click run_analysis.bat for automatic analysis")
        print("   Option C: Run from command line:")
        print("      python security\\security_pipeline.py")
    else:
        print("   Option A: ./run_security.sh for interactive menu")
        print("   Option B: ./run_analysis.sh for automatic analysis")
        print("   Option C: Run from command line:")
        print("      python3 security/security_pipeline.py")
    
    print("\n4. View Results:")
    print("   - Check security_reports/ folder for HTML reports")
    print("   - Visit Dependency Track UI to see detailed analysis")
    
    print("\n5. Daily Usage:")
    print("   Run the analysis regularly (daily/weekly) to track security trends")
    
    print("\n📖 For detailed help, run the security pipeline and choose option 9")
    print("   for the user guide.")
    
    print("\n" + "="*60)


def main():
    """Main setup execution"""
    print_header()
    
    # Run all setup steps
    steps = [
        ("Checking Python version", check_python_version),
        ("Checking virtual environment", check_virtual_environment),
        ("Installing Python packages", install_python_packages),
        ("Setting up directories", setup_directories),
        ("Configuring Dependency Track", configure_dependency_track),
        ("Checking Trivy", check_trivy),
        ("Copying scripts", copy_scripts),
        ("Creating convenience scripts", create_batch_files),
    ]
    
    for step_name, step_func in steps:
        print(f"\n▶️ {step_name}...")
        if not step_func():
            print(f"\n✗ Setup failed at: {step_name}")
            print("  Please fix the issue and run setup again.")
            return 1
    
    # Offer to download Trivy for Windows
    if platform.system() == "Windows" and not os.path.exists("trivy.exe"):
        response = input("\n📌 Download Trivy for Windows now? (y/N): ").strip().lower()
        if response == 'y':
            download_trivy_windows()
    
    print_next_steps()
    return 0


if __name__ == "__main__":
    sys.exit(main())
