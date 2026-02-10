import subprocess
import json
import requests
import time
import os

# Configuration
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monitor_config.json')

def load_monitor_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {}

def get_usage_status():
    try:
        # Add homebrew path to ENV for crontab compatibility
        my_env = os.environ.copy()
        my_env["PATH"] = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:" + my_env.get("PATH", "")
        
        # Using the absolute path to the CLI command
        result = subprocess.run(['/opt/homebrew/bin/openclaw', 'status', '--usage', '--json'], 
                               capture_output=True, text=True, env=my_env)
        if result.returncode != 0:
            print(f"Error running openclaw status: {result.stderr}")
            return None
        if not result.stdout.strip():
            print("Error: openclaw status returned empty output")
            return None
        return json.loads(result.stdout)
    except Exception as e:
        print(f"Error getting status: {e}")
        return None

def send_discord_dm(message, config):
    token = config.get('discord_token')
    user_id = config.get('channel_id')
    if not token or not user_id:
        print("Missing Discord config.")
        return

    # Discord Bot API: Create DM channel then send message
    headers = {
        "Authorization": f"Bot {token}",
        "Content-Type": "application/json"
    }
    
    try:
        # Create/Get DM channel
        dm_url = "https://discord.com/api/v10/users/@me/channels"
        resp = requests.post(dm_url, json={"recipient_id": user_id}, headers=headers)
        resp.raise_for_status()
        channel_id = resp.json()['id']
        
        # Send message
        msg_url = f"https://discord.com/api/v10/channels/{channel_id}/messages"
        requests.post(msg_url, json={"content": message}, headers=headers).raise_for_status()
        print("Alert sent to Discord.")
    except Exception as e:
        print(f"Error sending Discord message: {e}")

def monitor():
    config = load_monitor_config()
    status = get_usage_status()
    if not status or 'usage' not in status:
        print("No usage data found in status.")
        return

    threshold = config.get('threshold', 20.0)
    usage = status['usage']
    
    triggered = False
    alerts = []
    
    for provider_data in usage.get('providers', []):
        provider_name = provider_data.get('displayName', provider_data.get('provider'))
        for window in provider_data.get('windows', []):
            label = window.get('label')
            used_percent = window.get('usedPercent', 0)
            left_percent = 100 - used_percent
            
            if left_percent <= threshold:
                alerts.append(f"模型 `{label}` ({provider_name}) 剩餘額度僅剩 `{left_percent}%`！")
                triggered = True
            print(f"Checked {label}: {left_percent}% left")

    if triggered:
        msg = "⚠️ **Token 警報**\n" + "\n".join(alerts) + "\n請注意使用量或更換模型。"
        send_discord_dm(msg, config)

if __name__ == "__main__":
    monitor()
