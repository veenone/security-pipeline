# Security Pipeline Project - Claude Context

## Project Overview
A comprehensive Python security analysis pipeline that integrates SBOM generation, vulnerability scanning, and Dependency Track for continuous security monitoring of Python projects.

## Current State
✅ **Fully functional security pipeline with:**
- Interactive menu system
- SBOM generation using CycloneDX
- Trivy vulnerability scanning
- Dependency Track integration
- Policy management
- HTML report generation
- Automated and manual modes

## Core Files Structure
```
C:\project\obtana\
├── setup.py                 # One-time setup script
├── config.json             # Configuration (auto-created)
├── run_security.bat        # Windows launcher (auto-created)
├── run_analysis.bat        # Windows auto-run (auto-created)
├── security\
│   ├── security_pipeline.py   # Main orchestrator (32KB)
│   └── dt_helper.py           # DT API utilities (16KB)
├── sbom_output\            # Generated SBOMs (auto-created)
└── security_reports\       # Analysis reports (auto-created)
```

## Configuration
Default `config.json`:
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

## Key Components

### 1. security_pipeline.py
Main orchestrator with SecurityPipeline class featuring:
- Menu system with 9 options
- Complete analysis workflow
- SBOM generation/enhancement
- Trivy integration
- DT upload and monitoring
- Policy setup
- Report generation
- Configuration management

### 2. dt_helper.py
DependencyTrackClient class with methods:
- `upload_sbom()` - Upload SBOM to DT
- `get_project()` - Fetch project details
- `get_vulnerabilities()` - Get vulnerability list
- `get_policy_violations()` - Check policy violations
- `create_policy()` - Create security policies
- `wait_for_analysis()` - Monitor analysis completion
- `generate_vulnerability_report()` - Create comprehensive reports

### 3. setup.py
Automated setup that:
- Checks Python version (3.7+)
- Installs packages (cyclonedx-bom, requests)
- Creates directory structure
- Configures Dependency Track connection
- Creates batch/shell scripts
- Tests connectivity

## Recent Fixes Applied

### Unicode Encoding Fix
All file operations now use UTF-8 encoding:
```python
with open(file, 'w', encoding='utf-8') as f:
```
This fixes Windows cp1252 encoding errors with emojis/special characters.

### CycloneDX Command Fix
Removed problematic `--format` argument. Now uses:
```python
[sys.executable, "-m", "cyclonedx_py", "environment", "-o", sbom_file]
```
CycloneDX auto-detects JSON format from .json extension.

## Dependencies
Required Python packages:
- `cyclonedx-bom` - SBOM generation
- `requests` - API communication

Optional tools:
- `trivy` - Enhanced vulnerability scanning

## Usage

### Quick Start
```bash
# Setup (one-time)
python setup.py

# Daily use - Interactive
python security\security_pipeline.py

# Daily use - Automatic
python security\security_pipeline.py --auto

# Windows shortcuts
run_security.bat  # Interactive
run_analysis.bat  # Automatic
```

### Command Line Options
```bash
python security_pipeline.py [OPTIONS]
  --config CONFIG_FILE       # Use custom config
  --auto                     # Run complete analysis
  --project-name NAME        # Override project name
  --project-version VERSION  # Override version
  --dt-url URL              # Override DT URL
  --dt-api-key KEY          # Override API key
```

## Menu Options
1. **Run Complete Analysis** - Full pipeline execution
2. **Generate SBOM Only** - Create Software Bill of Materials
3. **Run Trivy Scan Only** - Vulnerability scanning
4. **Upload SBOM to DT** - Upload existing SBOM
5. **Check Analysis Results** - View current status
6. **Setup Policies** - Create security policies
7. **Run Test** - Test with known vulnerabilities
8. **Configure Settings** - Update configuration
9. **View User Guide** - Display help
0. **Exit**

## Workflow
```
[Activate venv] → [Generate SBOM] → [Run Trivy Scan]
                         ↓
                  [Upload to DT]
                         ↓
               [DT Analysis & Policies]
                         ↓
                   [View Results]
                         ↓
                 [Generate Reports]
```

## Dependency Track Setup

### Required API Permissions
- BOM_UPLOAD
- PROJECT_CREATION_UPLOAD
- VIEW_PORTFOLIO
- VULNERABILITY_ANALYSIS
- POLICY_MANAGEMENT

### Required Analyzers (Enable in DT)
- Internal Analyzer
- OSS Index Analyzer
- CPE Analyzer
- Known Exploited Vulnerabilities

### NVD Database
Must be initialized in DT:
Administration → Data Sources → National Vulnerability Database → Mirror Now

## Default Security Policies
Created automatically by the pipeline:
1. **No Critical Vulnerabilities** - FAIL on CRITICAL
2. **Limit High Vulnerabilities** - WARN on HIGH
3. **No GPL Licenses** - WARN on GPL-2.0/3.0
4. **Components Must Have License** - INFO on UNRESOLVED
5. **No High CVSS Scores** - FAIL on CVSS > 7.0

## Output Files

### SBOM Output
Location: `sbom_output/`
- `sbom_YYYYMMDD_HHMMSS.json` - CycloneDX format
- Enhanced with metadata and CPE data

### Security Reports
Location: `security_reports/`
- `security_report_*.html` - HTML summary reports
- `trivy_report_*.json` - Trivy scan results

## Troubleshooting

### No Vulnerabilities Showing
- Check NVD database is populated (takes 15-30 min first sync)
- Verify analyzers are enabled in DT
- Re-upload SBOM after enabling analyzers

### Upload Fails (401/403)
- Verify API key is correct
- Check API key has required permissions
- Generate new API key if needed

### CycloneDX Fails
- Ensure virtual environment is activated
- Update: `pip install --upgrade cyclonedx-bom`
- Check Python version (3.7+ required)

### Unicode Errors
- Fixed in current version - all files use UTF-8 encoding
- If persists, ensure using latest security_pipeline.py

## Testing
Test mode creates SBOM with known vulnerable components:
- requests 2.3.0
- django 2.2.0
- flask 0.12.0

## Future Enhancements
Potential improvements to consider:
- [ ] Email notifications for critical vulnerabilities
- [ ] Slack/Teams integration
- [ ] CI/CD pipeline integration (Jenkins, GitLab CI)
- [ ] Automatic dependency updates via PR
- [ ] Vulnerability trend graphs
- [ ] Compliance reporting (SOC2, ISO27001)
- [ ] Multi-project dashboard
- [ ] Container scanning support
- [ ] License compliance automation
- [ ] SARIF format export

## Support Files
Additional documentation available:
- `USER_GUIDE.md` - Complete user manual
- `README.md` - Quick overview
- `QUICK_REFERENCE.md` - Command cheat sheet
- `CLEANUP_GUIDE.md` - Migration from old scripts

## Known Working Environment
- Windows 10/11
- Python 3.8.10 (32-bit and 64-bit)
- Virtual environment (venv)
- Dependency Track 4.x
- CycloneDX 3.x/4.x

## Project Status
**Production Ready** - v1.0
- All core features implemented
- Error handling in place
- Documentation complete
- Tested with real projects

## Contact/Source
Project: Obtana Security Pipeline
Purpose: Automated security analysis for Python projects
Target Users: Development teams needing continuous security monitoring

## Quick Commands for Claude Code

### To generate SBOM only:
```python
from security.security_pipeline import SecurityPipeline
pipeline = SecurityPipeline()
pipeline.generate_sbom()
```

### To run complete analysis:
```python
pipeline = SecurityPipeline()
pipeline.run_complete_analysis()
```

### To check for vulnerabilities:
```python
from security.dt_helper import DependencyTrackClient
client = DependencyTrackClient(dt_url, api_key)
vulns = client.get_vulnerabilities(project_uuid)
```

## Notes for Resuming Development
- Main logic is in `SecurityPipeline` class
- All DT API calls go through `DependencyTrackClient`
- Config is loaded/saved automatically
- Error handling uses try/except with user-friendly messages
- Unicode support via UTF-8 encoding throughout
- CycloneDX uses simple command without format flag
- Virtual environment detection is automatic

## Last Updated
2024-10-15 - Fixed Unicode and CycloneDX issues
