#!/usr/bin/env python3
"""
Demo runner for the JSON Validator Web UI
"""

import webbrowser
import time
import threading
from web_app import app

def open_browser():
    """Open the browser after a short delay."""
    time.sleep(1.5)  # Wait for server to start
    webbrowser.open('http://localhost:5000')

def main():
    """Run the demo."""
    print("🎉 JSON Validator Web UI Demo")
    print("=" * 40)
    print("🚀 Starting web server...")
    print("🌐 Server will be available at: http://localhost:5000")
    print("📱 Browser will open automatically")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 40)
    
    # Start browser in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Start the Flask app
    app.run(debug=False, host='0.0.0.0', port=5000)

if __name__ == "__main__":
    main()