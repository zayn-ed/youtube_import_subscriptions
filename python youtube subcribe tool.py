import csv
import os.path
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Scope for modifying subscriptions
SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl']

def get_authenticated_service():
    creds = None
    # Auto-saved token after first login
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secret.json', SCOPES
            )
            creds = flow.run_local_server(port=0)
        
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('youtube', 'v3', credentials=creds)

def import_subscriptions(csv_file_path):
    if not os.path.exists(csv_file_path):
        print(f"[!] File '{csv_file_path}' not found! Please check the path.")
        return

    youtube = get_authenticated_service()
    
    with open(csv_file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        total = 0
        success = 0
        
        for row in reader:
            total += 1
            channel_id = row.get('Channel ID')
            channel_title = row.get('Channel Title', 'Unknown Channel')
            
            if not channel_id:
                continue

            try:
                request = youtube.subscriptions().insert(
                    part="snippet",
                    body={
                        "snippet": {
                            "resourceId": {
                                "kind": "youtube#channel",
                                "channelId": channel_id
                            }
                        }
                    }
                )
                request.execute()
                success += 1
                print(f"[{success}] Subscribed to: {channel_title}")
                
                # Sleep to prevent hitting rate limits quickly
                time.sleep(1)

            except HttpError as e:
                if "subscriptionDuplicate" in str(e):
                    print(f"[-] Already Subscribed: {channel_title}")
                elif "quotaExceeded" in str(e):
                    print("\n[!] Daily API Quota limit hit! Run the rest of the list tomorrow.")
                    break
                else:
                    print(f"[X] Failed ({channel_title}): {e}")
            except Exception as e:
                print(f"[X] Unexpected Error ({channel_title}): {e}")

    print(f"\n--- Completed! Successfully subscribed to {success}/{total} channels. ---")

if __name__ == '__main__':
    # File exported from Google Takeout
    import_subscriptions('subscriptions.csv')