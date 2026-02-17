# Initialize Firebase Admin SDK and return Firebase Auth and Firestore instances
import firebase_admin
from pathlib import Path
from firebase_admin import credentials, auth, firestore
import os
from dotenv import load_dotenv

# Get the project root directory (parent of current file's directory)
ROOT_DIR = Path(__file__).parent.parent

load_dotenv(ROOT_DIR / '.env')

def initialize_firebase():
    """Initialize Firebase Admin SDK if not already initialized"""
    try:
        # Check if Firebase is already initialized
        firebase_admin.get_app()
        return firebase_admin.get_app()
    except ValueError:
        # Check bypass flag
        bypass = os.getenv("BYPASS_FIREBASE", "false").lower() in ("1", "true", "yes")

        # Initialize Firebase if not already done
        # The service account JSON file is in the backend folder
        service_account_path = Path(__file__).parent / 'my-mentor-connect-a7a0d-firebase-adminsdk-fbsvc-05a49b3b4f.json'
        
        if service_account_path.exists():
            cred = credentials.Certificate(str(service_account_path))
        else:
            # Fallback to old file if new one doesn't exist
            old_file = Path(__file__).parent / 'guideme-2c89d-firebase-adminsdk-nk9hq-00add1eee5.json'
            if old_file.exists():
                cred = credentials.Certificate(str(old_file))
            elif bypass:
                print("WARNING: Firebase service account file not found. Running in BYPASS mode.")
                return None
            else:
                raise FileNotFoundError(
                    f"Firebase service account file not found. "
                    f"Expected: {service_account_path} or {old_file}"
                )

        # Initialize with your new storage bucket
        storage_bucket = os.getenv('FIREBASE_STORAGE_BUCKET', 'my-mentor-connect-a7a0d.firebasestorage.app')
        
        firebase_app = firebase_admin.initialize_app(cred, {
            'storageBucket': storage_bucket
        })
        
        return firebase_app

def get_auth():
    """Get Firebase Auth instance"""
    app = initialize_firebase()
    if app:
        return auth
    return None

def get_firestore():
    """Get Firestore instance"""
    app = initialize_firebase()
    if app:
        return firestore.client()
    return None