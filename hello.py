#!/usr/bin/env python3
"""
Hello World Python Script
Created via GitHub MCP Server
Enhanced with additional features
"""

import datetime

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

def main():
    print(greet_user())
    print(greet_user("GitHub Copilot"))
    print("This file was created using the GitHub MCP server")
    print(f"Repository: ayushksinha007/my-new-repo")
    
    info = get_current_info()
    print(f"Current date: {info['date']}")
    print(f"Current time: {info['time']}")
    print(f"Today is: {info['day']}")
    
    # Added some interactive functionality
    try:
        user_name = input("\nWhat's your name? ")
        if user_name.strip():
            print(greet_user(user_name))
        else:
            print("Nice to meet you, anonymous friend!")
    except KeyboardInterrupt:
        print("\nGoodbye!")

if __name__ == "__main__":
    main()