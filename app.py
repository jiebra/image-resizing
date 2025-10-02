"""
Image Processing Web Application
A comprehensive web-based tool for batch image processing with watermarking, resizing, and thumbnail generation.
Built with Flask, HTML5, CSS3, and JavaScript.
"""

from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
from werkzeug.utils import secure_filename
from PIL import Image, ImageDraw, ImageFont
import os
import json
import uuid
import zipfile
from datetime import datetime
import threading
import time

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configuration
UPLOAD_FOLDER = 'uploads'
PROCESSED_FOLDER = 'processed'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'tif'}

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

# Global variables for processing status
processing_status = {}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_image_info(image_path):
    """Get basic information about an image"""
    try:
        with Image.open(image_path) as img:
            return {
                'width': img.width,
                'height': img.height,
                'mode': img.mode,
                'format': img.format,
                'size_mb': round(os.path.getsize(image_path) / (1024 * 1024), 2)
            }
    except Exception:
        return None

def apply_watermark(img, settings):
    """Apply watermark to an image"""
    if not settings.get('enabled', False):
        return img
    
    # Create a copy to work with
    watermarked = img.copy()
    if watermarked.mode != 'RGBA':
        watermarked = watermarked.convert('RGBA')
    
    # Create watermark overlay
    overlay = Image.new('RGBA', watermarked.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Try to use a better font, fall back to default if not available
    try:
        font_size = settings.get('font_size', 36)
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        try:
            font = ImageFont.truetype("Arial.ttf", settings.get('font_size', 36))
        except:
            font = ImageFont.load_default()
    
    # Get text and calculate size
    text = settings.get('text', '© 2025')
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Calculate position
    margin = 20
    position = settings.get('position', 'bottom-right')
    
    if position.startswith('top'):
        y = margin
    elif position.startswith('center'):
        y = (watermarked.height - text_height) // 2
    else:  # bottom
        y = watermarked.height - text_height - margin
        
    if position.endswith('left'):
        x = margin
    elif position.endswith('center'):
        x = (watermarked.width - text_width) // 2
    else:  # right
        x = watermarked.width - text_width - margin
    
    # Convert hex color to RGBA
    color = settings.get('color', '#FFFFFF')
    if color.startswith('#'):
        color = color[1:]
    rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    rgba_color = rgb + (settings.get('opacity', 128),)
    
    # Draw text
    draw.text((x, y), text, font=font, fill=rgba_color)
    
    # Composite the overlay onto the image
    watermarked = Image.alpha_composite(watermarked, overlay)
    
    return watermarked

def resize_image(img, settings):
    """Resize an image according to settings"""
    if not settings.get('enabled', False):
        return img
    
    if settings.get('method') == 'preset':
        size_str = settings.get('preset_size', '1920x1080')
        width, height = map(int, size_str.split('x'))
    else:
        width = settings.get('custom_width', 1920)
        height = settings.get('custom_height', 1080)
    
    if settings.get('lock_aspect', True):
        # Calculate aspect ratio preserving dimensions
        img.thumbnail((width, height), Image.Resampling.LANCZOS)
        return img
    else:
        # Resize to exact dimensions
        return img.resize((width, height), Image.Resampling.LANCZOS)

def create_thumbnail(img, settings):
    """Create a thumbnail of the image"""
    if not settings.get('enabled', False):
        return None
    
    # Parse thumbnail size
    size_str = settings.get('size', '200x200')
    size = tuple(map(int, size_str.split('x')))
    
    # Create thumbnail
    thumbnail = img.copy()
    thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
    
    return thumbnail

def process_single_image(image_path, output_dir, settings, session_id):
    """Process a single image with all enabled effects"""
    try:
        # Load image
        img = Image.open(image_path)
        original_mode = img.mode
        
        # Convert to RGBA for processing
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        # Apply resize first
        if settings.get('resize', {}).get('enabled', False):
            img = resize_image(img, settings['resize'])
        
        # Apply watermark
        if settings.get('watermark', {}).get('enabled', False):
            img = apply_watermark(img, settings['watermark'])
        
        # Get original filename and create output path
        original_filename = os.path.basename(image_path)
        name, ext = os.path.splitext(original_filename)
        
        # Convert back to appropriate format for saving
        if ext.lower() != '.png':
            img = img.convert('RGB')
        elif original_mode != 'RGBA':
            img = img.convert(original_mode)
        
        # Save processed image
        output_path = os.path.join(output_dir, original_filename)
        
        # Determine quality setting
        quality = settings.get('resize', {}).get('quality', 95)
        
        # Save with appropriate format
        if ext.lower() in ['.jpg', '.jpeg']:
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
        elif ext.lower() == '.png':
            img.save(output_path, 'PNG', optimize=True)
        else:
            img.save(output_path, quality=quality, optimize=True)
        
        # Create thumbnail if enabled
        thumbnail_path = None
        if settings.get('thumbnails', {}).get('enabled', False):
            thumbnail = create_thumbnail(img, settings['thumbnails'])
            if thumbnail:
                # Create thumbnails directory
                thumb_dir = os.path.join(output_dir, 'thumbnails')
                os.makedirs(thumb_dir, exist_ok=True)
                
                prefix = settings.get('thumbnails', {}).get('prefix', 'thumb_')
                thumb_filename = f"{prefix}{original_filename}"
                thumbnail_path = os.path.join(thumb_dir, thumb_filename)
                
                # Convert thumbnail format
                if ext.lower() != '.png':
                    thumbnail = thumbnail.convert('RGB')
                
                # Save thumbnail
                thumb_quality = settings.get('thumbnails', {}).get('quality', 85)
                if ext.lower() in ['.jpg', '.jpeg']:
                    thumbnail.save(thumbnail_path, 'JPEG', quality=thumb_quality, optimize=True)
                elif ext.lower() == '.png':
                    thumbnail.save(thumbnail_path, 'PNG', optimize=True)
                else:
                    thumbnail.save(thumbnail_path, quality=thumb_quality, optimize=True)
        
        return {
            'success': True,
            'output_path': output_path,
            'thumbnail_path': thumbnail_path,
            'filename': original_filename
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'filename': os.path.basename(image_path)
        }

def process_images_async(image_paths, settings, session_id):
    """Process images asynchronously"""
    global processing_status
    
    # Create session-specific output directory
    output_dir = os.path.join(PROCESSED_FOLDER, session_id)
    os.makedirs(output_dir, exist_ok=True)
    
    total_images = len(image_paths)
    processed_count = 0
    results = []
    
    # Update initial status
    processing_status[session_id] = {
        'status': 'processing',
        'progress': 0,
        'current': 0,
        'total': total_images,
        'message': 'Starting processing...',
        'results': []
    }
    
    for i, image_path in enumerate(image_paths):
        # Update status
        processing_status[session_id].update({
            'current': i + 1,
            'progress': int((i / total_images) * 100),
            'message': f'Processing image {i+1} of {total_images}...'
        })
        
        # Process the image
        result = process_single_image(image_path, output_dir, settings, session_id)
        results.append(result)
        
        if result['success']:
            processed_count += 1
        
        # Small delay to allow status updates
        time.sleep(0.1)
    
    # Create ZIP file with processed images
    zip_path = os.path.join(output_dir, 'processed_images.zip')
    with zipfile.ZipFile(zip_path, 'w') as zipf:
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                if file != 'processed_images.zip':
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, output_dir)
                    zipf.write(file_path, arcname)
    
    # Final status update
    processing_status[session_id].update({
        'status': 'completed',
        'progress': 100,
        'current': total_images,
        'message': f'Processing complete! {processed_count}/{total_images} images processed successfully.',
        'results': results,
        'zip_path': zip_path,
        'output_dir': output_dir,
        'processed_count': processed_count
    })

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file upload"""
    if 'files[]' not in request.files:
        return jsonify({'error': 'No files selected'}), 400
    
    files = request.files.getlist('files[]')
    if not files or all(f.filename == '' for f in files):
        return jsonify({'error': 'No files selected'}), 400
    
    # Create session ID
    session_id = str(uuid.uuid4())
    upload_dir = os.path.join(UPLOAD_FOLDER, session_id)
    os.makedirs(upload_dir, exist_ok=True)
    
    uploaded_files = []
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(upload_dir, filename)
            file.save(file_path)
            
            # Get image info
            img_info = get_image_info(file_path)
            if img_info:
                uploaded_files.append({
                    'filename': filename,
                    'path': file_path,
                    'info': img_info
                })
    
    if not uploaded_files:
        return jsonify({'error': 'No valid image files uploaded'}), 400
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'files': uploaded_files,
        'count': len(uploaded_files)
    })

@app.route('/process', methods=['POST'])
def process_images():
    """Start image processing"""
    data = request.get_json()
    
    if not data or 'session_id' not in data:
        return jsonify({'error': 'No session ID provided'}), 400
    
    session_id = data['session_id']
    settings = data.get('settings', {})
    
    # Get uploaded files for this session
    upload_dir = os.path.join(UPLOAD_FOLDER, session_id)
    if not os.path.exists(upload_dir):
        return jsonify({'error': 'Session not found'}), 404
    
    # Get all image files in upload directory
    image_paths = []
    for filename in os.listdir(upload_dir):
        if allowed_file(filename):
            image_paths.append(os.path.join(upload_dir, filename))
    
    if not image_paths:
        return jsonify({'error': 'No images found for processing'}), 404
    
    # Start processing in background thread
    thread = threading.Thread(
        target=process_images_async,
        args=(image_paths, settings, session_id)
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'message': 'Processing started'
    })

@app.route('/status/<session_id>')
def get_status(session_id):
    """Get processing status"""
    global processing_status
    
    if session_id not in processing_status:
        return jsonify({'error': 'Session not found'}), 404
    
    return jsonify(processing_status[session_id])

@app.route('/download/<session_id>')
def download_results(session_id):
    """Download processed images as ZIP"""
    global processing_status
    
    if session_id not in processing_status:
        return jsonify({'error': 'Session not found'}), 404
    
    status = processing_status[session_id]
    if status['status'] != 'completed':
        return jsonify({'error': 'Processing not completed'}), 400
    
    zip_path = status.get('zip_path')
    if not zip_path or not os.path.exists(zip_path):
        return jsonify({'error': 'Download file not found'}), 404
    
    return send_file(zip_path, as_attachment=True, 
                    download_name=f'processed_images_{session_id}.zip')

@app.route('/preview/<session_id>/<filename>')
def preview_image(session_id, filename):
    """Preview a processed image"""
    global processing_status
    
    if session_id not in processing_status:
        return jsonify({'error': 'Session not found'}), 404
    
    status = processing_status[session_id]
    if status['status'] != 'completed':
        return jsonify({'error': 'Processing not completed'}), 400
    
    # Find the processed image
    output_dir = status.get('output_dir')
    if not output_dir:
        return jsonify({'error': 'Output directory not found'}), 404
    
    image_path = os.path.join(output_dir, filename)
    if not os.path.exists(image_path):
        return jsonify({'error': 'Image not found'}), 404
    
    return send_file(image_path)

@app.route('/download_single/<session_id>/<filename>')
def download_single_image(session_id, filename):
    """Download a single processed image"""
    global processing_status
    
    if session_id not in processing_status:
        return jsonify({'error': 'Session not found'}), 404
    
    status = processing_status[session_id]
    if status['status'] != 'completed':
        return jsonify({'error': 'Processing not completed'}), 400
    
    # Find the processed image
    output_dir = status.get('output_dir')
    if not output_dir:
        return jsonify({'error': 'Output directory not found'}), 404
    
    image_path = os.path.join(output_dir, filename)
    if not os.path.exists(image_path):
        return jsonify({'error': 'Image not found'}), 404
    
    return send_file(image_path, as_attachment=True, download_name=filename)

@app.route('/preview')
def preview():
    """Generate preview of processing effects"""
    # This would be implemented for live preview functionality
    return jsonify({'message': 'Preview functionality'})

@app.route('/cleanup/<session_id>', methods=['POST'])
def cleanup_session(session_id):
    """Clean up session files"""
    import shutil
    
    try:
        # Remove upload directory
        upload_dir = os.path.join(UPLOAD_FOLDER, session_id)
        if os.path.exists(upload_dir):
            shutil.rmtree(upload_dir)
        
        # Remove processed directory
        processed_dir = os.path.join(PROCESSED_FOLDER, session_id)
        if os.path.exists(processed_dir):
            shutil.rmtree(processed_dir)
        
        # Remove from processing status
        global processing_status
        if session_id in processing_status:
            del processing_status[session_id]
        
        return jsonify({'success': True, 'message': 'Session cleaned up'})
    
    except Exception as e:
        return jsonify({'error': f'Cleanup failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8080)