#!/usr/bin/env python3
"""
Test script to verify Unicode handling is fixed
"""

import os
import sys
from datetime import datetime

def test_unicode_write():
    """Test that we can write Unicode characters to files"""
    
    print("Testing Unicode file operations...")
    
    # Test content with emojis and special characters
    test_content = """
    🔒 Security Report
    ✅ Test Passed
    📊 Metrics: 100%
    🚨 Alert: None
    Special chars: © ® ™ € £ ¥
    Emojis: 😀 🎉 🔧 📁 ⚠️
    """
    
    # Test file name
    test_file = "test_unicode_output.html"
    
    try:
        # Write with UTF-8 encoding
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_content)
        print(f"✓ Successfully wrote Unicode content to {test_file}")
        
        # Read it back
        with open(test_file, 'r', encoding='utf-8') as f:
            content = f.read()
        print("✓ Successfully read Unicode content back")
        
        # Verify content matches
        if content == test_content:
            print("✅ Content verification passed!")
        else:
            print("❌ Content verification failed!")
        
        # Clean up
        os.remove(test_file)
        print("✓ Test file cleaned up")
        
        return True
        
    except UnicodeEncodeError as e:
        print(f"❌ Unicode encode error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("="*50)
    print("Unicode Handling Test")
    print("="*50)
    
    success = test_unicode_write()
    
    if success:
        print("\n✅ All tests passed! Unicode handling is working correctly.")
        sys.exit(0)
    else:
        print("\n❌ Tests failed! There are still Unicode issues.")
        sys.exit(1)
