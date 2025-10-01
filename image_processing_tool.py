"""
Image Processing Tool for Photography Projects
A comprehensive tool for batch image processing with watermarking, resizing, and thumbnail generation.
Features:
- Batch image selection and processing
- Custom watermark with font and position options
- Image resizing with presets and custom dimensions
- Automatic thumbnail generation
- Clean tabbed GUI interface
- Input validation and error handling
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageDraw, ImageFont, ImageTk
import os
import threading
from typing import List, Tuple, Optional
import json


class ImageProcessingTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Processing Tool")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Initialize variables
        self.selected_images = []
        self.output_folder = ""
        self.preview_image = None
        self.watermark_preview = None
        
        # Load settings
        self.settings_file = "settings.json"
        self.load_settings()
        
        # Setup GUI
        self.setup_gui()
        
    def setup_gui(self):
        """Create the main GUI interface with tabs"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Image Processing Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, pady=(0, 10))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Create tabs
        self.create_batch_tab()
        self.create_watermark_tab()
        self.create_resize_tab()
        self.create_thumbnail_tab()
        self.create_preview_tab()
        
        # Process button at the bottom
        process_frame = ttk.Frame(main_frame)
        process_frame.grid(row=2, column=0, pady=(10, 0), sticky=(tk.W, tk.E))
        
        self.progress_var = tk.StringVar(value="Ready to process images")
        self.progress_label = ttk.Label(process_frame, textvariable=self.progress_var)
        self.progress_label.grid(row=0, column=0, sticky=tk.W)
        
        self.progress_bar = ttk.Progressbar(process_frame, mode='determinate')
        self.progress_bar.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 5))
        
        self.process_button = ttk.Button(process_frame, text="Process Images", 
                                       command=self.process_images, style="Accent.TButton")
        self.process_button.grid(row=2, column=0, pady=(5, 0))
        
        process_frame.columnconfigure(0, weight=1)
        
    def create_batch_tab(self):
        """Create the batch selection tab"""
        batch_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(batch_frame, text="Batch Selection")
        
        # File selection section
        selection_frame = ttk.LabelFrame(batch_frame, text="Image Selection", padding="10")
        selection_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N), padx=(0, 5))
        
        ttk.Button(selection_frame, text="Select Images", 
                  command=self.select_images).grid(row=0, column=0, sticky=tk.W)
        
        ttk.Button(selection_frame, text="Clear Selection", 
                  command=self.clear_selection).grid(row=0, column=1, padx=(10, 0))
        
        # Selected images listbox
        list_frame = ttk.Frame(selection_frame)
        list_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        self.images_listbox = tk.Listbox(list_frame, height=8)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.images_listbox.yview)
        self.images_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.images_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Output folder section
        output_frame = ttk.LabelFrame(batch_frame, text="Output Settings", padding="10")
        output_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N), padx=(5, 0))
        
        ttk.Label(output_frame, text="Output Folder:").grid(row=0, column=0, sticky=tk.W)
        
        self.output_var = tk.StringVar()
        output_entry = ttk.Entry(output_frame, textvariable=self.output_var, width=30)
        output_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        
        ttk.Button(output_frame, text="Browse", 
                  command=self.select_output_folder).grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
        
        # Statistics
        stats_frame = ttk.LabelFrame(batch_frame, text="Statistics", padding="10")
        stats_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.stats_var = tk.StringVar(value="No images selected")
        ttk.Label(stats_frame, textvariable=self.stats_var).grid(row=0, column=0, sticky=tk.W)
        
        # Configure grid weights
        batch_frame.columnconfigure(0, weight=1)
        batch_frame.columnconfigure(1, weight=1)
        selection_frame.columnconfigure(0, weight=1)
        output_frame.columnconfigure(0, weight=1)
        stats_frame.columnconfigure(0, weight=1)
        
    def create_watermark_tab(self):
        """Create the watermark configuration tab"""
        watermark_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(watermark_frame, text="Watermark")
        
        # Enable watermark
        self.watermark_enabled = tk.BooleanVar(value=False)
        ttk.Checkbutton(watermark_frame, text="Enable Watermark", 
                       variable=self.watermark_enabled,
                       command=self.toggle_watermark).grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        # Watermark settings frame
        self.watermark_settings_frame = ttk.LabelFrame(watermark_frame, text="Watermark Settings", padding="10")
        self.watermark_settings_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Watermark text
        ttk.Label(self.watermark_settings_frame, text="Text:").grid(row=0, column=0, sticky=tk.W)
        self.watermark_text = tk.StringVar(value="© 2025 Your Name")
        ttk.Entry(self.watermark_settings_frame, textvariable=self.watermark_text, 
                 width=30).grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), padx=(5, 0))
        
        # Font settings
        ttk.Label(self.watermark_settings_frame, text="Font Size:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        self.font_size = tk.IntVar(value=36)
        font_size_spin = ttk.Spinbox(self.watermark_settings_frame, from_=12, to=200, 
                                    textvariable=self.font_size, width=10)
        font_size_spin.grid(row=1, column=1, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        
        # Font color
        ttk.Label(self.watermark_settings_frame, text="Color:").grid(row=1, column=2, sticky=tk.W, padx=(20, 0), pady=(10, 0))
        self.font_color = "#FFFFFF"
        self.color_button = ttk.Button(self.watermark_settings_frame, text="Choose Color", 
                                      command=self.choose_color, width=12)
        self.color_button.grid(row=1, column=3, padx=(5, 0), pady=(10, 0))
        
        # Position settings
        ttk.Label(self.watermark_settings_frame, text="Position:").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        self.watermark_position = tk.StringVar(value="bottom-right")
        position_combo = ttk.Combobox(self.watermark_settings_frame, textvariable=self.watermark_position,
                                     values=["top-left", "top-center", "top-right", 
                                            "center-left", "center", "center-right",
                                            "bottom-left", "bottom-center", "bottom-right"],
                                     state="readonly", width=15)
        position_combo.grid(row=2, column=1, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        
        # Opacity
        ttk.Label(self.watermark_settings_frame, text="Opacity:").grid(row=2, column=2, sticky=tk.W, padx=(20, 0), pady=(10, 0))
        self.watermark_opacity = tk.IntVar(value=128)
        opacity_scale = ttk.Scale(self.watermark_settings_frame, from_=50, to=255, 
                                 variable=self.watermark_opacity, orient=tk.HORIZONTAL, length=100)
        opacity_scale.grid(row=2, column=3, sticky=(tk.W, tk.E), padx=(5, 0), pady=(10, 0))
        
        # Preview button
        ttk.Button(self.watermark_settings_frame, text="Preview Watermark", 
                  command=self.preview_watermark).grid(row=3, column=0, columnspan=2, pady=(10, 0))
        
        # Configure grid weights
        watermark_frame.columnconfigure(0, weight=1)
        self.watermark_settings_frame.columnconfigure(1, weight=1)
        self.watermark_settings_frame.columnconfigure(3, weight=1)
        
        # Initially disable watermark settings
        self.toggle_watermark()
        
    def create_resize_tab(self):
        """Create the resize configuration tab"""
        resize_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(resize_frame, text="Resize")
        
        # Enable resize
        self.resize_enabled = tk.BooleanVar(value=False)
        ttk.Checkbutton(resize_frame, text="Enable Resizing", 
                       variable=self.resize_enabled,
                       command=self.toggle_resize).grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        # Resize settings frame
        self.resize_settings_frame = ttk.LabelFrame(resize_frame, text="Resize Settings", padding="10")
        self.resize_settings_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Resize method
        ttk.Label(self.resize_settings_frame, text="Method:").grid(row=0, column=0, sticky=tk.W)
        self.resize_method = tk.StringVar(value="preset")
        
        method_frame = ttk.Frame(self.resize_settings_frame)
        method_frame.grid(row=0, column=1, columnspan=3, sticky=tk.W, padx=(5, 0))
        
        ttk.Radiobutton(method_frame, text="Preset", variable=self.resize_method, 
                       value="preset", command=self.toggle_resize_method).grid(row=0, column=0)
        ttk.Radiobutton(method_frame, text="Custom", variable=self.resize_method, 
                       value="custom", command=self.toggle_resize_method).grid(row=0, column=1, padx=(10, 0))
        
        # Preset sizes
        self.preset_frame = ttk.Frame(self.resize_settings_frame)
        self.preset_frame.grid(row=1, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(self.preset_frame, text="Preset Size:").grid(row=0, column=0, sticky=tk.W)
        self.preset_size = tk.StringVar(value="1920x1080")
        preset_combo = ttk.Combobox(self.preset_frame, textvariable=self.preset_size,
                                   values=["800x600", "1024x768", "1280x720", "1920x1080", 
                                          "2560x1440", "3840x2160"], state="readonly", width=15)
        preset_combo.grid(row=0, column=1, sticky=tk.W, padx=(5, 0))
        
        # Custom dimensions
        self.custom_frame = ttk.Frame(self.resize_settings_frame)
        self.custom_frame.grid(row=2, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(self.custom_frame, text="Width:").grid(row=0, column=0, sticky=tk.W)
        self.custom_width = tk.IntVar(value=1920)
        ttk.Spinbox(self.custom_frame, from_=100, to=10000, 
                   textvariable=self.custom_width, width=10).grid(row=0, column=1, padx=(5, 0))
        
        ttk.Label(self.custom_frame, text="Height:").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        self.custom_height = tk.IntVar(value=1080)
        ttk.Spinbox(self.custom_frame, from_=100, to=10000, 
                   textvariable=self.custom_height, width=10).grid(row=0, column=3, padx=(5, 0))
        
        # Lock aspect ratio
        self.lock_aspect = tk.BooleanVar(value=True)
        ttk.Checkbutton(self.resize_settings_frame, text="Lock Aspect Ratio", 
                       variable=self.lock_aspect).grid(row=3, column=0, columnspan=4, sticky=tk.W, pady=(10, 0))
        
        # Quality setting
        ttk.Label(self.resize_settings_frame, text="Quality:").grid(row=4, column=0, sticky=tk.W, pady=(10, 0))
        self.resize_quality = tk.IntVar(value=95)
        quality_scale = ttk.Scale(self.resize_settings_frame, from_=50, to=100, 
                                 variable=self.resize_quality, orient=tk.HORIZONTAL, length=200)
        quality_scale.grid(row=4, column=1, columnspan=2, sticky=(tk.W, tk.E), padx=(5, 0), pady=(10, 0))
        
        quality_label = ttk.Label(self.resize_settings_frame, text="95%")
        quality_label.grid(row=4, column=3, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        
        # Update quality label
        def update_quality_label(*args):
            quality_label.config(text=f"{self.resize_quality.get()}%")
        self.resize_quality.trace('w', update_quality_label)
        
        # Configure grid weights
        resize_frame.columnconfigure(0, weight=1)
        self.resize_settings_frame.columnconfigure(1, weight=1)
        self.resize_settings_frame.columnconfigure(2, weight=1)
        
        # Initially set method state
        self.toggle_resize_method()
        self.toggle_resize()
        
    def create_thumbnail_tab(self):
        """Create the thumbnail generation tab"""
        thumbnail_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(thumbnail_frame, text="Thumbnails")
        
        # Enable thumbnails
        self.thumbnails_enabled = tk.BooleanVar(value=False)
        ttk.Checkbutton(thumbnail_frame, text="Generate Thumbnails", 
                       variable=self.thumbnails_enabled,
                       command=self.toggle_thumbnails).grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        # Thumbnail settings frame
        self.thumbnail_settings_frame = ttk.LabelFrame(thumbnail_frame, text="Thumbnail Settings", padding="10")
        self.thumbnail_settings_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Thumbnail size
        ttk.Label(self.thumbnail_settings_frame, text="Size:").grid(row=0, column=0, sticky=tk.W)
        self.thumbnail_size = tk.StringVar(value="200x200")
        size_combo = ttk.Combobox(self.thumbnail_settings_frame, textvariable=self.thumbnail_size,
                                 values=["100x100", "150x150", "200x200", "300x300", "400x400"],
                                 state="readonly", width=15)
        size_combo.grid(row=0, column=1, sticky=tk.W, padx=(5, 0))
        
        # Thumbnail quality
        ttk.Label(self.thumbnail_settings_frame, text="Quality:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        self.thumbnail_quality = tk.IntVar(value=85)
        quality_scale = ttk.Scale(self.thumbnail_settings_frame, from_=50, to=100, 
                                 variable=self.thumbnail_quality, orient=tk.HORIZONTAL, length=200)
        quality_scale.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=(10, 0))
        
        thumb_quality_label = ttk.Label(self.thumbnail_settings_frame, text="85%")
        thumb_quality_label.grid(row=1, column=2, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        
        # Update quality label
        def update_thumb_quality_label(*args):
            thumb_quality_label.config(text=f"{self.thumbnail_quality.get()}%")
        self.thumbnail_quality.trace('w', update_thumb_quality_label)
        
        # Thumbnail prefix
        ttk.Label(self.thumbnail_settings_frame, text="Prefix:").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        self.thumbnail_prefix = tk.StringVar(value="thumb_")
        ttk.Entry(self.thumbnail_settings_frame, textvariable=self.thumbnail_prefix, 
                 width=20).grid(row=2, column=1, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        
        # Configure grid weights
        thumbnail_frame.columnconfigure(0, weight=1)
        self.thumbnail_settings_frame.columnconfigure(1, weight=1)
        
        # Initially disable thumbnail settings
        self.toggle_thumbnails()
        
    def create_preview_tab(self):
        """Create the preview tab"""
        preview_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(preview_frame, text="Preview")
        
        # Preview controls
        controls_frame = ttk.Frame(preview_frame)
        controls_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(controls_frame, text="Generate Preview", 
                  command=self.generate_preview).grid(row=0, column=0)
        
        # Preview canvas
        self.preview_canvas = tk.Canvas(preview_frame, bg="white", width=400, height=400)
        self.preview_canvas.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        controls_frame.columnconfigure(0, weight=1)
        
    def select_images(self):
        """Open file dialog to select multiple images"""
        filetypes = [
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif *.gif"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=filetypes
        )
        
        if files:
            self.selected_images = list(files)
            self.update_images_listbox()
            self.update_stats()
            
    def clear_selection(self):
        """Clear the selected images"""
        self.selected_images = []
        self.update_images_listbox()
        self.update_stats()
        
    def update_images_listbox(self):
        """Update the images listbox with selected files"""
        self.images_listbox.delete(0, tk.END)
        for image_path in self.selected_images:
            filename = os.path.basename(image_path)
            self.images_listbox.insert(tk.END, filename)
            
    def update_stats(self):
        """Update the statistics display"""
        count = len(self.selected_images)
        if count == 0:
            self.stats_var.set("No images selected")
        elif count == 1:
            self.stats_var.set("1 image selected")
        else:
            self.stats_var.set(f"{count} images selected")
            
    def select_output_folder(self):
        """Select output folder for processed images"""
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_var.set(folder)
            self.output_folder = folder
            
    def toggle_watermark(self):
        """Toggle watermark settings visibility"""
        if self.watermark_enabled.get():
            for widget in self.watermark_settings_frame.winfo_children():
                widget.configure(state="normal")
        else:
            for widget in self.watermark_settings_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox, ttk.Button, ttk.Scale)):
                    widget.configure(state="disabled")
                    
    def toggle_resize(self):
        """Toggle resize settings visibility"""
        if self.resize_enabled.get():
            for widget in self.resize_settings_frame.winfo_children():
                widget.configure(state="normal")
            # Also handle nested frames
            for frame in [self.preset_frame, self.custom_frame]:
                for widget in frame.winfo_children():
                    widget.configure(state="normal")
            self.toggle_resize_method()
        else:
            for widget in self.resize_settings_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox, ttk.Button, ttk.Scale, ttk.Radiobutton)):
                    widget.configure(state="disabled")
            # Also handle nested frames
            for frame in [self.preset_frame, self.custom_frame]:
                for widget in frame.winfo_children():
                    if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox, ttk.Button, ttk.Scale)):
                        widget.configure(state="disabled")
                        
    def toggle_resize_method(self):
        """Toggle between preset and custom resize methods"""
        if not self.resize_enabled.get():
            return
            
        if self.resize_method.get() == "preset":
            for widget in self.preset_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox)):
                    widget.configure(state="normal")
            for widget in self.custom_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox)):
                    widget.configure(state="disabled")
        else:
            for widget in self.preset_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox)):
                    widget.configure(state="disabled")
            for widget in self.custom_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox)):
                    widget.configure(state="normal")
                    
    def toggle_thumbnails(self):
        """Toggle thumbnail settings visibility"""
        if self.thumbnails_enabled.get():
            for widget in self.thumbnail_settings_frame.winfo_children():
                widget.configure(state="normal")
        else:
            for widget in self.thumbnail_settings_frame.winfo_children():
                if isinstance(widget, (ttk.Entry, ttk.Spinbox, ttk.Combobox, ttk.Button, ttk.Scale)):
                    widget.configure(state="disabled")
                    
    def choose_color(self):
        """Open color chooser dialog"""
        color = colorchooser.askcolor(initialcolor=self.font_color, title="Choose Watermark Color")
        if color[1]:  # If a color was selected
            self.font_color = color[1]
            
    def preview_watermark(self):
        """Generate a preview of the watermark"""
        if not self.selected_images:
            messagebox.showwarning("Warning", "Please select at least one image first.")
            return
            
        try:
            # Use the first selected image for preview
            img = Image.open(self.selected_images[0])
            img = img.convert("RGBA")
            
            # Resize for preview
            img.thumbnail((400, 400), Image.Resampling.LANCZOS)
            
            # Apply watermark
            watermarked = self.apply_watermark(img)
            
            # Convert to PhotoImage and display
            self.watermark_preview = ImageTk.PhotoImage(watermarked)
            
            # Switch to preview tab and show
            self.notebook.select(4)  # Preview tab index
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(200, 200, image=self.watermark_preview)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate watermark preview: {str(e)}")
            
    def generate_preview(self):
        """Generate a full preview of the first selected image with all effects"""
        if not self.selected_images:
            messagebox.showwarning("Warning", "Please select at least one image first.")
            return
            
        try:
            # Use the first selected image for preview
            img = Image.open(self.selected_images[0])
            
            # Apply all processing
            processed_img = self.process_single_image(img, preview=True)
            
            # Resize for preview display
            processed_img.thumbnail((400, 400), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage and display
            self.preview_image = ImageTk.PhotoImage(processed_img)
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(200, 200, image=self.preview_image)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate preview: {str(e)}")
            
    def apply_watermark(self, img):
        """Apply watermark to an image"""
        if not self.watermark_enabled.get():
            return img
            
        # Create a copy to work with
        watermarked = img.copy()
        
        # Create watermark overlay
        overlay = Image.new('RGBA', watermarked.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)
        
        # Try to use a better font, fall back to default if not available
        try:
            font = ImageFont.truetype("arial.ttf", self.font_size.get())
        except:
            try:
                font = ImageFont.truetype("Arial.ttf", self.font_size.get())
            except:
                font = ImageFont.load_default()
        
        # Get text size
        text = self.watermark_text.get()
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Calculate position
        margin = 20
        position = self.watermark_position.get()
        
        if position.startswith("top"):
            y = margin
        elif position.startswith("center"):
            y = (watermarked.height - text_height) // 2
        else:  # bottom
            y = watermarked.height - text_height - margin
            
        if position.endswith("left"):
            x = margin
        elif position.endswith("center"):
            x = (watermarked.width - text_width) // 2
        else:  # right
            x = watermarked.width - text_width - margin
        
        # Convert hex color to RGB with opacity
        color = self.font_color.lstrip('#')
        rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        rgba_color = rgb + (self.watermark_opacity.get(),)
        
        # Draw text
        draw.text((x, y), text, font=font, fill=rgba_color)
        
        # Composite the overlay onto the image
        watermarked = Image.alpha_composite(watermarked, overlay)
        
        return watermarked
        
    def resize_image(self, img):
        """Resize an image according to settings"""
        if not self.resize_enabled.get():
            return img
            
        if self.resize_method.get() == "preset":
            size_str = self.preset_size.get()
            width, height = map(int, size_str.split('x'))
        else:
            width = self.custom_width.get()
            height = self.custom_height.get()
            
        if self.lock_aspect.get():
            # Calculate aspect ratio preserving dimensions
            img.thumbnail((width, height), Image.Resampling.LANCZOS)
            return img
        else:
            # Resize to exact dimensions
            return img.resize((width, height), Image.Resampling.LANCZOS)
            
    def create_thumbnail(self, img, original_filename):
        """Create a thumbnail of the image"""
        if not self.thumbnails_enabled.get():
            return None
            
        # Parse thumbnail size
        size_str = self.thumbnail_size.get()
        size = tuple(map(int, size_str.split('x')))
        
        # Create thumbnail
        thumbnail = img.copy()
        thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
        
        return thumbnail
        
    def process_single_image(self, img, preview=False):
        """Process a single image with all enabled effects"""
        # Convert to RGBA for consistent processing
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
            
        # Apply resize first
        if self.resize_enabled.get():
            img = self.resize_image(img)
            
        # Apply watermark
        if self.watermark_enabled.get():
            img = self.apply_watermark(img)
            
        return img
        
    def process_images(self):
        """Process all selected images"""
        if not self.selected_images:
            messagebox.showwarning("Warning", "Please select at least one image.")
            return
            
        if not self.output_folder:
            messagebox.showwarning("Warning", "Please select an output folder.")
            return
            
        # Validate settings
        if not self.validate_settings():
            return
            
        # Create output directory if it doesn't exist
        try:
            os.makedirs(self.output_folder, exist_ok=True)
            
            # Create thumbnails subdirectory if needed
            if self.thumbnails_enabled.get():
                thumb_dir = os.path.join(self.output_folder, "thumbnails")
                os.makedirs(thumb_dir, exist_ok=True)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create output directory: {str(e)}")
            return
            
        # Disable process button during processing
        self.process_button.configure(state="disabled")
        
        # Run processing in a separate thread
        def process_thread():
            try:
                total_images = len(self.selected_images)
                self.progress_bar.configure(maximum=total_images)
                
                for i, image_path in enumerate(self.selected_images):
                    # Update progress
                    self.root.after(0, lambda i=i: self.progress_var.set(f"Processing image {i+1} of {total_images}..."))
                    self.root.after(0, lambda i=i: self.progress_bar.configure(value=i))
                    
                    try:
                        # Load and process image
                        img = Image.open(image_path)
                        processed_img = self.process_single_image(img)
                        
                        # Convert back to RGB for saving (except PNG)
                        original_filename = os.path.basename(image_path)
                        name, ext = os.path.splitext(original_filename)
                        
                        if ext.lower() != '.png':
                            processed_img = processed_img.convert('RGB')
                            
                        # Save processed image
                        output_path = os.path.join(self.output_folder, original_filename)
                        
                        # Determine quality setting
                        if self.resize_enabled.get():
                            quality = self.resize_quality.get()
                        else:
                            quality = 95
                            
                        # Save with appropriate format
                        if ext.lower() in ['.jpg', '.jpeg']:
                            processed_img.save(output_path, 'JPEG', quality=quality, optimize=True)
                        elif ext.lower() == '.png':
                            processed_img.save(output_path, 'PNG', optimize=True)
                        else:
                            processed_img.save(output_path, quality=quality, optimize=True)
                            
                        # Create thumbnail if enabled
                        if self.thumbnails_enabled.get():
                            thumbnail = self.create_thumbnail(processed_img, original_filename)
                            if thumbnail:
                                thumb_filename = f"{self.thumbnail_prefix.get()}{original_filename}"
                                thumb_path = os.path.join(self.output_folder, "thumbnails", thumb_filename)
                                
                                if ext.lower() != '.png':
                                    thumbnail = thumbnail.convert('RGB')
                                    
                                # Save thumbnail
                                thumb_quality = self.thumbnail_quality.get()
                                if ext.lower() in ['.jpg', '.jpeg']:
                                    thumbnail.save(thumb_path, 'JPEG', quality=thumb_quality, optimize=True)
                                elif ext.lower() == '.png':
                                    thumbnail.save(thumb_path, 'PNG', optimize=True)
                                else:
                                    thumbnail.save(thumb_path, quality=thumb_quality, optimize=True)
                                    
                    except Exception as e:
                        print(f"Error processing {image_path}: {str(e)}")
                        continue
                        
                # Update progress to complete
                self.root.after(0, lambda: self.progress_var.set("Processing complete!"))
                self.root.after(0, lambda: self.progress_bar.configure(value=total_images))
                
                # Show completion message
                self.root.after(0, lambda: messagebox.showinfo("Success", 
                    f"Successfully processed {total_images} images.\n"
                    f"Output saved to: {self.output_folder}"))
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Processing failed: {str(e)}"))
            finally:
                # Re-enable process button
                self.root.after(0, lambda: self.process_button.configure(state="normal"))
                self.root.after(0, lambda: self.progress_var.set("Ready to process images"))
                
        # Start processing thread
        threading.Thread(target=process_thread, daemon=True).start()
        
    def validate_settings(self):
        """Validate user input settings"""
        # Check if any processing is enabled
        if not any([self.watermark_enabled.get(), self.resize_enabled.get(), self.thumbnails_enabled.get()]):
            result = messagebox.askyesno("No Processing Enabled", 
                "No processing options are enabled. Do you want to just copy the images to the output folder?")
            if not result:
                return False
                
        # Validate watermark settings
        if self.watermark_enabled.get():
            if not self.watermark_text.get().strip():
                messagebox.showerror("Error", "Watermark text cannot be empty.")
                return False
                
        # Validate resize settings
        if self.resize_enabled.get():
            if self.resize_method.get() == "custom":
                if self.custom_width.get() <= 0 or self.custom_height.get() <= 0:
                    messagebox.showerror("Error", "Custom dimensions must be positive numbers.")
                    return False
                    
        # Validate thumbnail settings
        if self.thumbnails_enabled.get():
            if not self.thumbnail_prefix.get():
                messagebox.showerror("Error", "Thumbnail prefix cannot be empty.")
                return False
                
        return True
        
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    settings = json.load(f)
                    # Apply loaded settings to variables
                    # This would be implemented based on specific needs
        except Exception as e:
            print(f"Failed to load settings: {e}")
            
    def save_settings(self):
        """Save current settings to file"""
        try:
            settings = {
                'watermark_enabled': self.watermark_enabled.get(),
                'watermark_text': self.watermark_text.get(),
                'font_size': self.font_size.get(),
                'font_color': self.font_color,
                'watermark_position': self.watermark_position.get(),
                'watermark_opacity': self.watermark_opacity.get(),
                'resize_enabled': self.resize_enabled.get(),
                'resize_method': self.resize_method.get(),
                'preset_size': self.preset_size.get(),
                'custom_width': self.custom_width.get(),
                'custom_height': self.custom_height.get(),
                'lock_aspect': self.lock_aspect.get(),
                'resize_quality': self.resize_quality.get(),
                'thumbnails_enabled': self.thumbnails_enabled.get(),
                'thumbnail_size': self.thumbnail_size.get(),
                'thumbnail_quality': self.thumbnail_quality.get(),
                'thumbnail_prefix': self.thumbnail_prefix.get(),
                'output_folder': self.output_folder
            }
            
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f, indent=2)
                
        except Exception as e:
            print(f"Failed to save settings: {e}")
            
    def on_closing(self):
        """Handle application closing"""
        self.save_settings()
        self.root.destroy()


def main():
    """Main function to run the application"""
    root = tk.Tk()
    
    # Set theme (if available)
    try:
        root.tk.call("source", "azure.tcl")
        root.tk.call("set_theme", "light")
    except:
        pass  # Theme not available, use default
        
    app = ImageProcessingTool(root)
    
    # Handle window closing
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Start the application
    root.mainloop()


if __name__ == "__main__":
    main()