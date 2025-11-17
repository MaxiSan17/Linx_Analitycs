/**
 * Main Application Entry Point
 * Initializes and coordinates all modules
 */

import { CSVImporter } from './csv-import.js';
import { ChatInterface } from './chat.js';

class Application {
    constructor() {
        this.csvImporter = null;
        this.chat = null;
        this.init();
    }

    init() {
        // Wait for DOM to be ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => this.start());
        } else {
            this.start();
        }
    }

    start() {
        console.log('🚀 NL→SQL Terminal starting...');

        // Initialize modules
        this.csvImporter = new CSVImporter();
        this.chat = new ChatInterface();

        // Make app instance globally available for cross-module communication
        window.app = this;

        console.log('✓ Application ready');
        this.displayWelcomeMessage();
    }

    displayWelcomeMessage() {
        console.log('%c NL→SQL Terminal ', 'background: #58a6ff; color: #000; padding: 4px 8px; border-radius: 4px;');
        console.log('%c Ready to process CSV files and natural language queries ', 'color: #8b949e;');
        console.log('\nAPI Endpoint: http://localhost:8000');
        console.log('Frontend: http://localhost:3000\n');
    }
}

// Initialize application
new Application();
