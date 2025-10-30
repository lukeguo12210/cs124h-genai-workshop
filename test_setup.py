#!/usr/bin/env python3
"""
Test script to verify workshop setup.
Run this to check if everything is configured correctly.
"""

import os
import sys
from pathlib import Path

print("=" * 60)
print("CS124H Workshop Setup Verification")
print("=" * 60)

# Test 1: Check Python version
print("\n1. Checking Python version...")
if sys.version_info >= (3, 9):
    print(f"   ✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
else:
    print(f"   ❌ Python {sys.version_info.major}.{sys.version_info.minor} (need 3.9+)")
    sys.exit(1)

# Test 2: Check dependencies
print("\n2. Checking dependencies...")
try:
    import openai
    import dotenv
    import streamlit
    print("   ✅ All required packages installed")
except ImportError as e:
    print(f"   ❌ Missing package: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

# Test 3: Check .env file
print("\n3. Checking .env file...")
if Path(".env").exists():
    print("   ✅ .env file found")
else:
    print("   ❌ .env file not found")
    print("   Run: cp .env.example .env")
    sys.exit(1)

# Test 4: Load and validate config
print("\n4. Validating configuration...")
try:
    from shared.config import Config
    Config.validate()
    print(f"   ✅ API key configured")
    if Config.OPENAI_BASE_URL:
        print(f"   ✅ Custom base URL: {Config.OPENAI_BASE_URL}")
        if "chatanywhere" in Config.OPENAI_BASE_URL.lower():
            print("   💰 Using ChatAnywhere (FREE)")
    else:
        print("   ℹ️  Using OpenAI default endpoint")
    print(f"   ✅ Model: {Config.OPENAI_MODEL}")
except ValueError as e:
    print(f"   ❌ {e}")
    sys.exit(1)

# Test 5: Check sample files
print("\n5. Checking sample files...")
sample_dir = Path("sample_files")
if sample_dir.exists():
    files = list(sample_dir.rglob("*"))
    file_count = len([f for f in files if f.is_file()])
    print(f"   ✅ Sample directory found ({file_count} files)")
else:
    print("   ⚠️  Sample files directory not found")

# Test 6: Test OpenAI connection
print("\n6. Testing API connection...")
print("   (This will use 1 API request)")

try:
    from openai import OpenAI
    from dotenv import load_dotenv

    load_dotenv()

    client_kwargs = {"api_key": Config.OPENAI_API_KEY}
    if Config.OPENAI_BASE_URL:
        client_kwargs["base_url"] = Config.OPENAI_BASE_URL

    client = OpenAI(**client_kwargs)

    response = client.chat.completions.create(
        model=Config.OPENAI_MODEL,
        messages=[{"role": "user", "content": "Say 'Hello from CS124H!'"}],
        max_tokens=50
    )

    message = response.choices[0].message.content
    print(f"   ✅ API working!")
    print(f"   📝 Response: {message}")

except Exception as e:
    print(f"   ❌ API error: {e}")
    print("\n   Troubleshooting:")
    print("   - Check your API key in .env")
    print("   - Verify base URL if using ChatAnywhere")
    print("   - Check internet connection")
    sys.exit(1)

# Test 7: Test agent creation
print("\n7. Testing agent creation...")
try:
    from shared.agents.utility_agent import create_utility_agent

    agent = create_utility_agent("./sample_files")
    print(f"   ✅ Utility agent created")
    print(f"   🔧 Tools available: {len(agent.tools)}")

except Exception as e:
    print(f"   ❌ Agent creation failed: {e}")
    sys.exit(1)

# Test 8: Test tool execution (no API call)
print("\n8. Testing tool execution (no API call)...")
try:
    result = agent.list_files("./sample_files")
    if "error" not in result:
        print(f"   ✅ Tools working")
        print(f"   📁 Found {result.get('total_files', 0)} files")
    else:
        print(f"   ⚠️  Tool warning: {result.get('error')}")
except Exception as e:
    print(f"   ❌ Tool error: {e}")

# Summary
print("\n" + "=" * 60)
print("✅ Setup verification complete!")
print("=" * 60)
print("\nYou're ready to start the workshop!")
print("\nNext steps:")
print("  1. Run: jupyter notebook module1_intro.ipynb")
print("  2. Or: cd ui && streamlit run app.py")
print("\nFor help, see: README.md or QUICK_REFERENCE.md")
print()
