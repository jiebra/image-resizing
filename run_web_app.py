"""
Web Application Launcher
Launch the Image Processing Tool as a web application
"""

import os
import sys
import webbrowser
import threading
import time

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def open_browser():
    """Open the web browser after a short delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:8080')

def main():
    print("=" * 60)
    print("Image Processing Tool - Web Application")
    print("=" * 60)
    print("Features available:")
    print("✓ Batch image selection and processing")
    print("✓ Custom watermark with font and position options") 
    print("✓ Image resizing with presets or custom dimensions")
    print("✓ Automatic thumbnail generation")
    print("✓ Clean web interface accessible from any browser")
    print("✓ Real-time processing status updates")
    print("✓ Download processed images as ZIP file")
    print()
    print("Starting web server...")
    print("The application will open automatically in your browser.")
    print("If it doesn't open, navigate to: http://localhost:8080")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # Start browser in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Import and run the Flask app
    from app import app
    app.run(debug=False, host='127.0.0.1', port=8080)

if __name__ == "__main__":
    main()