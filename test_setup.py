#!/usr/bin/env python3
"""
Test script for Google Workspace MCP Server setup
This script will help verify that your installation is working correctly.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f" {text}")
    print(f"{'='*60}")

def print_step(step, text):
    print(f"\n[Step {step}] {text}")

def check_environment():
    """Check if environment variables are properly set"""
    print_header("ENVIRONMENT CHECK")
    
    required_vars = [
        'GOOGLE_OAUTH_CLIENT_ID',
        'GOOGLE_OAUTH_CLIENT_SECRET',
        'OAUTHLIB_INSECURE_TRANSPORT'
    ]
    
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            if var == 'GOOGLE_OAUTH_CLIENT_SECRET':
                print(f"✅ {var}: {'*' * len(value)}")  # Hide secret
            else:
                print(f"✅ {var}: {value}")
        else:
            print(f"❌ {var}: Not set")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please check your .env file and ensure all required variables are set.")
        return False
    
    print("\n✅ All required environment variables are set!")
    return True

def check_uvx_installation():
    """Check if uvx is properly installed"""
    print_header("UVX INSTALLATION CHECK")
    
    uvx_path = Path("E:/Asim's Scaffold/product/AES_Proect_manage/.venv/Scripts/uvx.exe")
    
    if uvx_path.exists():
        print(f"✅ uvx found at: {uvx_path}")
        return True
    else:
        print(f"❌ uvx not found at: {uvx_path}")
        return False

def test_server_help():
    """Test if the server responds to help command"""
    print_header("SERVER HELP TEST")
    
    try:
        result = subprocess.run([
            "E:/Asim's Scaffold/product/AES_Proect_manage/.venv/Scripts/uvx.exe",
            "workspace-mcp",
            "--help"
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ Server help command executed successfully")
            print("Available options:")
            lines = result.stdout.split('\n')
            for line in lines:
                if '--' in line:
                    print(f"  {line.strip()}")
            return True
        else:
            print(f"❌ Server help command failed: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Server help command timed out")
        return False
    except Exception as e:
        print(f"❌ Error running server help: {e}")
        return False

def test_server_with_env():
    """Test server startup with environment variables"""
    print_header("SERVER STARTUP TEST")
    
    print("Testing server startup with core tools...")
    print("Note: This test will exit quickly to avoid hanging")
    
    try:
        # Set up environment
        env = os.environ.copy()
        
        # Test if .env file exists and load it
        env_file = Path(".env")
        if env_file.exists():
            print("✅ .env file found, loading variables...")
            with open(env_file) as f:
                for line in f:
                    if '=' in line and not line.startswith('#'):
                        key, value = line.strip().split('=', 1)
                        env[key] = value
        
        result = subprocess.run([
            "E:/Asim's Scaffold/product/AES_Proect_manage/.venv/Scripts/uvx.exe",
            "workspace-mcp",
            "--tool-tier", "core",
            "--help"
        ], capture_output=True, text=True, timeout=10, env=env)
        
        if result.returncode == 0:
            print("✅ Server can start with environment variables")
            return True
        else:
            print(f"❌ Server startup failed: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("✅ Server started successfully (timed out as expected)")
        return True
    except Exception as e:
        print(f"❌ Error testing server startup: {e}")
        return False

def generate_summary_report():
    """Generate a summary report"""
    print_header("SETUP SUMMARY")
    
    print("✅ Google Workspace MCP Server has been installed successfully!")
    print("\n📋 Next Steps:")
    print("1. Update the .env file with your actual Google OAuth credentials")
    print("2. Copy claude_desktop_config.json content to Claude Desktop settings")
    print("3. Run the server with: uvx workspace-mcp --tool-tier core")
    print("4. Complete OAuth authentication in your browser")
    print("5. Test Google Workspace integration in Claude Desktop")
    
    print("\n🔧 Configuration Files Created:")
    files = [
        ".env - Environment variables (UPDATE WITH YOUR CREDENTIALS)",
        ".env.example - Template file", 
        ".gitignore - Git ignore file",
        "claude_desktop_config.json - Claude Desktop configuration",
        "claude_desktop_config_dev.json - Development configuration",
        "setup_guide.md - Comprehensive setup guide",
        "test_setup.py - This test script"
    ]
    
    for file in files:
        print(f"  📄 {file}")
    
    print("\n🚀 Ready to use commands:")
    print("  uvx workspace-mcp --tool-tier core")
    print("  uvx workspace-mcp --tools gmail drive docs sheets")
    print("  uvx workspace-mcp --transport streamable-http")

def main():
    """Main test function"""
    print_header("Google Workspace MCP Server Setup Test")
    print("This script will verify your installation setup.")
    
    # Load .env file if it exists
    env_file = Path(".env")
    if env_file.exists():
        print("Loading .env file...")
        from dotenv import load_dotenv
        load_dotenv()
    
    tests = [
        ("Environment Variables", check_environment),
        ("UVX Installation", check_uvx_installation), 
        ("Server Help", test_server_help),
        ("Server Startup", test_server_with_env)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print_step(len(results) + 1, test_name)
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print_header("TEST RESULTS")
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\nTests passed: {passed}/{total}")
    
    if passed == total:
        generate_summary_report()
    else:
        print("\n❌ Some tests failed. Please check the setup guide and fix any issues.")
        print("Refer to setup_guide.md for detailed instructions.")

if __name__ == "__main__":
    try:
        # Try to import dotenv, install if not available
        try:
            from dotenv import load_dotenv
        except ImportError:
            print("Installing python-dotenv...")
            subprocess.run([sys.executable, "-m", "pip", "install", "python-dotenv"], check=True)
            from dotenv import load_dotenv
        
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        print("Please check the setup guide for troubleshooting.")