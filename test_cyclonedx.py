#!/usr/bin/env python3
"""
CycloneDX Test Script
Tests CycloneDX installation and determines the correct command syntax
"""

import subprocess
import sys
import os
import json
import tempfile
from pathlib import Path

def test_cyclonedx_installation():
    """Test if CycloneDX is installed"""
    print("🔍 Testing CycloneDX installation...")
    
    try:
        # Try importing the module
        import cyclonedx_bom
        print(f"  ✓ CycloneDX module found")
        
        # Try to get version
        try:
            result = subprocess.run(
                [sys.executable, "-m", "cyclonedx_py", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                print(f"  ✓ Version: {result.stdout.strip()}")
            else:
                print(f"  ⚠️ Could not determine version")
        except Exception as e:
            print(f"  ⚠️ Version check failed: {e}")
        
        return True
        
    except ImportError:
        print("  ✗ CycloneDX is not installed")
        print("\n  To install:")
        print("    pip install cyclonedx-bom")
        return False

def test_command_formats():
    """Test different CycloneDX command formats"""
    print("\n🧪 Testing CycloneDX command formats...")
    
    # Create a temporary output file
    with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as tmp:
        temp_file = tmp.name
    
    commands_to_test = [
        {
            "name": "Format 1: Auto-detect from extension",
            "cmd": [sys.executable, "-m", "cyclonedx_py", "environment", "-o", temp_file]
        },
        {
            "name": "Format 2: With -f json",
            "cmd": [sys.executable, "-m", "cyclonedx_py", "environment", "-o", temp_file, "-f", "json"]
        },
        {
            "name": "Format 3: With --format json",
            "cmd": [sys.executable, "-m", "cyclonedx_py", "environment", "-o", temp_file, "--format", "json"]
        },
        {
            "name": "Format 4: Legacy (no environment)",
            "cmd": [sys.executable, "-m", "cyclonedx_py", "-o", temp_file]
        },
        {
            "name": "Format 5: Requirements file",
            "cmd": [sys.executable, "-m", "cyclonedx_py", "requirements", "-o", temp_file]
        }
    ]
    
    working_formats = []
    
    for test in commands_to_test:
        print(f"\n  Testing: {test['name']}")
        print(f"    Command: {' '.join(test['cmd'])}")
        
        try:
            # Remove file if it exists
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            result = subprocess.run(
                test['cmd'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0 and os.path.exists(temp_file):
                # Check if valid JSON was created
                try:
                    with open(temp_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if "bomFormat" in data or "components" in data:
                        print(f"    ✓ SUCCESS - Valid SBOM created")
                        working_formats.append(test)
                    else:
                        print(f"    ⚠️ File created but not valid SBOM")
                except json.JSONDecodeError:
                    print(f"    ⚠️ File created but not valid JSON")
            else:
                print(f"    ✗ FAILED")
                if result.stderr:
                    print(f"      Error: {result.stderr.strip()[:100]}")
                    
        except subprocess.TimeoutExpired:
            print(f"    ✗ TIMEOUT")
        except Exception as e:
            print(f"    ✗ ERROR: {e}")
    
    # Clean up
    try:
        if os.path.exists(temp_file):
            os.remove(temp_file)
    except:
        pass
    
    return working_formats

def show_recommendations(working_formats):
    """Show recommendations based on test results"""
    print("\n" + "="*60)
    print("📋 RECOMMENDATIONS")
    print("="*60)
    
    if not working_formats:
        print("\n❌ No working command format found!")
        print("\nPossible solutions:")
        print("1. Reinstall CycloneDX: pip install --upgrade cyclonedx-bom")
        print("2. Check Python version (requires 3.7+)")
        print("3. Ensure virtual environment is activated")
        
    else:
        print(f"\n✅ Found {len(working_formats)} working format(s)!")
        
        print("\n🎯 Recommended command:")
        best = working_formats[0]
        print(f"  {best['name']}")
        print(f"  Command: {' '.join(best['cmd'])}")
        
        print("\n📝 For security_pipeline.py, use:")
        print("  result = subprocess.run(")
        print(f"      {best['cmd']},")
        print("      capture_output=True,")
        print("      text=True")
        print("  )")

def check_environment():
    """Check environment details"""
    print("\n🔧 Environment Details:")
    print(f"  Python: {sys.version}")
    print(f"  Executable: {sys.executable}")
    print(f"  Platform: {sys.platform}")
    
    # Check if in virtual environment
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    print(f"  Virtual Environment: {'Yes' if in_venv else 'No'}")
    if in_venv:
        print(f"  Venv Path: {sys.prefix}")

def main():
    print("="*60)
    print("CycloneDX Command Syntax Tester")
    print("="*60)
    
    check_environment()
    
    if not test_cyclonedx_installation():
        return 1
    
    working_formats = test_command_formats()
    show_recommendations(working_formats)
    
    return 0 if working_formats else 1

if __name__ == "__main__":
    sys.exit(main())
