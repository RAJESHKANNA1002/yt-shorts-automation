"""
Run this ONCE on your own computer to get your YouTube refresh token.
Requires client_secret.json in the repo root (download from Google Cloud Console).

    pip install google-auth-oauthlib
    python scripts/get_token.py

Copy the three printed values into GitHub Secrets:
    YOUTUBE_CLIENT_ID
    YOUTUBE_CLIENT_SECRET
    YOUTUBE_REFRESH_TOKEN
"""

import json
import os
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]

SECRET_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "client_secret.json")


def main():
    if not os.path.exists(SECRET_FILE):
        raise SystemExit(
            f"client_secret.json not found at {SECRET_FILE}\n"
            "Download it from Google Cloud Console first (see setup steps)."
        )

    flow = InstalledAppFlow.from_client_secrets_file(SECRET_FILE, scopes=SCOPES)
    creds = flow.run_local_server(port=0)

    print("\n=== COPY THESE INTO GITHUB SECRETS ===\n")
    print(f"YOUTUBE_CLIENT_ID={creds.client_id}")
    print(f"YOUTUBE_CLIENT_SECRET={creds.client_secret}")
    print(f"YOUTUBE_REFRESH_TOKEN={creds.refresh_token}")
    print("\n======================================\n")

    # Save locally so you can re-read them; do NOT commit this file.
    with open("token_output.json", "w") as f:
        json.dump(
            {
                "client_id": creds.client_id,
                "client_secret": creds.client_secret,
                "refresh_token": creds.refresh_token,
            },
            f,
            indent=2,
        )
    print("Also saved to token_output.json (keep this private, never commit it).")


if __name__ == "__main__":
    main()