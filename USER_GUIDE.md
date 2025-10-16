# Security Pipeline User Guide

## 📚 Complete Guide for Dependency Track Security Analysis

### Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Usage](#usage)
5. [Features](#features)
6. [Troubleshooting](#troubleshooting)
7. [Best Practices](#best-practices)

---

## Quick Start

### 🚀 For Immediate Use (After Setup)

```bash
# Windows - Interactive Menu
run_security.bat

# Windows - Automatic Complete Analysis
run_analysis.bat

# Linux/Mac - Interactive Menu
./run_security.sh

# Linux/Mac - Automatic Complete Analysis
./run_analysis.sh
```

---

## Installation

### Prerequisites

- **Python 3.7+** installed
- **pip** package manager
- **Virtual environment** (recommended)
- **Dependency Track** server access
- **Trivy** (optional but recommended)

### Step 1: Initial Setup

1. **Navigate to your Python project directory:**
   ```bash
   cd C:\project\obtana
   ```

2. **Activate your virtual environment:**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Run the setup script:**
   ```bash
   python setup.py
   ```

The setup script will:
- Check Python version
- Install required packages (cyclonedx-bom, requests)
- Create necessary directories
- Configure Dependency Track connection
- Set up convenience scripts

### Step 2: Configure Dependency Track

#### Get API Key from Dependency Track:

1. Login to Dependency Track as admin
2. Go to **Administration** → **Access Management** → **Teams**
3. Create new team or select existing one
4. Add these permissions:
   - ✅ BOM_UPLOAD
   - ✅ PROJECT_CREATION_UPLOAD
   - ✅ VIEW_PORTFOLIO
   - ✅ VULNERABILITY_ANALYSIS
   - ✅ POLICY_MANAGEMENT (optional)
   - ✅ POLICY_VIOLATION_ANALYSIS (optional)
5. Go to **API Keys** tab → **Generate Key**
6. Copy the API key

#### Enable Analyzers in DT (CRITICAL):

1. Login to Dependency Track UI
2. Go to **Administration** → **Analyzers**
3. Enable ALL of these:
   - ✅ **Internal Analyzer** (uses NVD database)
   - ✅ **OSS Index Analyzer** (free vulnerability data)
   - ✅ **CPE Analyzer** (component matching)
   - ✅ **Known Exploited Vulnerabilities**

#### Initialize NVD Database:

1. Go to **Administration** → **Data Sources**
2. Find **National Vulnerability Database**
3. Click **Mirror Now** (first time takes 15-30 minutes)
4. Enable **Mirroring** checkbox for automatic updates

### Step 3: Install Trivy (Optional)

#### Windows:
```powershell
# Option A: Using Chocolatey
choco install trivy

# Option B: Manual download
# Download from: https://github.com/aquasecurity/trivy/releases
# Place trivy.exe in your security folder
```

#### Linux:
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install trivy

# RHEL/CentOS
sudo yum install trivy
```

#### macOS:
```bash
brew install trivy
```

---

## Configuration

### Configuration File: `config.json`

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

### Updating Configuration:

1. **Using the menu:** Run `security_pipeline.py` and choose option 8
2. **Manually:** Edit `config.json` directly
3. **Command line:** Pass parameters when running

---

## Usage

### Interactive Menu Mode

```bash
python security/security_pipeline.py
```

**Menu Options:**
1. **Run Complete Analysis** - Full pipeline execution
2. **Generate SBOM Only** - Create Software Bill of Materials
3. **Run Trivy Scan Only** - Vulnerability scanning
4. **Upload SBOM to DT** - Upload existing SBOM
5. **Check Analysis Results** - View current results
6. **Setup Policies** - Create security policies
7. **Run Test** - Test with known vulnerabilities
8. **Configure Settings** - Update configuration
9. **View User Guide** - Display help

### Command Line Mode

```bash
# Automatic complete analysis
python security/security_pipeline.py --auto

# With custom parameters
python security/security_pipeline.py --auto \
    --project-name "MyProject" \
    --project-version "2.0.0" \
    --dt-url "http://localhost:8081" \
    --dt-api-key "your-api-key"

# Using different config file
python security/security_pipeline.py --config custom_config.json
```

### Daily/Regular Scans

#### Windows Task Scheduler:

1. Create `daily_scan.bat`:
   ```batch
   @echo off
   cd C:\project\obtana
   call venv\Scripts\activate
   python security\security_pipeline.py --auto
   ```

2. Add to Task Scheduler:
   - Open Task Scheduler
   - Create Basic Task
   - Set trigger: Daily
   - Set action: Start program → `daily_scan.bat`

#### Linux/Mac Cron:

```bash
# Edit crontab
crontab -e

# Add daily scan at 2 AM
0 2 * * * cd /path/to/project && source venv/bin/activate && python security/security_pipeline.py --auto
```

---

## Features

### 1. SBOM Generation
- Uses **CycloneDX** format
- Captures all Python dependencies
- Includes transitive dependencies
- Adds CPE data for vulnerability matching

### 2. Vulnerability Scanning
- **Trivy** for local scanning
- Detects:
  - Known vulnerabilities (CVEs)
  - Exposed secrets
  - Misconfigurations
  - License issues

### 3. Dependency Track Integration
- Automatic project creation
- SBOM upload and processing
- Vulnerability analysis
- Policy evaluation
- Risk scoring

### 4. Policy Management
- Pre-defined security policies:
  - No critical vulnerabilities
  - Limit high vulnerabilities
  - License compliance
  - Component age checks
- Custom policy creation

### 5. Reporting
- HTML reports with summaries
- JSON data for automation
- Trend analysis in DT
- Exportable metrics

---

## Troubleshooting

### Common Issues and Solutions

#### No Vulnerabilities Showing in DT

**Problem:** Uploaded SBOM but no vulnerabilities appear

**Solutions:**
1. Check NVD database is populated:
   - Go to Administration → Data Sources
   - Check if NVD mirror completed
   - Wait 15-30 minutes for first sync

2. Verify analyzers are enabled:
   - Administration → Analyzers
   - Enable Internal Analyzer
   - Enable OSS Index

3. Force reanalysis:
   - Re-upload SBOM
   - Or click "Re-analyze" in project

#### Upload Fails with 401/403

**Problem:** Authentication or permission errors

**Solutions:**
1. Verify API key is correct
2. Check API key permissions:
   - BOM_UPLOAD
   - PROJECT_CREATION_UPLOAD
3. Generate new API key with full permissions

#### SBOM Generation Fails

**Problem:** CycloneDX fails to generate SBOM

**Solutions:**
1. Ensure virtual environment is activated
2. Install cyclonedx-bom: `pip install cyclonedx-bom`
3. Check all dependencies are installed

#### Trivy Not Found

**Problem:** Trivy scanner not detected

**Solutions:**
1. Install Trivy (see Installation section)
2. Place trivy.exe in security folder (Windows)
3. Continue without Trivy (less comprehensive scanning)

#### Policy Violations Not Showing

**Problem:** Policies created but no violations appear

**Solutions:**
1. Policies are evaluated automatically during analysis
2. Re-upload SBOM to trigger evaluation
3. Check if components actually violate policies

---

## Best Practices

### 1. Regular Scanning
- Run analysis daily or weekly
- Scan after dependency updates
- Monitor trends over time

### 2. Virtual Environment
- Always use venv for projects
- Activate before running analysis
- Keep dependencies isolated

### 3. Security Policies
- Start with basic policies
- Gradually increase strictness
- Customize for your needs

### 4. Vulnerability Response
- Address critical issues first
- Update vulnerable dependencies
- Document security decisions

### 5. Integration
- Add to CI/CD pipeline
- Automate daily scans
- Set up notifications

### 6. Reporting
- Review reports regularly
- Share with team/stakeholders
- Track improvement metrics

---

## Project Structure

```
your-python-project/
├── venv/                     # Virtual environment
├── requirements.txt          # Python dependencies
├── config.json              # Pipeline configuration
├── run_security.bat/sh      # Convenience scripts
├── run_analysis.bat/sh      # Auto-run scripts
│
├── security/                # Security tools
│   ├── security_pipeline.py # Main orchestrator
│   ├── dt_helper.py        # DT utility functions
│   └── trivy.exe           # Trivy scanner (Windows)
│
├── sbom_output/            # Generated SBOMs
│   ├── sbom_*.json
│   └── test_*.json
│
└── security_reports/       # Analysis reports
    ├── security_report_*.html
    ├── trivy_report_*.json
    └── pip_licenses.json
```

---

## Workflow Diagram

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

---

## Support and Resources

### Documentation
- [CycloneDX Specification](https://cyclonedx.org/)
- [Trivy Documentation](https://aquasecurity.github.io/trivy/)
- [Dependency Track Docs](https://docs.dependencytrack.org/)

### Troubleshooting Contact Points
- Check `security_reports/` for detailed logs
- Review Dependency Track UI for analysis details
- Consult this guide's Troubleshooting section

### Updates
- Keep tools updated: `pip install --upgrade cyclonedx-bom`
- Update Trivy regularly for latest vulnerability data
- Monitor Dependency Track releases

---

## Summary Checklist

### ✅ Initial Setup
- [ ] Python 3.7+ installed
- [ ] Virtual environment created and activated
- [ ] Setup script run successfully
- [ ] Configuration file created

### ✅ Dependency Track
- [ ] Server accessible
- [ ] API key generated with permissions
- [ ] Analyzers enabled
- [ ] NVD database initialized

### ✅ First Run
- [ ] SBOM generated successfully
- [ ] Upload to DT successful
- [ ] Vulnerabilities appearing
- [ ] Policies created and evaluated
- [ ] Reports generated

### ✅ Regular Use
- [ ] Daily/weekly scans scheduled
- [ ] Reports reviewed regularly
- [ ] Vulnerabilities addressed
- [ ] Dependencies kept updated

---

*Last Updated: 2024*
*Version: 1.0*
