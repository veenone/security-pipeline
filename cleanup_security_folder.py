#!/usr/bin/env python3
"""
Security Folder Cleanup Script
Removes all redundant scripts and organizes the final structure
"""

import os
import shutil
import sys
from pathlib import Path
from datetime import datetime


def print_header():
    """Print script header"""
    print("\n" + "="*60)
    print("🧹 SECURITY FOLDER CLEANUP")
    print("="*60)
    print("This script will remove all redundant scripts and organize")
    print("your security pipeline into a clean, maintainable structure.")
    print("-"*60)


def find_project_root():
    """Find the project root directory"""
    # Try common locations
    possible_paths = [
        r"C:\project\obtana",
        os.path.expanduser("~/project/obtana"),
        os.getcwd(),
        os.path.dirname(os.path.abspath(__file__))
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    # Ask user
    print("\n📁 Please enter your project root directory:")
    print("   (e.g., C:\\project\\obtana)")
    project_path = input("   Path: ").strip()
    
    if os.path.exists(project_path):
        return project_path
    else:
        print(f"❌ Path not found: {project_path}")
        sys.exit(1)


def backup_folder(folder_path):
    """Create a backup of the security folder"""
    if not os.path.exists(folder_path):
        return None
    
    backup_name = f"{folder_path}_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    print(f"\n📦 Creating backup: {backup_name}")
    
    try:
        shutil.copytree(folder_path, backup_name)
        print(f"   ✓ Backup created successfully")
        return backup_name
    except Exception as e:
        print(f"   ⚠️ Backup failed: {e}")
        return None


def get_scripts_to_delete():
    """List of scripts that should be deleted"""
    return [
        # Upload related
        "upload_sbom.py",
        "upload_to_dependency_track.py",
        "dt_upload.py",
        "sbom_upload.py",
        
        # Scanning
        "trivy_scan.py",
        "run_trivy.py",
        "vulnerability_scan.py",
        "scan_vulnerabilities.py",
        
        # Pipeline scripts
        "complete_pipeline.py",
        "pipeline.py",
        "run_pipeline.py",
        "security_scan.py",
        
        # SBOM generation
        "generate_enhanced_sbom.py",
        "generate_sbom.py",
        "generate_enhanced_sbom_with_cpe.py",
        "generate_sbom_with_dependencies.py",
        "sbom_generator.py",
        "create_sbom.py",
        
        # Configuration
        "configure_dt_vulnerability_sources.py",
        "configure_dt.py",
        "configure_policies.py",
        "dt_config.py",
        "configure_analyzers.py",
        
        # Setup and detection
        "setup_vulnerability_detection.py",
        "setup_policies.py",
        "setup_policies_auto.py",
        "setup_policies_fixed.py",
        "create_policies.py",
        "policy_manager.py",
        
        # Checking and verification
        "check_permissions.py",
        "check_vulnerabilities.py",
        "check_results.py",
        "verify_setup.py",
        "test_connection.py",
        
        # Force and trigger scripts
        "force_policy_evaluation.py",
        "trigger_analysis.py",
        "force_reanalysis.py",
        
        # NVD and updates
        "update_nvd_mirror.py",
        "nvd_updater.py",
        "mirror_update.py",
        
        # Helpers and utilities
        "dt_client.py",
        "dt_api.py",
        "dependency_track_helper.py",
        "utils.py",
        "helpers.py",
        
        # Analysis
        "dt_analyzer.py",
        "analyze_project.py",
        "security_analyzer.py",
        
        # Test scripts
        "test_vulnerabilities.py",
        "vulnerability_test.py",
        "test_setup.py",
        
        # Report generation
        "generate_report.py",
        "create_report.py",
        "report_generator.py",
        
        # Other redundant scripts
        "main.py",
        "run.py",
        "start.py",
        "execute.py",
        "orchestrator.py",
        "coordinator.py",
        "manager.py",
        
        # Merged or combined scripts
        "upload_and_verify.py",
        "scan_and_upload.py",
        "complete_analysis.py",
        "full_pipeline.py"
    ]


def get_files_to_keep():
    """List of files that should be kept"""
    return [
        # Essential scripts
        "security_pipeline.py",
        "dt_helper.py",
        "setup.py",
        
        # Documentation
        "USER_GUIDE.md",
        "README.md",
        "QUICK_REFERENCE.md",
        
        # Configuration
        "config.json",
        
        # Executables
        "trivy.exe",
        
        # Batch/Shell scripts
        "run_security.bat",
        "run_analysis.bat",
        "run_security.sh",
        "run_analysis.sh",
        
        # This cleanup script
        "cleanup_security_folder.py"
    ]


def clean_security_folder(project_root):
    """Clean up the security folder"""
    security_path = os.path.join(project_root, "security")
    
    if not os.path.exists(security_path):
        print(f"\n⚠️ Security folder not found: {security_path}")
        return False
    
    print(f"\n📂 Cleaning folder: {security_path}")
    
    # Get lists
    to_delete = get_scripts_to_delete()
    to_keep = get_files_to_keep()
    
    # Track what we do
    deleted_files = []
    kept_files = []
    not_found = []
    
    # Process files in security folder
    for file in os.listdir(security_path):
        file_path = os.path.join(security_path, file)
        
        # Skip directories
        if os.path.isdir(file_path):
            continue
        
        # Check if file should be deleted
        if file.lower() in [f.lower() for f in to_delete]:
            try:
                os.remove(file_path)
                deleted_files.append(file)
                print(f"   ✗ Deleted: {file}")
            except Exception as e:
                print(f"   ⚠️ Could not delete {file}: {e}")
        
        # Check if file should be kept
        elif file.lower() in [f.lower() for f in to_keep]:
            kept_files.append(file)
            print(f"   ✓ Kept: {file}")
        
        # Unknown files - ask user
        else:
            if file.endswith(('.py', '.pyw')) and file not in kept_files:
                response = input(f"   ? Unknown file '{file}' - Delete? (y/N): ").strip().lower()
                if response == 'y':
                    try:
                        os.remove(file_path)
                        deleted_files.append(file)
                        print(f"     ✗ Deleted: {file}")
                    except Exception as e:
                        print(f"     ⚠️ Could not delete: {e}")
                else:
                    kept_files.append(file)
                    print(f"     ✓ Kept: {file}")
    
    # Summary
    print(f"\n📊 Cleanup Summary:")
    print(f"   Deleted: {len(deleted_files)} files")
    print(f"   Kept: {len(kept_files)} files")
    
    return True


def organize_final_structure(project_root):
    """Organize the final folder structure"""
    print(f"\n📁 Organizing final structure...")
    
    # Essential files that should be in project root
    root_files = [
        "setup.py",
        "config.json",
        "USER_GUIDE.md",
        "README.md",
        "QUICK_REFERENCE.md",
        "run_security.bat",
        "run_analysis.bat",
        "run_security.sh",
        "run_analysis.sh"
    ]
    
    # Essential files for security folder
    security_files = [
        "security_pipeline.py",
        "dt_helper.py",
        "trivy.exe"
    ]
    
    security_path = os.path.join(project_root, "security")
    
    # Create security folder if it doesn't exist
    os.makedirs(security_path, exist_ok=True)
    
    # Move files to correct locations
    for file in root_files:
        src = os.path.join(security_path, file)
        dst = os.path.join(project_root, file)
        
        if os.path.exists(src) and not os.path.exists(dst):
            try:
                shutil.move(src, dst)
                print(f"   ↑ Moved {file} to project root")
            except Exception as e:
                print(f"   ⚠️ Could not move {file}: {e}")
    
    # Ensure security files are in security folder
    for file in security_files:
        src = os.path.join(project_root, file)
        dst = os.path.join(security_path, file)
        
        if os.path.exists(src) and not os.path.exists(dst):
            try:
                shutil.move(src, dst)
                print(f"   ↓ Moved {file} to security folder")
            except Exception as e:
                print(f"   ⚠️ Could not move {file}: {e}")
    
    # Create required directories
    dirs_to_create = ["sbom_output", "security_reports"]
    for dir_name in dirs_to_create:
        dir_path = os.path.join(project_root, dir_name)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
            print(f"   ✓ Created folder: {dir_name}/")
    
    print(f"   ✓ Structure organized successfully")
    return True


def print_final_structure(project_root):
    """Print the final folder structure"""
    print(f"\n📋 Final Structure:")
    print(f"\n{project_root}\\")
    
    # Check what exists
    items = {
        "Root Files": [
            "setup.py",
            "config.json",
            "run_security.bat",
            "run_analysis.bat",
            "USER_GUIDE.md",
            "README.md",
            "QUICK_REFERENCE.md"
        ],
        "security\\": [
            "security_pipeline.py",
            "dt_helper.py",
            "trivy.exe"
        ],
        "Folders": [
            "sbom_output\\",
            "security_reports\\",
            "venv\\"
        ]
    }
    
    for category, files in items.items():
        if category == "security\\":
            print(f"├── {category}")
            security_path = os.path.join(project_root, "security")
            for file in files:
                if os.path.exists(os.path.join(security_path, file)):
                    print(f"│   ├── {file} ✓")
        elif category == "Folders":
            for folder in files:
                folder_name = folder.rstrip("\\")
                if os.path.exists(os.path.join(project_root, folder_name)):
                    print(f"├── {folder} ✓")
        else:  # Root Files
            for file in files:
                if os.path.exists(os.path.join(project_root, file)):
                    print(f"├── {file} ✓")


def cleanup_empty_folders(project_root):
    """Remove empty folders"""
    print(f"\n🗑️ Cleaning up empty folders...")
    
    security_path = os.path.join(project_root, "security")
    
    # Check for empty subdirectories in security folder
    if os.path.exists(security_path):
        for item in os.listdir(security_path):
            item_path = os.path.join(security_path, item)
            if os.path.isdir(item_path):
                try:
                    if not os.listdir(item_path):  # Empty directory
                        os.rmdir(item_path)
                        print(f"   ✗ Removed empty folder: {item}")
                except Exception as e:
                    print(f"   ⚠️ Could not remove {item}: {e}")


def main():
    """Main cleanup execution"""
    print_header()
    
    # Find project root
    project_root = find_project_root()
    print(f"\n📍 Project root: {project_root}")
    
    # Confirm before proceeding
    print("\n⚠️  WARNING: This will delete many files from your security folder!")
    print("   A backup will be created first.")
    
    response = input("\n👉 Continue with cleanup? (y/N): ").strip().lower()
    if response != 'y':
        print("\n❌ Cleanup cancelled")
        return 0
    
    # Create backup
    security_path = os.path.join(project_root, "security")
    backup_path = backup_folder(security_path)
    
    # Perform cleanup
    if clean_security_folder(project_root):
        organize_final_structure(project_root)
        cleanup_empty_folders(project_root)
        print_final_structure(project_root)
        
        print("\n" + "="*60)
        print("✅ CLEANUP COMPLETE!")
        print("="*60)
        
        if backup_path:
            print(f"\n📦 Backup saved at: {backup_path}")
            print("   You can delete this after verifying everything works")
        
        print("\n📋 Next Steps:")
        print("1. Run: python setup.py")
        print("2. Test: run_security.bat (or ./run_security.sh)")
        print("3. Delete backup folder if everything works")
        
        print("\n✨ Your security pipeline is now clean and organized!")
        
    else:
        print("\n❌ Cleanup encountered issues")
        if backup_path:
            print(f"   Backup available at: {backup_path}")
    
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n❌ Cleanup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
