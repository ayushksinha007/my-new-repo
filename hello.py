#!/usr/bin/env python3
"""
Hello World Python Script
Created via GitHub MCP Server
NEW FEATURE BRANCH - Enhanced with color output and user interaction
"""

import datetime
import random

class ColorText:
    """Class for colored terminal output."""
    COLORS = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'purple': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bold': '\033[1m',
        'end': '\033[0m'
    }
    
    @classmethod
    def colorize(cls, text, color):
        """Add color to text."""
        return f"{cls.COLORS.get(color, '')}{text}{cls.COLORS['end']}"

def get_random_greeting():
    """Return a random greeting message."""
    greetings = [
        "Hello, World! 🌍",
        "Greetings, Universe! 🚀",
        "Hey there, Developer! 👨‍💻",
        "Welcome, Coder! 💻",
        "Salutations, Human! 🤖",
        "Good day, Programmer! ⌨️"
    ]
    return random.choice(greetings)

def display_banner():
    """Display a colorful banner."""
    banner = """
    ╔══════════════════════════════════════╗
    ║        🎉 NEW FEATURE BRANCH 🎉       ║
    ║     Enhanced Hello World Script      ║
    ╚══════════════════════════════════════╝
    """
    print(ColorText.colorize(banner, 'cyan'))

def get_system_info():
    """Get current system information."""
    now = datetime.datetime.now()
    return {
        'current_time': now.strftime("%H:%M:%S"),
        'current_date': now.strftime("%B %d, %Y"),
        'day_of_week': now.strftime("%A"),
        'branch': 'new-feature'
    }

def interactive_mode():
    """Run interactive mode with user input."""
    print(ColorText.colorize("\n🤖 Interactive Mode Activated!", 'green'))
    
    try:
        name = input(ColorText.colorize("What's your name? ", 'yellow'))
        if name.strip():
            favorite_color = input(ColorText.colorize(f"Hi {name}! What's your favorite color? ", 'yellow'))
            print(ColorText.colorize(f"Nice to meet you, {name}! {favorite_color} is a great color! 🎨", 'purple'))
        else:
            print(ColorText.colorize("Hello, mysterious stranger! 🕵️", 'blue'))
            
        # Ask if they want to see more info
        show_info = input(ColorText.colorize("Would you like to see system info? (y/n): ", 'cyan'))
        if show_info.lower() in ['y', 'yes']:
            info = get_system_info()
            print(ColorText.colorize(f"\n📊 System Information:", 'bold'))
            print(f"⏰ Current Time: {info['current_time']}")
            print(f"📅 Date: {info['current_date']}")
            print(f"📆 Day: {info['day_of_week']}")
            print(f"🌿 Git Branch: {info['branch']}")
            
    except KeyboardInterrupt:
        print(ColorText.colorize("\n\n👋 Goodbye! Thanks for trying the new features!", 'red'))

def main():
    """Main function with enhanced features."""
    display_banner()
    
    # Random greeting
    greeting = get_random_greeting()
    print(ColorText.colorize(greeting, 'green'))
    
    # Repository info
    print(ColorText.colorize("This file was created using the GitHub MCP server", 'blue'))
    print(ColorText.colorize("Repository: ayushksinha007/my-new-repo", 'purple'))
    
    # Current date (dynamic)
    current_date = datetime.datetime.now().strftime("%B %d, %Y")
    print(ColorText.colorize(f"Updated on: {current_date}", 'cyan'))
    
    # New features indicator
    print(ColorText.colorize("\n✨ NEW FEATURES:", 'yellow'))
    print("• 🎨 Colorful terminal output")
    print("• 🎲 Random greetings")
    print("• 🤝 Interactive user experience")
    print("• 📊 Dynamic system information")
    print("• 🎭 Enhanced visual design")
    
    # Interactive mode
    interactive_mode()

if __name__ == "__main__":
    main()