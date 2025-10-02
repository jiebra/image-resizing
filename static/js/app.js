// Image Processing Tool - Frontend JavaScript

class ImageProcessor {
    constructor() {
        this.sessionId = null;
        this.pollInterval = null;
        this.uploadedFiles = [];
        
        this.initializeEventListeners();
        this.updateRangeValues();
        this.toggleSettingsVisibility();
    }

    initializeEventListeners() {
        // File input and upload
        document.getElementById('fileInput').addEventListener('change', this.handleFileSelect.bind(this));
        document.getElementById('uploadBtn').addEventListener('click', this.uploadFiles.bind(this));
        
        // Process button
        document.getElementById('processBtn').addEventListener('click', this.processImages.bind(this));
        
        // Download and cleanup
        document.getElementById('downloadBtn')?.addEventListener('click', this.downloadResults.bind(this));
        document.getElementById('cleanupBtn')?.addEventListener('click', this.cleanupSession.bind(this));
        
        // Settings toggles
        document.getElementById('watermarkEnabled').addEventListener('change', this.toggleWatermarkSettings.bind(this));
        document.getElementById('resizeEnabled').addEventListener('change', this.toggleResizeSettings.bind(this));
        document.getElementById('thumbnailsEnabled').addEventListener('change', this.toggleThumbnailSettings.bind(this));
        
        // Resize method toggle
        document.querySelectorAll('input[name="resizeMethod"]').forEach(radio => {
            radio.addEventListener('change', this.toggleResizeMethod.bind(this));
        });
        
        // Range sliders
        document.getElementById('fontSize').addEventListener('input', this.updateRangeValues.bind(this));
        document.getElementById('watermarkOpacity').addEventListener('input', this.updateRangeValues.bind(this));
        document.getElementById('resizeQuality').addEventListener('input', this.updateRangeValues.bind(this));
        document.getElementById('thumbnailQuality').addEventListener('input', this.updateRangeValues.bind(this));
    }

    handleFileSelect(event) {
        const files = Array.from(event.target.files);
        const uploadBtn = document.getElementById('uploadBtn');
        
        if (files.length > 0) {
            uploadBtn.disabled = false;
            uploadBtn.innerHTML = `<i class="bi bi-cloud-upload"></i> Upload ${files.length} Image${files.length > 1 ? 's' : ''}`;
        } else {
            uploadBtn.disabled = true;
            uploadBtn.innerHTML = '<i class="bi bi-cloud-upload"></i> Upload Images';
        }
    }

    async uploadFiles() {
        const fileInput = document.getElementById('fileInput');
        const files = fileInput.files;
        
        if (files.length === 0) {
            this.showAlert('Please select at least one image file.', 'warning');
            return;
        }

        const formData = new FormData();
        for (let i = 0; i < files.length; i++) {
            formData.append('files[]', files[i]);
        }

        // Show loading state
        const uploadBtn = document.getElementById('uploadBtn');
        const originalText = uploadBtn.innerHTML;
        uploadBtn.innerHTML = '<span class="spinner"></span> Uploading...';
        uploadBtn.disabled = true;

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            const result = await response.json();

            if (result.success) {
                this.sessionId = result.session_id;
                this.uploadedFiles = result.files;
                this.displayUploadedFiles(result.files);
                this.showAlert(`Successfully uploaded ${result.count} images.`, 'success');
                
                // Enable process button
                document.getElementById('processBtn').disabled = false;
                
                // Hide instructions, show upload status
                document.getElementById('instructions').style.display = 'none';
                document.getElementById('uploadStatus').style.display = 'block';
                
            } else {
                this.showAlert(result.error || 'Upload failed.', 'error');
            }

        } catch (error) {
            console.error('Upload error:', error);
            this.showAlert('Upload failed. Please try again.', 'error');
        } finally {
            uploadBtn.innerHTML = originalText;
            uploadBtn.disabled = false;
        }
    }

    displayUploadedFiles(files) {
        const fileList = document.getElementById('fileList');
        fileList.innerHTML = '';

        files.forEach(file => {
            const fileItem = document.createElement('div');
            fileItem.className = 'file-item fade-in';
            fileItem.innerHTML = `
                <div class="file-icon">
                    <i class="bi bi-image"></i>
                </div>
                <div class="file-info">
                    <div class="file-name">${file.filename}</div>
                    <div class="file-details">
                        ${file.info.width} × ${file.info.height} px • 
                        ${file.info.size_mb} MB • 
                        ${file.info.format}
                    </div>
                </div>
            `;
            fileList.appendChild(fileItem);
        });
    }

    getProcessingSettings() {
        return {
            watermark: {
                enabled: document.getElementById('watermarkEnabled').checked,
                text: document.getElementById('watermarkText').value,
                font_size: parseInt(document.getElementById('fontSize').value),
                color: document.getElementById('fontColor').value,
                position: document.getElementById('watermarkPosition').value,
                opacity: parseInt(document.getElementById('watermarkOpacity').value)
            },
            resize: {
                enabled: document.getElementById('resizeEnabled').checked,
                method: document.querySelector('input[name="resizeMethod"]:checked').value,
                preset_size: document.getElementById('presetSize').value,
                custom_width: parseInt(document.getElementById('customWidth').value),
                custom_height: parseInt(document.getElementById('customHeight').value),
                lock_aspect: document.getElementById('lockAspect').checked,
                quality: parseInt(document.getElementById('resizeQuality').value)
            },
            thumbnails: {
                enabled: document.getElementById('thumbnailsEnabled').checked,
                size: document.getElementById('thumbnailSize').value,
                quality: parseInt(document.getElementById('thumbnailQuality').value),
                prefix: document.getElementById('thumbnailPrefix').value
            }
        };
    }

    async processImages() {
        if (!this.sessionId) {
            this.showAlert('Please upload images first.', 'warning');
            return;
        }

        const settings = this.getProcessingSettings();
        
        // Validate that at least one processing option is enabled
        const anyEnabled = settings.watermark.enabled || settings.resize.enabled || settings.thumbnails.enabled;
        if (!anyEnabled) {
            const proceed = confirm('No processing options are enabled. Do you want to process the images without any modifications?');
            if (!proceed) return;
        }

        // Show processing status
        document.getElementById('processStatus').style.display = 'block';
        document.getElementById('processBtn').disabled = true;

        try {
            const response = await fetch('/process', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    session_id: this.sessionId,
                    settings: settings
                })
            });

            const result = await response.json();

            if (result.success) {
                this.showAlert('Processing started successfully.', 'info');
                this.startStatusPolling();
            } else {
                this.showAlert(result.error || 'Failed to start processing.', 'error');
                document.getElementById('processBtn').disabled = false;
            }

        } catch (error) {
            console.error('Process error:', error);
            this.showAlert('Failed to start processing. Please try again.', 'error');
            document.getElementById('processBtn').disabled = false;
        }
    }

    startStatusPolling() {
        this.pollInterval = setInterval(async () => {
            try {
                const response = await fetch(`/status/${this.sessionId}`);
                const status = await response.json();

                if (response.ok) {
                    this.updateProcessingStatus(status);
                    
                    if (status.status === 'completed') {
                        clearInterval(this.pollInterval);
                        this.showDownloadOptions(status);
                    }
                } else {
                    console.error('Status check failed:', status.error);
                    clearInterval(this.pollInterval);
                }

            } catch (error) {
                console.error('Status polling error:', error);
                clearInterval(this.pollInterval);
            }
        }, 1000);
    }

    updateProcessingStatus(status) {
        const progressText = document.getElementById('progressText');
        const progressPercent = document.getElementById('progressPercent');
        const progressBar = document.getElementById('progressBar');

        progressText.textContent = status.message;
        progressPercent.textContent = `${status.progress}%`;
        progressBar.style.width = `${status.progress}%`;

        if (status.results && status.results.length > 0) {
            this.displayProcessingResults(status.results);
        }
    }

    displayProcessingResults(results) {
        const resultsContainer = document.getElementById('processingResults');
        resultsContainer.innerHTML = '<h6>Processing Results:</h6>';

        results.forEach(result => {
            const resultItem = document.createElement('div');
            resultItem.className = `result-item ${result.success ? 'result-success' : 'result-error'}`;
            
            if (result.success) {
                // Create a more detailed result item with preview and download options
                resultItem.innerHTML = `
                    <div class="d-flex align-items-center justify-content-between">
                        <div class="flex-grow-1">
                            <i class="bi bi-check-circle text-success me-2"></i>
                            <span>${result.filename} - Processed successfully</span>
                        </div>
                        <div class="btn-group btn-group-sm ms-2">
                            <button class="btn btn-outline-primary btn-sm" onclick="previewImage('${result.filename}')" title="Preview">
                                <i class="bi bi-eye"></i>
                            </button>
                            <button class="btn btn-outline-success btn-sm" onclick="downloadSingleImage('${result.filename}')" title="Download">
                                <i class="bi bi-download"></i>
                            </button>
                        </div>
                    </div>
                `;
            } else {
                const icon = 'bi-x-circle';
                const text = `${result.filename} - ${result.error}`;
                resultItem.innerHTML = `<i class="bi ${icon}"></i> ${text}`;
            }
            
            resultsContainer.appendChild(resultItem);
        });
    }

    showDownloadOptions(status) {
        document.getElementById('downloadSection').style.display = 'block';
        document.getElementById('processBtn').disabled = false;
        
        // Update button text to show completion
        const processBtn = document.getElementById('processBtn');
        processBtn.innerHTML = '<i class="bi bi-check-circle"></i> Processing Complete';
        processBtn.classList.remove('btn-success');
        processBtn.classList.add('btn-outline-success');
    }

    async downloadResults() {
        if (!this.sessionId) return;

        try {
            const response = await fetch(`/download/${this.sessionId}`);
            
            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `processed_images_${this.sessionId}.zip`;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
            } else {
                const error = await response.json();
                this.showAlert(error.error || 'Download failed.', 'error');
            }

        } catch (error) {
            console.error('Download error:', error);
            this.showAlert('Download failed. Please try again.', 'error');
        }
    }

    async cleanupSession() {
        if (!this.sessionId) return;

        if (!confirm('This will clear the current session and remove all uploaded and processed files. Continue?')) {
            return;
        }

        try {
            const response = await fetch(`/cleanup/${this.sessionId}`, {
                method: 'POST'
            });

            const result = await response.json();

            if (result.success) {
                this.resetInterface();
                this.showAlert('Session cleared successfully.', 'success');
            } else {
                this.showAlert(result.error || 'Cleanup failed.', 'error');
            }

        } catch (error) {
            console.error('Cleanup error:', error);
            this.showAlert('Cleanup failed. Please try again.', 'error');
        }
    }

    resetInterface() {
        this.sessionId = null;
        this.uploadedFiles = [];
        
        // Reset form
        document.getElementById('fileInput').value = '';
        document.getElementById('uploadBtn').disabled = true;
        document.getElementById('uploadBtn').innerHTML = '<i class="bi bi-cloud-upload"></i> Upload Images';
        document.getElementById('processBtn').disabled = true;
        document.getElementById('processBtn').innerHTML = '<i class="bi bi-play-circle"></i> Process Images';
        document.getElementById('processBtn').classList.remove('btn-outline-success');
        document.getElementById('processBtn').classList.add('btn-success');
        
        // Hide status sections
        document.getElementById('uploadStatus').style.display = 'none';
        document.getElementById('processStatus').style.display = 'none';
        document.getElementById('downloadSection').style.display = 'none';
        document.getElementById('instructions').style.display = 'block';
        
        // Clear content
        document.getElementById('fileList').innerHTML = '';
        document.getElementById('processingResults').innerHTML = '';
        
        // Reset progress
        document.getElementById('progressText').textContent = 'Ready to process...';
        document.getElementById('progressPercent').textContent = '0%';
        document.getElementById('progressBar').style.width = '0%';
    }

    toggleWatermarkSettings() {
        const enabled = document.getElementById('watermarkEnabled').checked;
        const settings = document.getElementById('watermarkSettings');
        settings.style.display = enabled ? 'block' : 'none';
    }

    toggleResizeSettings() {
        const enabled = document.getElementById('resizeEnabled').checked;
        const settings = document.getElementById('resizeSettings');
        settings.style.display = enabled ? 'block' : 'none';
    }

    toggleThumbnailSettings() {
        const enabled = document.getElementById('thumbnailsEnabled').checked;
        const settings = document.getElementById('thumbnailSettings');
        settings.style.display = enabled ? 'block' : 'none';
    }

    toggleResizeMethod() {
        const method = document.querySelector('input[name="resizeMethod"]:checked').value;
        const presetDiv = document.getElementById('presetSizeDiv');
        const customDiv = document.getElementById('customSizeDiv');
        
        if (method === 'preset') {
            presetDiv.style.display = 'block';
            customDiv.style.display = 'none';
        } else {
            presetDiv.style.display = 'none';
            customDiv.style.display = 'block';
        }
    }

    updateRangeValues() {
        // Update font size value
        const fontSize = document.getElementById('fontSize');
        const fontSizeValue = document.getElementById('fontSizeValue');
        if (fontSize && fontSizeValue) {
            fontSizeValue.textContent = fontSize.value;
        }
        
        // Update opacity value
        const opacity = document.getElementById('watermarkOpacity');
        const opacityValue = document.getElementById('opacityValue');
        if (opacity && opacityValue) {
            opacityValue.textContent = opacity.value;
        }
        
        // Update quality value
        const quality = document.getElementById('resizeQuality');
        const qualityValue = document.getElementById('qualityValue');
        if (quality && qualityValue) {
            qualityValue.textContent = quality.value;
        }
        
        // Update thumbnail quality value
        const thumbQuality = document.getElementById('thumbnailQuality');
        const thumbQualityValue = document.getElementById('thumbQualityValue');
        if (thumbQuality && thumbQualityValue) {
            thumbQualityValue.textContent = thumbQuality.value;
        }
    }

    toggleSettingsVisibility() {
        // Initialize settings visibility
        this.toggleWatermarkSettings();
        this.toggleResizeSettings();
        this.toggleThumbnailSettings();
        this.toggleResizeMethod();
    }

    showAlert(message, type = 'info') {
        // Create alert element
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show`;
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        // Insert at top of container
        const container = document.querySelector('.container-fluid .row');
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    }
}

// Global functions for preview and download
function previewImage(filename) {
    const processor = window.imageProcessor;
    if (!processor || !processor.sessionId) {
        alert('No active session found.');
        return;
    }

    // Create preview modal
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.innerHTML = `
        <div class="modal-dialog modal-lg">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Preview: ${filename}</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body text-center">
                    <img src="/preview/${processor.sessionId}/${filename}" 
                         class="img-fluid" 
                         style="max-height: 70vh;" 
                         alt="Preview of ${filename}"
                         onload="this.style.opacity=1" 
                         style="opacity: 0; transition: opacity 0.3s;">
                    <div class="mt-3">
                        <button class="btn btn-success" onclick="downloadSingleImage('${filename}')">
                            <i class="bi bi-download"></i> Download This Image
                        </button>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    const bsModal = new bootstrap.Modal(modal);
    bsModal.show();
    
    // Remove modal from DOM when hidden
    modal.addEventListener('hidden.bs.modal', () => {
        document.body.removeChild(modal);
    });
}

function downloadSingleImage(filename) {
    const processor = window.imageProcessor;
    if (!processor || !processor.sessionId) {
        alert('No active session found.');
        return;
    }

    // Create a temporary link and click it to download
    const link = document.createElement('a');
    link.href = `/download_single/${processor.sessionId}/${filename}`;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.imageProcessor = new ImageProcessor();
});