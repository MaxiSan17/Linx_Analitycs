/**
 * CSV Import Module
 * Handles file upload, preview, and import to SQLite
 */

const API_BASE_URL = 'http://localhost:8000';

export class CSVImporter {
    constructor() {
        this.currentFile = null;
        this.previewData = null;
        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        this.uploadArea = document.getElementById('upload-area');
        this.fileInput = document.getElementById('csv-file-input');
        this.previewSection = document.getElementById('csv-preview-section');
        this.previewTable = document.getElementById('csv-preview-table');
        this.tableNameInput = document.getElementById('table-name-input');
        this.delimiterInput = document.getElementById('delimiter-input');
        this.importBtn = document.getElementById('import-btn');
        this.cancelBtn = document.getElementById('cancel-import-btn');
        this.resultBox = document.getElementById('import-result');
    }

    attachEventListeners() {
        // Click to browse
        this.uploadArea.addEventListener('click', () => {
            this.fileInput.click();
        });

        // File selection
        this.fileInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                this.handleFileSelect(file);
            }
        });

        // Drag and drop
        this.uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            this.uploadArea.classList.add('dragover');
        });

        this.uploadArea.addEventListener('dragleave', () => {
            this.uploadArea.classList.remove('dragover');
        });

        this.uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            this.uploadArea.classList.remove('dragover');
            const file = e.dataTransfer.files[0];
            if (file && file.name.endsWith('.csv')) {
                this.handleFileSelect(file);
            } else {
                this.showResult('Please drop a valid CSV file', 'error');
            }
        });

        // Import button
        this.importBtn.addEventListener('click', () => {
            this.importCSV();
        });

        // Cancel button
        this.cancelBtn.addEventListener('click', () => {
            this.resetImport();
        });
    }

    async handleFileSelect(file) {
        this.currentFile = file;
        this.showResult('', ''); // Clear previous results

        try {
            const formData = new FormData();
            formData.append('file', file);

            const response = await fetch(`${API_BASE_URL}/import?apply=false`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
                throw new Error(errorData.detail || `HTTP ${response.status}: ${response.statusText}`);
            }

            const data = await response.json();
            this.previewData = data;
            this.displayPreview(data);
        } catch (error) {
            console.error('Error loading preview:', error);
            this.showResult(`✗ Preview failed: ${error.message}`, 'error');
        }
    }

    displayPreview(data) {
        // Set suggested table name
        this.tableNameInput.value = data.table_suggestion || '';
        this.delimiterInput.value = data.delimiter || ',';

        // Create preview table
        let tableHTML = '<table class="preview-table"><thead><tr>';

        // Headers
        data.columns.forEach(col => {
            tableHTML += `<th>${col.name}<br><small style="color: #8b949e;">${col.detected_type}</small></th>`;
        });
        tableHTML += '</tr></thead><tbody>';

        // Rows (limit to 10 for preview)
        const previewRows = data.preview_rows.slice(0, 10);
        previewRows.forEach(row => {
            tableHTML += '<tr>';
            data.columns.forEach(col => {
                const value = row[col.name] ?? '';
                tableHTML += `<td>${this.escapeHtml(String(value))}</td>`;
            });
            tableHTML += '</tr>';
        });

        tableHTML += '</tbody></table>';

        if (data.preview_rows.length > 10) {
            tableHTML += `<p style="margin-top: 10px; color: #8b949e; font-size: 0.85rem;">
                Showing 10 of ${data.preview_rows.length} rows
            </p>`;
        }

        this.previewTable.innerHTML = tableHTML;

        // Show preview section
        this.uploadArea.classList.add('hidden');
        this.previewSection.classList.remove('hidden');
    }

    async importCSV() {
        if (!this.currentFile) {
            this.showResult('No file selected', 'error');
            return;
        }

        const tableName = this.tableNameInput.value.trim();
        if (!tableName) {
            this.showResult('Please enter a table name', 'error');
            return;
        }

        this.importBtn.disabled = true;
        this.importBtn.textContent = 'Importing...';

        try {
            const formData = new FormData();
            formData.append('file', this.currentFile);

            const params = new URLSearchParams();
            params.append('apply', 'true');
            params.append('table_name', tableName);
            params.append('delimiter', this.delimiterInput.value);

            const response = await fetch(`${API_BASE_URL}/import?${params}`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
                throw new Error(errorData.detail || `HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            this.showResult(
                `✓ Successfully imported ${result.rows_loaded} rows into table "${result.table_name}"`,
                'success'
            );

            // Refresh tables list
            if (window.app && window.app.chat) {
                window.app.chat.loadTables();
            }

            // Reset after 3 seconds
            setTimeout(() => {
                this.resetImport();
            }, 3000);

        } catch (error) {
            console.error('Import error:', error);
            let errorMsg = error.message;

            // Add helpful hints based on error type
            if (errorMsg.includes('Network') || errorMsg.includes('fetch')) {
                errorMsg += '\n\nMake sure the backend server is running on http://localhost:8000';
            } else if (errorMsg.includes('CORS')) {
                errorMsg += '\n\nCORS error - check that both servers are running correctly';
            }

            this.showResult(`✗ Import failed:\n${errorMsg}`, 'error');
        } finally {
            this.importBtn.disabled = false;
            this.importBtn.innerHTML = '<span class="icon">⚡</span> Import to SQLite';
        }
    }

    resetImport() {
        this.currentFile = null;
        this.previewData = null;
        this.fileInput.value = '';
        this.tableNameInput.value = '';
        this.delimiterInput.value = ',';
        this.previewSection.classList.add('hidden');
        this.uploadArea.classList.remove('hidden');
        this.resultBox.classList.add('hidden');
    }

    showResult(message, type) {
        if (!message) {
            this.resultBox.classList.add('hidden');
            return;
        }

        this.resultBox.textContent = message;
        this.resultBox.className = `result-box ${type}`;
        this.resultBox.classList.remove('hidden');
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}
