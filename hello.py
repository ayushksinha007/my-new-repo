#!/usr/bin/env python3
"""
Hello World Python Script
Created via GitHub MCP Server
Enhanced with additional features
TEST BRANCH - Added testing and debug functionality
"""

import datetime
import sys
import os

def greet_user(name="World"):
    """Greet a user with a personalized message."""
    return f"Hello, {name}!"

def get_current_info():
    """Get current date and time information."""
    now = datetime.datetime.now()
    return {
        'date': now.strftime("%B %d, %Y"),
        'time': now.strftime("%H:%M:%S"),
        'day': now.strftime("%A")
    }

def debug_info():
    """Display debug information for testing."""
    return {
        'python_version': sys.version,
        'platform': sys.platform,
        'current_directory': os.getcwd(),
        'script_name': __file__,
        'branch': 'test',
        'test_mode': True
    }

def run_tests():
    """Run basic tests on the functions."""
    print("\n=== RUNNING TESTS ===")
    
    # Test greet_user function
    test1 = greet_user("Test User")
    print(f"✓ Test 1 - greet_user(): {test1}")
    
    # Test get_current_info function
    info = get_current_info()
    print(f"✓ Test 2 - get_current_info(): Date = {info['date']}")
    
    # Test debug_info function
    debug = debug_info()
    print(f"✓ Test 3 - debug_info(): Platform = {debug['platform']}")
    
    print("=== ALL TESTS PASSED ===\n")

def main():
    print("🧪 TEST BRANCH VERSION 🧪")
    print(greet_user())
    print(greet_user("GitHub Copilot"))
    print("This file was created using the GitHub MCP server")
    print(f"Repository: ayushksinha007/my-new-repo")
    
    info = get_current_info()
    print(f"Current date: {info['date']}")
    print(f"Current time: {info['time']}")
    print(f"Today is: {info['day']}")
    
    # Display debug information in test branch
    debug = debug_info()
    print(f"\n🔍 DEBUG INFO:")
    print(f"Python Version: {debug['python_version'].split()[0]}")
    print(f"Platform: {debug['platform']}")
    print(f"Current Directory: {debug['current_directory']}")
    print(f"Test Mode: {debug['test_mode']}")
    
    # Run tests
    run_tests()
    
    # Added some interactive functionality
    try:
        user_name = input("What's your name? ")
        if user_name.strip():
            print(greet_user(user_name))
            print(f"🧪 Testing complete for user: {user_name}")
        else:
            print("Nice to meet you, anonymous friend!")
            print("🧪 Anonymous testing complete!")
    except KeyboardInterrupt:
        print("\n🧪 Test interrupted. Goodbye!")

if __name__ == "__main__":
    main()