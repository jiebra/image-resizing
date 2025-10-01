"""
Demo script for the Image Processing Tool
This script demonstrates how to use the Image Processing Tool
"""

import os
import sys

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import and run the main application
from image_processing_tool import main

if __name__ == "__main__":
    print("Starting Image Processing Tool...")
    print("Features available:")
    print("- Batch image selection and processing")
    print("- Custom watermark with font and position options")
    print("- Image resizing with presets or custom dimensions")
    print("- Automatic thumbnail generation")
    print("- Clean tabbed GUI interface")
    print("- Input validation and error handling")
    print("\nLaunching GUI...")
    
    main()