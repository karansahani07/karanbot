import threading
import asyncio
import sys
from main import StarTinG as bot_start
from web_panel import app as web_app

def run_bot():
    """Run the main bot in an asyncio event loop"""
    try:
        asyncio.run(bot_start())
    except KeyboardInterrupt:
        print("\nBot shutting down...")

def run_web_panel():
    """Run the Flask web panel"""
    try:
        web_app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
    except KeyboardInterrupt:
        print("\nWeb panel shutting down...")

if __name__ == '__main__':
    print("Starting both Bot and Web Panel...")
    print("Bot will run on internal API port 8080")
    print("Web Panel will run on port 5000")
    print("Access the web panel at http://your-server-ip:5000")
    
    # Create threads for both applications
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    web_thread = threading.Thread(target=run_web_panel, daemon=True)
    
    # Start both threads
    bot_thread.start()
    web_thread.start()
    
    try:
        # Keep the main thread alive
        bot_thread.join()
        web_thread.join()
    except KeyboardInterrupt:
        print("\nShutting down both applications...")
        sys.exit(0)