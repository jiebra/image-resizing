"""
Image Processing Tool - Version Comparison and Launcher
Choose between GUI (Tkinter) and Web Application versions
"""

import os
import sys

def show_comparison():
    """Display comparison between GUI and Web versions"""
    print("=" * 70)
    print("IMAGE PROCESSING TOOL - VERSION COMPARISON")
    print("=" * 70)
    
    comparison_data = [
        ("Feature", "GUI Version (Tkinter)", "Web Version (Flask)"),
        ("-" * 20, "-" * 25, "-" * 25),
        ("Interface", "Desktop application", "Web browser interface"),
        ("Accessibility", "Local machine only", "Any device with browser"),
        ("Installation", "Python + Tkinter", "Python + Flask"),
        ("Platform", "Windows/Mac/Linux", "Cross-platform web"),
        ("File Upload", "File dialog", "Drag & drop / file picker"),
        ("Processing", "Real-time preview", "Background processing"),
        ("Status Updates", "Progress bar", "Real-time web updates"), 
        ("Output", "Local folder", "ZIP download"),
        ("Session Management", "Single session", "Multiple sessions"),
        ("Deployment", "Local executable", "Web server"),
        ("Mobile Support", "No", "Yes (responsive)"),
        ("Remote Access", "No", "Yes (network access)"),
        ("Concurrent Users", "One user", "Multiple users"),
        ("File Sharing", "Manual", "Download links"),
    ]
    
    # Print table
    for row in comparison_data:
        print(f"{row[0]:<20} | {row[1]:<25} | {row[2]:<25}")
    
    print("=" * 70)
    
    print("\n📋 FEATURE PARITY:")
    shared_features = [
        "✓ Batch image processing",
        "✓ Custom watermarking with full control",
        "✓ Image resizing (presets + custom)",
        "✓ Automatic thumbnail generation", 
        "✓ Multiple image format support",
        "✓ Quality control settings",
        "✓ Progress tracking",
        "✓ Error handling and validation",
        "✓ Settings persistence"
    ]
    
    for feature in shared_features:
        print(f"  {feature}")
    
    print("\n🎯 UNIQUE ADVANTAGES:")
    
    print("\n  GUI Version:")
    gui_advantages = [
        "• Instant local preview",
        "• No network requirements", 
        "• Familiar desktop interface",
        "• Direct file system access",
        "• Lower latency processing"
    ]
    
    for advantage in gui_advantages:
        print(f"    {advantage}")
    
    print("\n  Web Version:")
    web_advantages = [
        "• Access from any device/browser",
        "• Mobile and tablet support", 
        "• Multiple concurrent users",
        "• Easy sharing and deployment",
        "• Modern responsive design",
        "• Network-based file sharing",
        "• Session management",
        "• Cloud deployment ready"
    ]
    
    for advantage in web_advantages:
        print(f"    {advantage}")

def launch_gui():
    """Launch the GUI version"""
    print("\n🖥️  Launching GUI Version...")
    print("Starting Tkinter-based desktop application...")
    
    try:
        import tkinter
        os.system('C:/Python312/python.exe image_processing_tool.py')
    except ImportError:
        print("❌ Tkinter not available. Please install or use web version.")
    except Exception as e:
        print(f"❌ Failed to launch GUI: {e}")

def launch_web():
    """Launch the web version"""
    print("\n🌐 Launching Web Version...")
    print("Starting Flask web application...")
    print("The application will open in your web browser at http://localhost:5000")
    
    try:
        os.system('C:/Python312/python.exe run_web_app.py')
    except Exception as e:
        print(f"❌ Failed to launch web app: {e}")

def main():
    """Main launcher menu"""
    while True:
        show_comparison()
        
        print("\n" + "=" * 70)
        print("CHOOSE VERSION TO LAUNCH:")
        print("=" * 70)
        print("1. 🖥️  GUI Version (Tkinter Desktop App)")
        print("2. 🌐 Web Version (Flask Web Application)")
        print("3. 📖 View README files")
        print("4. 🧪 Run Tests")
        print("5. ❌ Exit")
        print("=" * 70)
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            launch_gui()
            break
        elif choice == '2':
            launch_web()
            break
        elif choice == '3':
            print("\n📖 Available Documentation:")
            print("1. README.md - GUI version documentation")
            print("2. README_web.md - Web version documentation")
            
            doc_choice = input("Choose documentation (1-2): ").strip()
            if doc_choice == '1':
                if os.path.exists('README.md'):
                    print("\n" + "="*50)
                    with open('README.md', 'r', encoding='utf-8') as f:
                        print(f.read()[:2000] + "...")
                    print("="*50)
                    print("Full documentation available in README.md")
            elif doc_choice == '2':
                if os.path.exists('README_web.md'):
                    print("\n" + "="*50)
                    with open('README_web.md', 'r', encoding='utf-8') as f:
                        print(f.read()[:2000] + "...")
                    print("="*50)
                    print("Full documentation available in README_web.md")
            
            input("\nPress Enter to continue...")
            
        elif choice == '4':
            print("\n🧪 Available Tests:")
            print("1. Test GUI components")
            print("2. Test Web application")
            
            test_choice = input("Choose test (1-2): ").strip()
            if test_choice == '1':
                os.system('C:/Python312/python.exe test_components.py')
            elif test_choice == '2':
                os.system('C:/Python312/python.exe test_web_app.py')
            
            input("\nPress Enter to continue...")
            
        elif choice == '5':
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please enter 1-5.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()