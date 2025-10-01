# Image Processing Tool

A comprehensive image processing application available in both GUI (Tkinter) and Web (Flask) versions for professional photography workflows.

## Features

### 🖼️ Batch Image Processing
- Select multiple images at once for batch processing
- Support for common image formats (JPEG, PNG, BMP, TIFF, GIF)
- Progress tracking during processing
- Clear selection and statistics display

### 🏷️ Custom Watermarking
- Add custom text watermarks to images
- Configurable font size (12-200px)
- Color picker for watermark text
- 9 position options (corners, centers, edges)
- Adjustable opacity (50-255)
- Live preview functionality

### 📏 Image Resizing
- Preset size options (800x600, 1024x768, 1280x720, 1920x1080, 2560x1440, 3840x2160)
- Custom dimension input
- Lock aspect ratio option
- Quality control (50-100%)
- High-quality resampling

### 🖼️ Thumbnail Generation
- Automatic thumbnail creation
- Multiple size presets (100x100 to 400x400)
- Quality control for thumbnails
- Custom filename prefix
- Organized in separate subfolder

### 🎨 User Interface
- Clean, tabbed interface for better organization
- Input validation and error handling
- Real-time preview capabilities
- Progress tracking with status updates
- Settings persistence between sessions

## Installation

### Prerequisites
- Python 3.6 or higher
- Required packages (automatically installed):
  - Pillow (PIL)
  - tkinter (usually comes with Python)

### Setup
1. Clone or download the project files
2. Run the demo script:
   ```bash
   python demo.py
   ```

## Usage Guide

### 1. Batch Selection Tab
- **Select Images**: Click to choose multiple image files
- **Clear Selection**: Remove all selected images
- **Output Folder**: Choose where processed images will be saved
- **Statistics**: View count of selected images

### 2. Watermark Tab
- **Enable Watermark**: Check to activate watermarking
- **Text**: Enter your watermark text (e.g., "© 2025 Your Name")
- **Font Size**: Adjust size from 12-200 pixels
- **Color**: Click "Choose Color" to select watermark color
- **Position**: Select from 9 positioning options
- **Opacity**: Adjust transparency (50-255)
- **Preview**: Generate watermark preview

### 3. Resize Tab
- **Enable Resizing**: Check to activate resizing
- **Method**: Choose between preset sizes or custom dimensions
- **Preset Size**: Select from common resolutions
- **Custom**: Enter specific width and height
- **Lock Aspect Ratio**: Maintain original proportions
- **Quality**: Adjust output quality (50-100%)

### 4. Thumbnails Tab
- **Generate Thumbnails**: Check to create thumbnails
- **Size**: Choose thumbnail dimensions
- **Quality**: Set thumbnail quality
- **Prefix**: Set filename prefix (e.g., "thumb_")

### 5. Preview Tab
- **Generate Preview**: See how the first selected image will look
- Preview shows all enabled effects combined

### 6. Processing
- Click **Process Images** to start batch processing
- Monitor progress with the progress bar
- Processed images saved to selected output folder
- Thumbnails saved in "thumbnails" subfolder

## File Structure

After processing, your output folder will contain:
```
output_folder/
├── processed_image1.jpg
├── processed_image2.jpg
├── processed_image3.jpg
└── thumbnails/
    ├── thumb_processed_image1.jpg
    ├── thumb_processed_image2.jpg
    └── thumb_processed_image3.jpg
```

## Technical Details

### Supported Image Formats
- **Input**: JPEG, PNG, BMP, TIFF, GIF
- **Output**: Maintains original format or converts appropriately

### Image Processing Pipeline
1. Load original image
2. Convert to RGBA for processing
3. Apply resizing (if enabled)
4. Apply watermark (if enabled)
5. Convert back to appropriate format
6. Save processed image
7. Generate thumbnail (if enabled)

### Quality Settings
- **JPEG**: Uses quality parameter (50-100%)
- **PNG**: Uses optimization
- **Other formats**: Uses quality when supported

### Error Handling
- Input validation for all settings
- Graceful handling of unsupported files
- Progress tracking with error reporting
- User-friendly error messages

## Customization

### Adding New Preset Sizes
Edit the `create_resize_tab()` method and add new sizes to the preset_combo values:
```python
values=["800x600", "1024x768", "1920x1080", "YOUR_NEW_SIZE"]
```

### Modifying Watermark Positions
The tool supports 9 positions. To add more, modify the position_combo values in `create_watermark_tab()`.

### Font Customization
The tool attempts to use Arial font, falling back to default if unavailable. To use different fonts, modify the font loading in `apply_watermark()`:
```python
font = ImageFont.truetype("your_font.ttf", self.font_size.get())
```

## Troubleshooting

### Common Issues

1. **"No module named 'PIL'"**
   - Install Pillow: `pip install Pillow`

2. **Font rendering issues**
   - The tool falls back to default fonts if system fonts aren't available
   - For better fonts, ensure Arial or other TrueType fonts are installed

3. **Memory issues with large images**
   - The tool processes images efficiently, but very large batches may require more RAM
   - Process in smaller batches if needed

4. **Permission errors**
   - Ensure write permissions for the output folder
   - Run as administrator if necessary

### Performance Tips
- Use appropriate quality settings to balance file size and quality
- Enable only needed features to speed up processing
- Process very large images in smaller batches

## License

This project is provided as-is for educational and personal use. Feel free to modify and distribute according to your needs.

## Contributing

To contribute improvements:
1. Test your changes thoroughly
2. Ensure backward compatibility
3. Add appropriate error handling
4. Update documentation as needed

## Version History

- **v1.0**: Initial release with all core features
  - Batch processing
  - Watermarking with full customization
  - Resizing with presets and custom options
  - Thumbnail generation
  - Tabbed GUI interface
  - Settings persistence