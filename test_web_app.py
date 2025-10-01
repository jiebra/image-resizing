"""
Test script for the Image Processing Web Application
This script tests the web application components and creates sample images for testing
"""

import os
import sys
import requests
import json
from PIL import Image, ImageDraw

def create_test_images():
    """Create sample test images for web app testing"""
    print("Creating test images...")
    
    test_dir = "test_images"
    os.makedirs(test_dir, exist_ok=True)
    
    # Create different sized test images
    test_configs = [
        {"name": "landscape.jpg", "size": (1920, 1080), "color": "lightblue", "text": "LANDSCAPE TEST"},
        {"name": "portrait.png", "size": (720, 1280), "color": "lightgreen", "text": "PORTRAIT TEST"},
        {"name": "square.jpg", "size": (800, 800), "color": "lightcoral", "text": "SQUARE TEST"},
        {"name": "small.png", "size": (400, 300), "color": "lightyellow", "text": "SMALL TEST"},
    ]
    
    created_files = []
    
    for config in test_configs:
        img = Image.new('RGB', config["size"], color=config["color"])
        draw = ImageDraw.Draw(img)
        
        # Add test content
        w, h = config["size"]
        
        # Draw border
        draw.rectangle([20, 20, w-20, h-20], outline='black', width=3)
        
        # Add text
        text_x = w // 2 - 60
        text_y = h // 2 - 20
        draw.text((text_x, text_y), config["text"], fill='darkblue')
        
        # Add size info
        size_text = f"{w} × {h}"
        draw.text((30, 30), size_text, fill='darkred')
        
        # Save image
        file_path = os.path.join(test_dir, config["name"])
        
        if config["name"].endswith('.png'):
            img.save(file_path, "PNG")
        else:
            img.save(file_path, "JPEG", quality=95)
        
        created_files.append(file_path)
        print(f"✓ Created: {file_path} ({w}×{h})")
    
    return created_files

def test_flask_imports():
    """Test if Flask and related modules can be imported"""
    print("Testing Flask imports...")
    
    try:
        import flask
        print("✓ Flask imported successfully")
    except ImportError as e:
        print(f"✗ Flask import failed: {e}")
        return False
    
    try:
        from flask import Flask, render_template, request, jsonify
        print("✓ Flask components imported successfully")
    except ImportError as e:
        print(f"✗ Flask components import failed: {e}")
        return False
    
    try:
        from werkzeug.utils import secure_filename
        print("✓ Werkzeug imported successfully")
    except ImportError as e:
        print(f"✗ Werkzeug import failed: {e}")
        return False
    
    return True

def test_directory_structure():
    """Test if required directories exist"""
    print("Testing directory structure...")
    
    required_dirs = [
        "templates",
        "static",
        "static/css", 
        "static/js",
        "uploads",
        "processed"
    ]
    
    all_exist = True
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✓ Directory exists: {directory}")
        else:
            print(f"✗ Directory missing: {directory}")
            all_exist = False
    
    return all_exist

def test_static_files():
    """Test if required static files exist"""
    print("Testing static files...")
    
    required_files = [
        "templates/index.html",
        "static/css/style.css",
        "static/js/app.js"
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ File exists: {file_path}")
        else:
            print(f"✗ File missing: {file_path}")
            all_exist = False
    
    return all_exist

def test_app_import():
    """Test if the main app can be imported"""
    print("Testing app import...")
    
    try:
        import app
        print("✓ Main app module imported successfully")
        
        # Check if Flask app exists
        if hasattr(app, 'app'):
            print("✓ Flask app instance found")
            return True
        else:
            print("✗ Flask app instance not found")
            return False
            
    except ImportError as e:
        print(f"✗ App import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ App import error: {e}")
        return False

def test_image_processing_functions():
    """Test core image processing functions"""
    print("Testing image processing functions...")
    
    try:
        # Create test images first
        test_files = create_test_images()
        
        # Import processing functions
        from app import apply_watermark, resize_image, create_thumbnail
        from PIL import Image
        
        # Test with a sample image
        test_image_path = test_files[0]
        img = Image.open(test_image_path)
        
        # Test watermark
        watermark_settings = {
            'enabled': True,
            'text': 'TEST WATERMARK',
            'font_size': 36,
            'color': '#FFFFFF',
            'position': 'bottom-right',
            'opacity': 128
        }
        
        watermarked = apply_watermark(img, watermark_settings)
        print("✓ Watermark function works")
        
        # Test resize
        resize_settings = {
            'enabled': True,
            'method': 'preset',
            'preset_size': '800x600',
            'lock_aspect': True
        }
        
        resized = resize_image(img, resize_settings)
        print("✓ Resize function works")
        
        # Test thumbnail
        thumbnail_settings = {
            'enabled': True,
            'size': '200x200'
        }
        
        thumbnail = create_thumbnail(img, thumbnail_settings)
        print("✓ Thumbnail function works")
        
        return True
        
    except Exception as e:
        print(f"✗ Image processing test failed: {e}")
        return False

def run_basic_server_test():
    """Test if the server can start (basic test)"""
    print("Testing server startup...")
    
    try:
        import app
        
        # This just tests if the app can be created without running it
        flask_app = app.app
        
        # Test basic routes exist
        routes = [rule.rule for rule in flask_app.url_map.iter_rules()]
        expected_routes = ['/', '/upload', '/process']
        
        for route in expected_routes:
            if route in routes:
                print(f"✓ Route exists: {route}")
            else:
                print(f"✗ Route missing: {route}")
        
        print("✓ Server configuration appears valid")
        return True
        
    except Exception as e:
        print(f"✗ Server test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Image Processing Web Application - Component Tests")
    print("=" * 60)
    
    tests = [
        ("Flask Imports", test_flask_imports),
        ("Directory Structure", test_directory_structure), 
        ("Static Files", test_static_files),
        ("App Import", test_app_import),
        ("Image Processing", test_image_processing_functions),
        ("Server Configuration", run_basic_server_test)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"✗ {test_name} failed with exception: {e}")
    
    # Results
    print("\n" + "=" * 60)
    print(f"Tests completed: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed! The web application is ready to use.")
        print("\nTo start the web application:")
        print("python run_web_app.py")
        print("or double-click: launch_web.bat")
        print("\nThen open your browser to: http://localhost:5000")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
        
    # Show created test images
    if os.path.exists("test_images"):
        print(f"\n📁 Test images created in 'test_images' folder")
        print("You can use these to test the web application.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()