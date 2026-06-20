document.addEventListener('DOMContentLoaded', () => {
    // ----------------------------------------------------
    // Drag & Drop Handler (Upload Page)
    // ----------------------------------------------------
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('file-input');
    const fileInfo = document.getElementById('file-info');
    const fileName = document.getElementById('file-name');
    const fileSize = document.getElementById('file-size');
    const analyzeBtn = document.getElementById('analyze-btn');
    const uploadForm = document.getElementById('upload-form');
    const processingOverlay = document.getElementById('processing-overlay');
    const processingSteps = document.getElementById('processing-steps');

    if (dropzone && fileInput) {
        // Click dropzone to trigger hidden file input
        dropzone.addEventListener('click', () => fileInput.click());

        // Visual feedback on drag actions
        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.add('dragover');
            }, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.remove('dragover');
            }, false);
        });

        // Handle file drop
        dropzone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files.length > 0) {
                fileInput.files = files;
                handleFiles(files[0]);
            }
        });

        // Handle file input selection
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                handleFiles(e.target.files[0]);
            }
        });
    }

    function handleFiles(file) {
        // Validate size (50MB max)
        const maxSize = 50 * 1024 * 1024;
        if (file.size > maxSize) {
            alert('File size exceeds the 50 MB limit.');
            fileInput.value = '';
            if (fileInfo) fileInfo.classList.add('d-none');
            if (analyzeBtn) analyzeBtn.disabled = true;
            return;
        }

        // Show metadata in UI
        if (fileName && fileSize && fileInfo && analyzeBtn) {
            fileName.textContent = file.name;
            fileSize.textContent = formatBytes(file.size);
            fileInfo.classList.remove('d-none');
            analyzeBtn.disabled = false;
        }
    }

    function formatBytes(bytes, decimals = 2) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const dm = decimals < 0 ? 0 : decimals;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
    }

    // Show processing overlays with changing text steps to make the wait educational
    if (uploadForm && processingOverlay) {
        uploadForm.addEventListener('submit', () => {
            processingOverlay.classList.remove('d-none');
            startOverlayTimer();
        });
    }

    function startOverlayTimer() {
        const steps = [
            'Uploading media package...',
            'Initializing XceptionNet / OpenCV framework...',
            'Detecting and aligning facial structures...',
            'Running Discrete Fourier Transform (DFT) spectral checks...',
            'Analyzing local Laplacian edge blur...',
            'Measuring compression noise disparities...',
            'Aggregating frames and compiling authenticity report...'
        ];
        
        let stepIdx = 0;
        if (processingSteps) {
            processingSteps.textContent = steps[0];
            const interval = setInterval(() => {
                stepIdx++;
                if (stepIdx < steps.length) {
                    processingSteps.textContent = steps[stepIdx];
                } else {
                    clearInterval(interval);
                }
            }, 1800);
        }
    }

    // ----------------------------------------------------
    // Demo Interactive Tester (Demo Page)
    // ----------------------------------------------------
    const demoCards = document.querySelectorAll('.demo-card');

    demoCards.forEach(card => {
        const testBtn = card.querySelector('.btn-demo-test');
        const overlay = card.querySelector('.demo-results-overlay');
        const closeOverlayBtn = card.querySelector('.btn-close-overlay');
        const samplePath = card.dataset.samplePath;
        const isVideo = card.dataset.isVideo === 'true';

        if (testBtn && overlay && samplePath) {
            testBtn.addEventListener('click', async (e) => {
                e.preventDefault();
                
                // Show loading state in card overlay
                overlay.classList.add('active');
                overlay.innerHTML = `
                    <div class="text-center text-dark">
                        <div class="spinner-border text-primary mb-3" role="status">
                            <span class="visually-hidden">Analyzing...</span>
                        </div>
                        <h6 class="mb-1 font-heading text-uppercase tracking-wider">Analyzing Sample</h6>
                        <p class="text-muted small mb-0">Running visual checks...</p>
                    </div>
                `;

                try {
                    const response = await fetch('/api/detect', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({
                            path: samplePath,
                            is_video: isVideo
                        })
                    });

                    const result = await response.json();

                    if (result.status === 'success') {
                        const isFake = result.is_fake;
                        const confidence = result.confidence;
                        const resultClass = isFake ? 'badge-fake' : 'badge-real';
                        const textClass = isFake ? 'text-fake' : 'text-real';
                        const label = isFake ? 'FAKE' : 'REAL';

                        const mediaSrc = `/static/samples/${samplePath}`;
                        const mediaPreviewHtml = isVideo 
                            ? `<video src="${mediaSrc}" autoplay loop muted playsinline class="w-100 rounded mb-2 shadow-sm" style="max-height: 85px; object-fit: cover; border: 1px solid var(--border-glass);"></video>`
                            : `<img src="${mediaSrc}" class="w-100 rounded mb-2 shadow-sm" style="max-height: 85px; object-fit: cover; border: 1px solid var(--border-glass);">`;

                        overlay.innerHTML = `
                            <div class="text-center w-100 d-flex flex-column justify-content-between h-100" style="overflow-y: auto;">
                                <div>
                                    ${mediaPreviewHtml}
                                    <div class="d-flex align-items-center justify-content-between mb-2 mt-1">
                                        <span class="badge-result ${resultClass}" style="font-size: 0.85rem; padding: 0.3rem 1rem;">${label}</span>
                                        <span class="${textClass} font-heading h5 mb-0">${confidence}%</span>
                                    </div>
                                    <div class="text-start px-2 py-2 glass-card mb-2 small" style="font-size: 0.75rem; background: var(--bg-light);">
                                        <div class="d-flex justify-content-between mb-1">
                                            <span class="text-muted">Method:</span>
                                            <span class="text-dark font-weight-500 text-truncate" style="max-width: 140px;" title="${result.method}">${result.method.split(' (')[0]}</span>
                                        </div>
                                        <div class="d-flex justify-content-between">
                                            <span class="text-muted">Frames:</span>
                                            <span class="text-dark font-weight-500">${result.frame_count}</span>
                                        </div>
                                    </div>
                                </div>
                                <button class="btn btn-sm btn-outline-secondary btn-close-overlay w-100 py-2" style="border-radius: 8px; font-size: 0.8rem;">
                                    <i class="fas fa-times me-2"></i>Close Preview
                                </button>
                            </div>
                        `;
                        
                        // Re-bind click event to the newly generated close button
                        const newCloseBtn = overlay.querySelector('.btn-close-overlay');
                        if (newCloseBtn) {
                            newCloseBtn.addEventListener('click', () => {
                                overlay.classList.remove('active');
                            });
                        }
                    } else {
                        showErrorState(overlay, result.message || 'Verification failed.');
                    }
                } catch (error) {
                    showErrorState(overlay, 'Network request failed.');
                }
            });
        }
    });

    function showErrorState(overlay, message) {
        overlay.innerHTML = `
            <div class="text-center w-100 text-dark">
                <i class="fas fa-exclamation-triangle text-danger mb-3" style="font-size: 2rem;"></i>
                <h6 class="text-danger font-heading">Error Encountered</h6>
                <p class="text-muted small px-3 mb-4">${message}</p>
                <button class="btn btn-sm btn-outline-secondary btn-close-overlay w-100 py-2" style="border-radius: 8px;">
                    Close
                </button>
            </div>
        `;
        const closeBtn = overlay.querySelector('.btn-close-overlay');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                overlay.classList.remove('active');
            });
        }
    }
});
