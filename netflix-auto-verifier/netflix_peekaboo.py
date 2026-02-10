import subprocess
import time
import sys
import os

def log(msg):
    print(f"[*] {msg}")

def run_peekaboo_flow(url):
    log(f"Starting Peekaboo flow for URL: {url}")
    
    try:
        # 1. Launch Safari with the URL
        log("Launching Safari...")
        subprocess.run(["peekaboo", "app", "launch", "Safari", "--open", url], check=True)
        
        # 2. Wait for page to load (Netflix pages can be slow)
        log("Waiting 8 seconds for page load...")
        time.sleep(8)
        
        # 3. Bring Safari to front
        subprocess.run(["peekaboo", "window", "focus", "--app", "Safari"], check=True)
        
        # 4. Look for the confirmation button
        # Keywords usually include "更新", "確認", "Update", "Confirm"
        log("Looking for confirmation button...")
        
        # Try to find elements and click by text if possible, or use 'see' and 'click'
        # For simplicity in a script, we'll try to click common button locations or use a query
        # Netflix 'Update Primary Location' button is often a large red button.
        
        # We'll use 'peekaboo click' with a query for the button text
        # Common text: "更新同戶裝置", "確認", "Update Household", "Confirm"
        
        # First attempt: Click based on common Chinese/English text
        log("Attempting to click '更新' or 'Confirm' button...")
        result = subprocess.run(["peekaboo", "click", "--app", "Safari", "--on", "更新"], capture_output=True, text=True)
        if "successful" not in result.stdout.lower():
            log("Button '更新' not found, trying '確認'...")
            subprocess.run(["peekaboo", "click", "--app", "Safari", "--on", "確認"], capture_output=True)
        
        log("Flow completed. Waiting 3 seconds before closing tab...")
        time.sleep(3)
        
        # Optional: Close the tab (Cmd+W)
        log("Closing Safari tab...")
        subprocess.run(["peekaboo", "hotkey", "--keys", "cmd,w", "--app", "Safari"], check=True)
        
        log("✅ Peekaboo automation finished.")
        return True
    except Exception as e:
        log(f"❌ Peekaboo automation failed: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_peekaboo_flow(sys.argv[1])
    else:
        print("Usage: python3 netflix_peekaboo.py <URL>")
