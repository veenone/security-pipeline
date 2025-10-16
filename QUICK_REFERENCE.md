# 🎯 Security Pipeline - Quick Reference Card

## Daily Commands

### Windows
```batch
rem Interactive menu
run_security.bat

rem Automatic analysis
run_analysis.bat
```

### Linux/Mac
```bash
# Interactive menu
./run_security.sh

# Automatic analysis
./run_analysis.sh
```

### Python Direct
```bash
# Interactive menu
python security/security_pipeline.py

# Automatic analysis  
python security/security_pipeline.py --auto
```

---

## Menu Options Quick Guide

| Key | Action | Use When |
|-----|--------|----------|
| **1** | Complete Analysis | Daily/weekly security check |
| **2** | Generate SBOM | Need SBOM file only |
| **3** | Trivy Scan | Quick vulnerability scan |
| **4** | Upload SBOM | Have existing SBOM |
| **5** | Check Results | View current status |
| **6** | Setup Policies | First time/policy updates |
| **7** | Run Test | Verify setup works |
| **8** | Configure | Change settings |
| **9** | Help | Need assistance |
| **0** | Exit | Done |

---

## Essential URLs

**Dependency Track UI:**
```
http://10.88.20.80:8081
```

**View Your Project:**
```
http://10.88.20.80:8081/projects/{project-uuid}
```

---

## File Locations

| What | Where |
|------|-------|
| Config | `config.json` |
| SBOMs | `sbom_output/` |
| Reports | `security_reports/` |
| Scripts | `security/` |

---

## Common Tasks

### After Installing New Package
```bash
pip install new-package
python security/security_pipeline.py --auto
```

### Check Specific Project
```bash
python security/security_pipeline.py --auto \
  --project-name "MyProject" \
  --project-version "1.0.0"
```

### Force Fresh Analysis
1. Delete old SBOM: `del sbom_output\*.json`
2. Run: `run_analysis.bat`

---

## Troubleshooting

| Problem | Quick Fix |
|---------|-----------|
| No vulnerabilities | Wait for NVD sync (15-30 min) |
| Upload fails | Check API key permissions |
| SBOM fails | Activate venv first |
| Trivy not found | Continue without it |
| 403 errors | Need more API permissions |

---

## Status Indicators

✅ **Good Signs:**
- "Analysis complete"
- "SBOM uploaded successfully"  
- "Found X vulnerabilities"
- Risk score > 0

❌ **Issues:**
- "Connection failed"
- "401/403 errors"
- "No components found"
- Risk score = 0 (if you have dependencies)

---

## Daily Workflow

```
1. cd C:\project\obtana
2. venv\Scripts\activate
3. run_analysis.bat
4. Check security_reports\*.html
5. Review in DT UI
```

---

## API Key Permissions Needed

- ✅ BOM_UPLOAD
- ✅ PROJECT_CREATION_UPLOAD
- ✅ VIEW_PORTFOLIO
- ✅ VULNERABILITY_ANALYSIS
- ✅ POLICY_MANAGEMENT

---

## Quick Config Edit

Edit `config.json`:
```json
{
  "dt_url": "http://10.88.20.80:8081",
  "dt_api_key": "your-key-here",
  "project_name": "Obtana",
  "project_version": "2.3.0a"
}
```

---

## Report Files

**Latest HTML Report:**
```
security_reports\security_report_*.html
```

**Latest Trivy Scan:**
```
security_reports\trivy_report_*.json
```

**Latest SBOM:**
```
sbom_output\sbom_*.json
```

---

## Keyboard Shortcuts (Menu)

- `1` + Enter = Run full analysis
- `5` + Enter = Quick status check
- `0` + Enter = Exit

---

*Keep this card handy for quick reference!*
