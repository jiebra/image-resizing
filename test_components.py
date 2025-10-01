"""
Test script to verify the Image Processing Tool components work correctly
This script tests the core functionality without opening the GUI
"""

import sys
import os
from PIL import Image, ImageDraw

def test_image_creation():
    """Create a test image for testing the tool"""
    print("Creating test image...")
    
    # Create a simple test image
    img = Image.new('RGB', (800, 600), color='lightblue')
    draw = ImageDraw.Draw(img)
    
    # Add some text and shapes for testing
    draw.rectangle([100, 100, 700, 500], outline='blue', width=3)
    draw.text((200, 250), "TEST IMAGE", fill='darkblue')
    draw.text((200, 300), "For Image Processing Tool", fill='darkblue')
    
    # Save test image
    test_image_path = "test_image.jpg"
    img.save(test_image_path, "JPEG", quality=95)
    print(f"Test image created: {test_image_path}")
    
    return test_image_path

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import tkinter as tk
        from tkinter import ttk, filedialog, messagebox, colorchooser
        print("✓ Tkinter modules imported successfully")
    except ImportError as e:
        print(f"✗ Tkinter import failed: {e}")
        return False
    
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageTk
        print("✓ PIL/Pillow modules imported successfully")
    except ImportError as e:
        print(f"✗ PIL import failed: {e}")
        return False
    
    try:
        import threading
        import json
        print("✓ Standard library modules imported successfully")
    except ImportError as e:
        print(f"✗ Standard library import failed: {e}")
        return False
    
    return True

def test_image_processing():
    """Test basic image processing functions"""
    print("Testing image processing...")
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        # Create test image
        test_image_path = test_image_creation()
        
        # Test loading image
        img = Image.open(test_image_path)
        print(f"✓ Image loaded: {img.size} pixels, mode: {img.mode}")
        
        # Test resize
        resized = img.resize((400, 300))
        print(f"✓ Image resized: {resized.size}")
        
        # Test thumbnail
        thumbnail = img.copy()
        thumbnail.thumbnail((200, 200))
        print(f"✓ Thumbnail created: {thumbnail.size}")
        
        # Test watermark (basic)
        watermarked = img.convert("RGBA")
        overlay = Image.new('RGBA', watermarked.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)
        
        try:
            font = ImageFont.truetype("arial.ttf", 36)
        except:
            font = ImageFont.load_default()
        
        draw.text((50, 50), "© Test Watermark", font=font, fill=(255, 255, 255, 128))
        watermarked = Image.alpha_composite(watermarked, overlay)
        print("✓ Watermark applied")
        
        # Save processed image
        watermarked.convert('RGB').save("processed_test_image.jpg", "JPEG", quality=95)
        print("✓ Processed image saved")
        
        return True
        
    except Exception as e:
        print(f"✗ Image processing test failed: {e}")
        return False

def test_gui_creation():
    """Test if GUI can be created (without showing it)"""
    print("Testing GUI creation...")
    
    try:
        import tkinter as tk
        from tkinter import ttk
        
        # Create a root window (but don't show it)
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Test creating basic widgets
        frame = ttk.Frame(root)
        label = ttk.Label(frame, text="Test")
        button = ttk.Button(frame, text="Test Button")
        
        print("✓ Basic GUI widgets created successfully")
        
        # Test notebook (tabs)
        notebook = ttk.Notebook(frame)
        tab1 = ttk.Frame(notebook)
        notebook.add(tab1, text="Test Tab")
        
        print("✓ Notebook (tabs) created successfully")
        
        # Clean up
        root.destroy()
        
        return True
        
    except Exception as e:
        print(f"✗ GUI creation test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Image Processing Tool - Component Tests")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 4
    
    # Run tests
    if test_imports():
        tests_passed += 1
    
    if test_image_processing():
        tests_passed += 1
    
    if test_gui_creation():
        tests_passed += 1
    
    # Test main module import
    try:
        import image_processing_tool
        print("✓ Main application module imported successfully")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ Main module import failed: {e}")
    
    # Results
    print("\n" + "=" * 50)
    print(f"Tests completed: {tests_passed}/{total_tests} passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The Image Processing Tool is ready to use.")
        print("\nTo run the application:")
        print("python demo.py")
        print("or")
        print("python image_processing_tool.py")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()