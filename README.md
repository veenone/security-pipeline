# Security Pipeline - Consolidated Solution

## 📦 Final Package Contents

This is the **complete, consolidated security pipeline solution** for your Python project. All duplicate and unnecessary scripts have been removed, keeping only the most comprehensive versions.

## ✅ Essential Files to Keep

### Core Scripts (Place in your project root):
1. **`setup.py`** - One-time setup script
2. **`security_pipeline.py`** - Main orchestrator with user-friendly menu
3. **`dt_helper.py`** - Dependency Track API utilities
4. **`USER_GUIDE.md`** - Complete documentation

### Generated Files (Created automatically):
- `config.json` - Your configuration (created by setup)
- `run_security.bat/.sh` - Quick-launch scripts
- `run_analysis.bat/.sh` - Auto-analysis scripts
- `security/` folder - Working directory
- `sbom_output/` folder - Generated SBOMs
- `security_reports/` folder - Analysis reports

## 🚀 Quick Start (3 Steps)

### Step 1: Initial Setup (One-time only)
```bash
# Navigate to your project
cd C:\project\obtana

# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Run setup
python setup.py
```

### Step 2: Configure Dependency Track
- Follow prompts in setup to add your API key
- Enable analyzers in DT UI (see USER_GUIDE.md)

### Step 3: Run Security Analysis
```bash
# Windows
run_security.bat  # Interactive menu
# OR
run_analysis.bat  # Automatic analysis

# Linux/Mac
./run_security.sh  # Interactive menu
# OR
./run_analysis.sh  # Automatic analysis
```

## 📋 What Each File Does

| File | Purpose | When to Use |
|------|---------|-------------|
| **setup.py** | Initial configuration | Once, when setting up |
| **security_pipeline.py** | Main program with menu | Daily/regular scans |
| **dt_helper.py** | API functions | Used by main script |
| **USER_GUIDE.md** | Documentation | Reference when needed |

## 🔄 Daily Usage

After setup, you only need **one command**:

```bash
# Interactive mode (with menu)
python security_pipeline.py

# Automatic mode (no interaction)
python security_pipeline.py --auto
```

Or use the convenient batch/shell scripts:
- **Windows:** Double-click `run_security.bat`
- **Linux/Mac:** Run `./run_security.sh`

## 🎯 Features Included

✅ **SBOM Generation** - Creates Software Bill of Materials
✅ **Vulnerability Scanning** - Uses Trivy and Dependency Track
✅ **Policy Management** - Automated security policies
✅ **Dependency Graphs** - Visual dependency tracking
✅ **HTML Reports** - Professional security reports
✅ **Configuration Management** - Easy settings updates
✅ **Test Mode** - Verify with known vulnerabilities

## 📊 Output Structure

```
your-project/
├── config.json              # Your settings
├── run_security.bat/.sh     # Quick launchers
├── security/                # Scripts folder
│   ├── security_pipeline.py
│   └── dt_helper.py
├── sbom_output/            # Generated SBOMs
│   └── sbom_*.json
└── security_reports/       # Analysis reports
    ├── security_report_*.html
    └── trivy_report_*.json
```

## ⚡ Command Examples

```bash
# Run complete analysis
python security_pipeline.py --auto

# Custom project
python security_pipeline.py --auto --project-name "MyApp" --project-version "2.0"

# Different DT server
python security_pipeline.py --auto --dt-url "http://localhost:8081"

# Interactive menu
python security_pipeline.py
```

## 🔧 Troubleshooting

If something doesn't work:
1. Check `USER_GUIDE.md` Troubleshooting section
2. Verify `config.json` has correct settings
3. Ensure virtual environment is activated
4. Check Dependency Track is accessible

## 📝 Notes

- **All old scripts can be deleted** - This package has everything consolidated
- **Virtual environment recommended** - Always activate before running
- **Regular scans recommended** - Set up daily/weekly automation
- **Keep config.json safe** - Contains your API key

## ✨ Benefits of This Consolidated Solution

1. **Single entry point** - One main script with menu
2. **No duplicates** - Clean, organized code
3. **User-friendly** - Interactive menu system
4. **Fully automated** - Can run unattended
5. **Well documented** - Complete user guide included
6. **Easy setup** - Automated installation script
7. **Cross-platform** - Works on Windows/Linux/Mac

---

## Ready to Start?

1. Run `python setup.py` first
2. Then use `run_security.bat` (Windows) or `./run_security.sh` (Linux/Mac)
3. Choose option 1 for complete analysis

That's it! Your security pipeline is ready to use.

For detailed information, see `USER_GUIDE.md`
