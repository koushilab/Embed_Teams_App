import msal
import os
from flask import session, url_for, redirect
from dotenv import load_dotenv

load_dotenv()

# Required App Reg details:
# - Client ID
# - Client Secret
# - Tenant ID (or 'common')
# - Redirect URI (e.g. http://localhost:5000/callback)

def get_msal_app():
    return msal.ConfidentialClientApplication(
        os.getenv("CLIENT_ID"),
        authority=f"https://login.microsoftonline.com/{os.getenv('TENANT_ID', 'common')}",
        client_credential=os.getenv("CLIENT_SECRET"),
    )

def build_auth_url(scopes=None):
    if scopes is None:
        scopes = ["User.Read", "Chat.Read", "Chat.ReadWrite", "ChatMessage.Send"]
    return get_msal_app().get_authorization_request_url(
        scopes,
        redirect_uri=os.getenv("REDIRECT_URI")
    )

def get_token_from_code(auth_code, scopes=None):
    if scopes is None:
        scopes = ["User.Read", "Chat.Read", "Chat.ReadWrite", "ChatMessage.Send"]
    result = get_msal_app().acquire_token_by_authorization_code(
        auth_code,
        scopes=scopes,
        redirect_uri=os.getenv("REDIRECT_URI")
    )
    return result

def get_token_from_cache(scopes=None):
    # For simplicity in this POC, we check if token is in session
    # A real app would use a proper token cache (msal.SerializableTokenCache)
    token = session.get("access_token")
    return token
