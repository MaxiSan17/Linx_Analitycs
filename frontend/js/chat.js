/**
 * Chat Module
 * Handles NL→SQL queries, history, and result display
 */

const API_BASE_URL = 'http://localhost:8000';

export class ChatInterface {
    constructor() {
        this.history = this.loadHistory();
        this.currentQueryResult = null;
        this.initializeElements();
        this.attachEventListeners();
        this.checkAPIStatus();
        this.loadTables();
    }

    initializeElements() {
        this.chatMessages = document.getElementById('chat-messages');
        this.queryInput = document.getElementById('query-input');
        this.sendBtn = document.getElementById('send-query-btn');
        this.clearHistoryBtn = document.getElementById('clear-history-btn');
        this.tablesList = document.getElementById('tables-list');
        this.tablesCountText = document.getElementById('tables-count-text');
        this.apiStatus = document.getElementById('api-status');
        this.apiStatusText = document.getElementById('api-status-text');

        // Modal elements
        this.sqlModal = document.getElementById('sql-modal');
        this.sqlEditor = document.getElementById('sql-editor');
        this.executeSqlBtn = document.getElementById('execute-sql-btn');
        this.cancelSqlBtn = document.getElementById('cancel-sql-btn');
        this.closeModalBtn = document.getElementById('close-modal-btn');
    }

    attachEventListeners() {
        // Send query
        this.sendBtn.addEventListener('click', () => {
            this.sendQuery();
        });

        // Enter key to send
        this.queryInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendQuery();
            }
        });

        // Clear history
        this.clearHistoryBtn.addEventListener('click', () => {
            if (confirm('Clear all chat history?')) {
                this.clearHistory();
            }
        });

        // Modal controls
        this.closeModalBtn.addEventListener('click', () => {
            this.closeModal();
        });

        this.cancelSqlBtn.addEventListener('click', () => {
            this.closeModal();
        });

        this.executeSqlBtn.addEventListener('click', () => {
            this.executeEditedSQL();
        });

        // Close modal on outside click
        this.sqlModal.addEventListener('click', (e) => {
            if (e.target === this.sqlModal) {
                this.closeModal();
            }
        });
    }

    async checkAPIStatus() {
        try {
            const response = await fetch(`${API_BASE_URL}/health`);
            if (response.ok) {
                this.updateAPIStatus(true);
            } else {
                this.updateAPIStatus(false);
            }
        } catch (error) {
            this.updateAPIStatus(false);
        }
    }

    updateAPIStatus(isOnline) {
        const dot = this.apiStatus.querySelector('.dot');
        if (isOnline) {
            this.apiStatusText.textContent = 'online';
            dot.classList.remove('error');
        } else {
            this.apiStatusText.textContent = 'offline';
            dot.classList.add('error');
        }
    }

    async loadTables() {
        try {
            const response = await fetch(`${API_BASE_URL}/tables`);
            if (!response.ok) {
                throw new Error('Failed to load tables');
            }

            const data = await response.json();
            this.displayTables(data.tables || []);
        } catch (error) {
            console.error('Error loading tables:', error);
            this.tablesList.innerHTML = '<span class="loading" style="color: #f85149;">Error loading tables</span>';
        }
    }

    displayTables(tables) {
        if (tables.length === 0) {
            this.tablesList.innerHTML = '<span class="loading">No tables yet. Import a CSV first.</span>';
            this.tablesCountText.textContent = '0';
            return;
        }

        this.tablesCountText.textContent = tables.length;
        this.tablesList.innerHTML = tables.map(table =>
            `<span class="table-chip" data-table="${table}" title="Click to insert /${table}">${table}</span>`
        ).join('');

        // Add click handlers to insert table name
        this.tablesList.querySelectorAll('.table-chip').forEach(chip => {
            chip.addEventListener('click', () => {
                const tableName = chip.dataset.table;
                this.queryInput.value = `/${tableName} `;
                this.queryInput.focus();
            });
        });
    }

    async sendQuery() {
        const queryText = this.queryInput.value.trim();
        if (!queryText) return;

        // Add user message
        this.addUserMessage(queryText);

        // Clear input
        this.queryInput.value = '';

        // Disable button
        this.sendBtn.disabled = true;
        this.sendBtn.textContent = 'Processing...';

        try {
            const response = await fetch(`${API_BASE_URL}/query`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: new URLSearchParams({
                    text: queryText,
                    limit: '100'
                })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Query failed');
            }

            const result = await response.json();
            this.currentQueryResult = result;
            this.displayQueryResult(result);

            // Save to history
            this.saveToHistory({ query: queryText, result });

        } catch (error) {
            console.error('Query error:', error);
            this.addErrorMessage(`Error: ${error.message}`);
        } finally {
            this.sendBtn.disabled = false;
            this.sendBtn.innerHTML = '<span class="icon">▶</span> Run';
        }
    }

    addUserMessage(text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'chat-message';
        messageDiv.innerHTML = `
            <div class="user-message">
                <span class="prompt">user:</span> ${this.escapeHtml(text)}
            </div>
        `;
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    displayQueryResult(result) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'chat-message';

        let html = `
            <div class="user-message">
                <span class="prompt">sql:</span> Generated SQL
            </div>
            <div class="sql-display">
                <pre>${this.escapeHtml(result.sql_proposed)}</pre>
            </div>
        `;

        if (result.params && result.params.length > 0) {
            html += `
                <div style="font-size: 0.85rem; color: #8b949e; margin: 5px 0;">
                    Parameters: ${result.params.map(p => `<code>${this.escapeHtml(String(p))}</code>`).join(', ')}
                </div>
            `;
        }

        // Results table
        if (result.rows && result.rows.length > 0) {
            html += `
                <div class="result-table-container">
                    <p style="color: #3fb950; font-size: 0.9rem; margin: 10px 0;">
                        ✓ ${result.rows.length} rows returned
                    </p>
                    <table class="result-table">
                        <thead>
                            <tr>
                                ${result.columns.map(col => `<th>${this.escapeHtml(col)}</th>`).join('')}
                            </tr>
                        </thead>
                        <tbody>
                            ${result.rows.map(row => `
                                <tr>
                                    ${result.columns.map(col => `<td>${this.escapeHtml(String(row[col] ?? ''))}</td>`).join('')}
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;

            // Action buttons
            html += `
                <div class="message-actions">
                    <button class="action-btn edit-sql-btn">✏ Edit SQL</button>
                    <button class="action-btn export-csv-btn">💾 Export CSV</button>
                    <button class="action-btn export-json-btn">📄 Export JSON</button>
                </div>
            `;
        } else {
            html += `<p style="color: #8b949e; margin: 10px 0;">No rows returned</p>`;
        }

        messageDiv.innerHTML = html;
        this.chatMessages.appendChild(messageDiv);

        // Attach event listeners to action buttons
        if (result.rows && result.rows.length > 0) {
            messageDiv.querySelector('.edit-sql-btn').addEventListener('click', () => {
                this.openSQLEditor(result.sql_proposed);
            });

            messageDiv.querySelector('.export-csv-btn').addEventListener('click', () => {
                this.exportToCSV(result);
            });

            messageDiv.querySelector('.export-json-btn').addEventListener('click', () => {
                this.exportToJSON(result);
            });
        }

        this.scrollToBottom();
    }

    addErrorMessage(text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'chat-message';
        messageDiv.innerHTML = `
            <div style="color: #f85149; padding: 10px; border-left: 3px solid #f85149; background: rgba(248, 81, 73, 0.1);">
                <span class="prompt">error:</span> ${this.escapeHtml(text)}
            </div>
        `;
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    openSQLEditor(sql) {
        this.sqlEditor.value = sql;
        this.sqlModal.classList.remove('hidden');
        this.sqlEditor.focus();
    }

    closeModal() {
        this.sqlModal.classList.add('hidden');
    }

    async executeEditedSQL() {
        const customSQL = this.sqlEditor.value.trim();
        if (!customSQL) return;

        this.closeModal();

        // Display the custom SQL
        const messageDiv = document.createElement('div');
        messageDiv.className = 'chat-message';
        messageDiv.innerHTML = `
            <div class="user-message">
                <span class="prompt">custom sql:</span> Executing edited query
            </div>
            <div class="sql-display">
                <pre>${this.escapeHtml(customSQL)}</pre>
            </div>
        `;
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();

        // Note: The backend /query endpoint expects natural language, not raw SQL
        // For now, we'll show a message that this requires a different endpoint
        // In a production app, you'd need a separate /execute endpoint
        this.addErrorMessage('Direct SQL execution requires a separate endpoint. This is a limitation of the current API.');
    }

    exportToCSV(result) {
        const csvContent = this.resultToCSV(result);
        this.downloadFile(csvContent, 'query-result.csv', 'text/csv');
    }

    exportToJSON(result) {
        const jsonContent = JSON.stringify(result.rows, null, 2);
        this.downloadFile(jsonContent, 'query-result.json', 'application/json');
    }

    resultToCSV(result) {
        const { columns, rows } = result;
        let csv = columns.map(col => `"${col}"`).join(',') + '\n';

        rows.forEach(row => {
            const values = columns.map(col => {
                const value = row[col] ?? '';
                return `"${String(value).replace(/"/g, '""')}"`;
            });
            csv += values.join(',') + '\n';
        });

        return csv;
    }

    downloadFile(content, filename, mimeType) {
        const blob = new Blob([content], { type: mimeType });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    }

    clearHistory() {
        this.history = [];
        localStorage.removeItem('chat-history');

        // Clear messages except system message
        const systemMsg = this.chatMessages.querySelector('.system-message');
        this.chatMessages.innerHTML = '';
        if (systemMsg) {
            this.chatMessages.appendChild(systemMsg);
        }
    }

    saveToHistory(entry) {
        this.history.push({
            timestamp: new Date().toISOString(),
            ...entry
        });

        // Keep only last 50 entries
        if (this.history.length > 50) {
            this.history = this.history.slice(-50);
        }

        localStorage.setItem('chat-history', JSON.stringify(this.history));
    }

    loadHistory() {
        try {
            const stored = localStorage.getItem('chat-history');
            return stored ? JSON.parse(stored) : [];
        } catch (error) {
            console.error('Error loading history:', error);
            return [];
        }
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}
