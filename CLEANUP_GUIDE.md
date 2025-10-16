# 🧹 Cleanup and Migration Guide

## Current Situation Analysis

Based on your `C:\project\obtana\security` folder, you have multiple scripts from our conversation. Here's how to consolidate everything into a clean, efficient setup.

## ✅ Scripts to KEEP (The Final 4)

Copy these 4 files to your `C:\project\obtana` directory:

| File | Purpose | Location |
|------|---------|----------|
| **setup.py** | One-time installation and configuration | Project root |
| **security_pipeline.py** | Main program with interactive menu | security/ folder |
| **dt_helper.py** | Dependency Track API utilities | security/ folder |
| **USER_GUIDE.md** | Complete documentation | Project root |

## ❌ Scripts to DELETE (Redundant/Outdated)

These scripts are now redundant as their functionality is included in the consolidated solution:

### Can Delete:
- `upload_sbom.py` - ❌ DELETE (functionality in security_pipeline.py)
- `trivy_scan.py` - ❌ DELETE (functionality in security_pipeline.py)
- `complete_pipeline.py` - ❌ DELETE (replaced by security_pipeline.py)
- `generate_enhanced_sbom.py` - ❌ DELETE (integrated in main script)
- `configure_dt_vulnerability_sources.py` - ❌ DELETE (in dt_helper.py)
- `setup_vulnerability_detection.py` - ❌ DELETE (test mode in main script)
- `setup_policies.py` - ❌ DELETE (policy management integrated)
- `check_permissions.py` - ❌ DELETE (connection test in main script)
- `generate_sbom_with_dependencies.py` - ❌ DELETE (SBOM generation integrated)
- `force_policy_evaluation.py` - ❌ DELETE (automatic in new version)
- Any other individual scripts from our conversation

## 📁 Final Folder Structure

After cleanup, your project should look like this:

```
C:\project\obtana\
│
├── venv\                    # Your virtual environment
├── requirements.txt         # Your Python dependencies
├── your_code.py            # Your application code
│
├── setup.py                # Setup script (run once)
├── config.json             # Configuration (created by setup)
├── USER_GUIDE.md           # Documentation
├── README.md               # Quick reference
│
├── run_security.bat        # Windows launcher (created by setup)
├── run_analysis.bat        # Windows auto-run (created by setup)
│
├── security\               # Security tools folder
│   ├── security_pipeline.py   # Main orchestrator
│   ├── dt_helper.py           # DT utilities
│   └── trivy.exe             # Trivy scanner (if Windows)
│
├── sbom_output\            # Generated SBOMs (created automatically)
│   └── (SBOM files will appear here)
│
└── security_reports\       # Reports (created automatically)
    └── (Report files will appear here)
```

## 🔄 Migration Steps

### Step 1: Clean Up Old Scripts
```bash
cd C:\project\obtana\security

# Delete all old individual scripts
del upload_sbom.py
del trivy_scan.py
del complete_pipeline.py
del generate_enhanced_sbom.py
# ... delete all others except the 4 essential files
```

### Step 2: Set Up New Structure
```bash
cd C:\project\obtana

# Copy the 4 essential files here
# Place setup.py in project root
# Create security folder if not exists
mkdir security

# Move main scripts to security folder
move security_pipeline.py security\
move dt_helper.py security\
```

### Step 3: Run Setup
```bash
# Activate your virtual environment first
venv\Scripts\activate

# Run the setup script
python setup.py
```

### Step 4: Update Configuration
The setup will create/update your `config.json`:
```json
{
  "dt_url": "http://10.88.20.80:8081",
  "dt_api_key": "odt_HfT3GMhI_EmU8Kk6cD7lZPsqywDO7SLzqp0QknkG4",
  "project_name": "Obtana",
  "project_version": "2.3.0a",
  "output_dir": "sbom_output",
  "reports_dir": "security_reports"
}
```

## 🎯 Why This Consolidation?

### Before (Many Scripts):
- 10+ individual scripts
- Duplicate functionality
- Confusing which to run
- Manual coordination needed
- Inconsistent configuration

### After (Consolidated):
- 1 main script with menu
- 1 helper library
- 1 setup script
- All features integrated
- Automatic coordination
- Single configuration file

## ✨ New Features in Consolidated Version

The consolidated `security_pipeline.py` includes ALL functionality:

1. **Interactive Menu** - User-friendly interface
2. **SBOM Generation** - With metadata enhancement
3. **Trivy Integration** - Full vulnerability scanning
4. **DT Upload** - Automatic project creation
5. **Policy Management** - Create and check violations
6. **Test Mode** - Verify with known vulnerabilities
7. **Report Generation** - HTML and JSON reports
8. **Configuration Management** - Easy settings update
9. **Batch Processing** - Command-line automation
10. **Error Handling** - Robust error recovery

## 🚀 Quick Test After Migration

Test that everything works:

```bash
# 1. Test connection to Dependency Track
python security\security_pipeline.py
# Choose option 5 (Check Analysis Results)

# 2. Run complete analysis
python security\security_pipeline.py --auto

# 3. Or use the batch file
run_security.bat
```

## 📋 Checklist

### Before Cleanup:
- [ ] Backup your security folder (just in case)
- [ ] Note any custom modifications you made
- [ ] Save your config.json if it exists

### During Cleanup:
- [ ] Delete all redundant scripts
- [ ] Keep only the 4 essential files
- [ ] Organize into proper folders

### After Cleanup:
- [ ] Run setup.py
- [ ] Verify config.json is correct
- [ ] Test with menu mode
- [ ] Test with auto mode
- [ ] Delete backup if everything works

## 💡 Tips

1. **Keep it Simple**: The consolidated solution has everything you need
2. **Use the Menu**: Start with interactive mode to learn features
3. **Automate Later**: Once comfortable, use `--auto` mode
4. **Regular Updates**: Run daily/weekly for best security tracking
5. **Read the Guide**: USER_GUIDE.md has all details

## 🆘 If Something Goes Wrong

1. **Scripts Not Found**: Ensure paths in config.json are correct
2. **Import Errors**: Run setup.py to install packages
3. **API Errors**: Verify your API key has correct permissions
4. **No Vulnerabilities**: Check DT analyzers are enabled

## 📝 Notes on Your Current Script

Your `upload_sbom.py` script has a small issue:
- Line 21: Uses `X-Api-Key` (should be `X-API-Key` with capital letters)
- Line 47: Uses POST (should use PUT for Dependency Track 4.x)

The new consolidated solution fixes these issues and adds much more functionality.

## ✅ Summary

**Action Required:**
1. Delete all old scripts (keep backups if desired)
2. Keep only the 4 essential files
3. Run setup.py once
4. Use run_security.bat for daily use

**Result:**
- Clean, organized project structure
- Single point of entry
- All features in one place
- Easy to use and maintain

---

*After cleanup, you'll have a professional, maintainable security pipeline that's easy to use daily!*
