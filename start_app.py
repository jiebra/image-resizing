"""
Simple Web App Starter
This script helps you run the Image Processing Web Application with error checking
"""

import os
import sys
import subprocess
import webbrowser
import time
import socket
from threading import Thread

def check_port(port):
    """Check if a port is available"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('127.0.0.1', port))
            return True
    except OSError:
        return False

def find_available_port(start_port=8080):
    """Find an available port starting from start_port"""
    port = start_port
    while port < start_port + 10:
        if check_port(port):
            return port
        port += 1
    return None

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = ['flask', 'PIL', 'werkzeug']
    missing = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
            else:
                __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            missing.append(package)
            print(f"✗ {package} is missing")
    
    return missing

def install_dependencies(missing_packages):
    """Install missing dependencies"""
    if not missing_packages:
        return True
        
    print(f"\nInstalling missing packages: {', '.join(missing_packages)}")
    
    # Map package names to pip install names
    pip_names = {
        'PIL': 'Pillow',
        'flask': 'Flask',
        'werkzeug': 'Werkzeug'
    }
    
    for package in missing_packages:
        pip_name = pip_names.get(package, package)
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', pip_name])
            print(f"✓ Installed {pip_name}")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {pip_name}")
            return False
    
    return True

def open_browser_delayed(url):
    """Open browser after a delay"""
    time.sleep(3)
    try:
        webbrowser.open(url)
        print(f"\n🌐 Opened browser to: {url}")
    except Exception as e:
        print(f"\n⚠️  Could not open browser automatically: {e}")
        print(f"Please manually open: {url}")

def run_app():
    """Run the Flask application"""
    print("=" * 60)
    print("🚀 Image Processing Tool - Web Application Starter")
    print("=" * 60)
    
    # Check dependencies
    print("\n📋 Checking dependencies...")
    missing = check_dependencies()
    
    if missing:
        print(f"\n⚠️  Missing packages detected: {missing}")
        choice = input("Install missing packages? (y/n): ").lower().strip()
        if choice == 'y':
            if not install_dependencies(missing):
                print("\n❌ Failed to install dependencies. Please install manually:")
                for package in missing:
                    pip_name = {'PIL': 'Pillow'}.get(package, package)
                    print(f"  pip install {pip_name}")
                return False
        else:
            print("❌ Cannot run without required packages.")
            return False
    
    # Find available port
    print("\n🔍 Finding available port...")
    port = find_available_port()
    if not port:
        print("❌ No available ports found. Try closing other applications.")
        return False
    
    print(f"✓ Using port: {port}")
    
    # Prepare environment
    os.environ['FLASK_ENV'] = 'development'
    
    # Start browser opener in background
    url = f"http://127.0.0.1:{port}"
    browser_thread = Thread(target=open_browser_delayed, args=(url,))
    browser_thread.daemon = True
    browser_thread.start()
    
    print(f"\n🌐 Starting web server on: {url}")
    print("📱 The app will work on desktop, tablet, and mobile!")
    print("\n⭐ Features available:")
    print("   • Batch image processing")
    print("   • Custom watermarking")
    print("   • Image resizing")
    print("   • Thumbnail generation")
    print("   • Download as ZIP")
    print(f"\n🔗 Manual URL: {url}")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        # Import and run Flask app
        from app import app
        app.run(debug=False, host='127.0.0.1', port=port, use_reloader=False)
        
    except ImportError as e:
        print(f"\n❌ Import error: {e}")
        print("Make sure 'app.py' exists in the current directory.")
        return False
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        return False
    
    return True

def main():
    """Main function"""
    try:
        success = run_app()
        if not success:
            print("\n❌ Failed to start the application.")
            input("Press Enter to exit...")
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()