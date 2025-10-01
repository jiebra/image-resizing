# Image Processing Tool - Web Application

A comprehensive web-based image processing tool built with Python Flask, HTML5, CSS3, and JavaScript. This tool provides professional-grade batch image processing capabilities accessible through any modern web browser.

## 🌟 Features

### 🖼️ Batch Image Processing
- **Multi-file Upload**: Drag & drop or select multiple images
- **Format Support**: JPEG, PNG, BMP, TIFF, GIF
- **Real-time Progress**: Live status updates during processing
- **Session Management**: Secure file handling with unique session IDs

### 🏷️ Advanced Watermarking
- **Custom Text**: Add personalized watermark text
- **Font Control**: Adjustable font size (12-200px)
- **Color Selection**: Full color picker for watermark text
- **Position Options**: 9 positioning choices (corners, centers, edges)
- **Opacity Control**: Adjustable transparency (50-255)
- **Live Preview**: Real-time watermark preview

### 📏 Intelligent Resizing
- **Preset Dimensions**: Common sizes from 800x600 to 4K (3840x2160)
- **Custom Dimensions**: Enter specific width and height
- **Aspect Ratio Lock**: Maintain original proportions
- **Quality Control**: Adjustable output quality (50-100%)
- **Smart Resampling**: High-quality image scaling

### 🖼️ Thumbnail Generation
- **Multiple Sizes**: From 100x100 to 400x400 pixels
- **Quality Settings**: Adjustable compression
- **Custom Prefixes**: Customize thumbnail filenames
- **Organized Output**: Separate thumbnails folder

### 🌐 Modern Web Interface
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Tabbed Navigation**: Organized settings panels
- **Bootstrap UI**: Professional, modern design
- **Real-time Feedback**: Instant validation and status updates
- **Progress Tracking**: Visual progress bars and status messages

## 🚀 Quick Start

### Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Method 1: Python Script
```bash
python run_web_app.py
```

#### Method 2: Direct Flask Run
```bash
python app.py
```

#### Method 3: Windows Batch File
Double-click `launch_web.bat`

### Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

The application will automatically open in your default browser when using `run_web_app.py`.

## 📖 User Guide

### Step-by-Step Usage

1. **📤 Upload Images**
   - Click "Choose Files" or drag & drop images
   - Supports multiple file selection
   - View uploaded file details (dimensions, size, format)

2. **⚙️ Configure Processing Settings**
   - **Watermark Tab**: Enable and customize text watermarks
   - **Resize Tab**: Set up image resizing options
   - **Thumbnails Tab**: Configure thumbnail generation

3. **🎯 Process Images**
   - Click "Process Images" to start batch processing
   - Monitor real-time progress and status
   - View processing results for each image

4. **📥 Download Results**
   - Download processed images as a ZIP file
   - Includes original processed images and thumbnails
   - Organized folder structure

5. **🧹 Clean Up**
   - Clear session to remove temporary files
   - Start fresh with new images

### Settings Guide

#### Watermark Settings
- **Text**: Your watermark text (e.g., "© 2025 Your Name")
- **Font Size**: 12-200 pixels
- **Color**: Any hex color using color picker
- **Position**: 9 options from corners to center
- **Opacity**: 50-255 (50 = very transparent, 255 = opaque)

#### Resize Settings
- **Method**: Choose preset or custom dimensions
- **Preset Sizes**: 
  - 800×600 (SVGA)
  - 1024×768 (XGA) 
  - 1280×720 (HD)
  - 1920×1080 (Full HD)
  - 2560×1440 (2K)
  - 3840×2160 (4K)
- **Custom**: Enter specific width and height
- **Lock Aspect Ratio**: Maintains original proportions
- **Quality**: 50-100% (higher = better quality, larger files)

#### Thumbnail Settings
- **Size**: 100×100 to 400×400 pixels
- **Quality**: 50-100% compression
- **Prefix**: Custom filename prefix (default: "thumb_")

## 🏗️ Technical Architecture

### Backend (Flask/Python)
```
app.py              # Main Flask application
├── Routes          # Web API endpoints
├── Image Processing # PIL/Pillow image manipulation
├── Session Management # File upload/download handling
└── Background Processing # Async image processing
```

### Frontend (HTML/CSS/JavaScript)
```
templates/index.html    # Main user interface
static/css/style.css   # Responsive styling
static/js/app.js       # Interactive functionality
```

### File Structure
```
project/
├── app.py                 # Flask web application
├── run_web_app.py        # Application launcher
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── css/
│   │   └── style.css     # Responsive styles
│   └── js/
│       └── app.js        # Frontend logic
├── uploads/              # Temporary uploaded files
├── processed/            # Processed output files
└── test_images/          # Sample test images
```

## 🔧 API Endpoints

### File Upload
```
POST /upload
- Accepts: multipart/form-data
- Returns: session_id and file information
```

### Start Processing
```
POST /process
- Accepts: JSON with session_id and settings
- Returns: processing confirmation
```

### Check Status
```
GET /status/<session_id>
- Returns: real-time processing status and progress
```

### Download Results
```
GET /download/<session_id>
- Returns: ZIP file with processed images
```

### Cleanup Session
```
POST /cleanup/<session_id>
- Removes temporary and processed files
```

## 🛡️ Security & Performance

### Security Features
- **Secure Filenames**: Sanitized file uploads
- **File Type Validation**: Only image formats allowed
- **Session Isolation**: Unique session IDs prevent file conflicts
- **Automatic Cleanup**: Temporary files automatically removed
- **File Size Limits**: 16MB maximum upload size

### Performance Optimization
- **Asynchronous Processing**: Background image processing
- **Memory Efficient**: Streaming file operations
- **Quality Control**: Optimized image compression
- **Progress Tracking**: Real-time status updates

## 🎨 Customization

### Theme Customization
Edit `static/css/style.css` to modify:
- Color schemes
- Font styles
- Layout spacing
- Animation effects

### Feature Extensions
Add new processing features by:
1. Extending image processing functions in `app.py`
2. Adding UI controls in `templates/index.html`
3. Implementing frontend logic in `static/js/app.js`

### Configuration
Modify Flask app settings in `app.py`:
- File size limits
- Upload directories
- Session timeouts
- Debug settings

## 🧪 Testing

### Run Component Tests
```bash
python test_web_app.py
```

This creates sample images and tests:
- ✅ Flask imports and dependencies
- ✅ Directory structure
- ✅ Static files existence
- ✅ Image processing functions
- ✅ Server configuration

### Manual Testing
1. Start the web application
2. Use the created test images in `test_images/` folder
3. Test all processing combinations
4. Verify download functionality

## 🔧 Troubleshooting

### Common Issues

**"Module not found" errors**
```bash
pip install -r requirements.txt
```

**Port already in use**
- Change port in `app.py`: `app.run(port=5001)`
- Or stop other applications using port 5000

**Upload fails**
- Check file permissions on `uploads/` directory
- Verify file size under 16MB limit
- Ensure file is a valid image format

**Processing stuck**
- Check browser console for JavaScript errors
- Refresh page and restart session
- Verify server logs for Python errors

### Performance Tips

**For Large Batches**
- Process in smaller groups (10-20 images)
- Use lower quality settings for faster processing
- Close other browser tabs during processing

**For Large Images**
- Enable resizing to reduce processing time
- Use JPEG format for smaller output files
- Monitor system memory usage

## 🌍 Browser Compatibility

### Supported Browsers
- ✅ Chrome 90+ (Recommended)
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

### Required Features
- File API for uploads
- Fetch API for requests
- CSS Grid and Flexbox
- ES6 JavaScript features

## 📱 Mobile Support

The web interface is fully responsive and works on:
- 📱 Smartphones (iOS/Android)
- 📟 Tablets (iPad, Android tablets)
- 💻 Desktop computers
- 🖥️ Large monitors

## 🚀 Deployment Options

### Local Development
```bash
python run_web_app.py
```

### Production Deployment
Consider using:
- **Gunicorn** for WSGI server
- **Nginx** for reverse proxy
- **Docker** for containerization
- **Cloud platforms** (Heroku, AWS, etc.)

## 📋 System Requirements

### Minimum Requirements
- **Python**: 3.6 or higher
- **RAM**: 2GB minimum
- **Storage**: 100MB for application + space for image processing
- **Network**: Local network access for web interface

### Recommended
- **Python**: 3.8+
- **RAM**: 4GB or more
- **Storage**: 1GB+ free space
- **CPU**: Multi-core for faster processing

## 📄 License

This project is provided as-is for educational and personal use. Feel free to modify and distribute according to your needs.

## 🤝 Contributing

To contribute improvements:
1. Test changes thoroughly with `test_web_app.py`
2. Ensure cross-browser compatibility
3. Update documentation as needed
4. Follow existing code style and patterns

## 📧 Support

For issues and questions:
1. Check this README for common solutions
2. Run the test script to identify problems
3. Review browser console for error messages
4. Check Flask server logs for backend errors

---

**Enjoy processing your images with this powerful web-based tool! 🎨📸**