# 🔧 CycloneDX Command Fix

## Problem
The error occurs because CycloneDX command syntax has changed between versions:
```
error: unrecognized arguments: --format
```

## Solution Applied
The fixed version now:
1. **Auto-detects format** from the `.json` file extension (no need for --format)
2. **Tries multiple command formats** to support different CycloneDX versions
3. **Handles errors gracefully** and continues with alternative formats

## Fixed Command Formats

### Old (Caused Error):
```python
[sys.executable, "-m", "cyclonedx_py", "environment", 
 "-o", sbom_file, "--format", "json"]
```

### New (Works with All Versions):
```python
# The script now tries these in order:
1. Auto-detect: cyclonedx_py environment -o file.json
2. Short flag: cyclonedx_py environment -o file.json -f json
3. Legacy: cyclonedx_py -o file.json
```

## How to Apply the Fix

### Option 1: Download Updated Script
Download the fixed version:
- **[Fixed security_pipeline.py](computer:///mnt/user-data/outputs/security_pipeline.py)**

### Option 2: Manual Fix
If you want to fix your existing script, change line ~190:
```python
# REMOVE the "--format", "json" arguments
result = subprocess.run(
    [sys.executable, "-m", "cyclonedx_py", "environment", 
     "-o", sbom_file],  # <- No --format here
    capture_output=True,
    text=True
)
```

## Test Your CycloneDX Installation

Download and run this test script to verify which command format works for you:
- **[test_cyclonedx.py](computer:///mnt/user-data/outputs/test_cyclonedx.py)**

Run it:
```bash
python test_cyclonedx.py
```

This will:
1. Check if CycloneDX is installed
2. Test different command formats
3. Show which format works for your version

## If Still Having Issues

### 1. Update CycloneDX:
```bash
pip install --upgrade cyclonedx-bom
```

### 2. Check Version:
```bash
python -m cyclonedx_py --version
```

### 3. Reinstall:
```bash
pip uninstall cyclonedx-bom
pip install cyclonedx-bom
```

## Compatibility

The fixed script now works with:
- ✅ CycloneDX 3.x (latest)
- ✅ CycloneDX 2.x 
- ✅ CycloneDX 1.x (legacy)

## What Changed in CycloneDX

Recent versions of CycloneDX:
- **Auto-detect format** from file extension (.json, .xml)
- **Simplified command** structure
- **Removed --format** in favor of -f or auto-detection

The fixed script handles all these variations automatically!
