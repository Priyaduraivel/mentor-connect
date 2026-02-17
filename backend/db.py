# connection to MongoDB database and routes for adding and retrieving users
from pymongo import MongoClient
from pathlib import Path
from dotenv import load_dotenv
import os
from datetime import datetime, timezone
from bson.objectid import ObjectId

# Get the project root directory (parent of current file's directory)
ROOT_DIR = Path(__file__).parent.parent

load_dotenv(ROOT_DIR / '.env')

# Connect to MongoDB (local instance)
# Support both legacy and standard env var names
MONGO_URL = os.getenv('MONGODB_URI') or os.getenv('MONGO_URL') or 'mongodb://localhost:27017/'
client = MongoClient(MONGO_URL)
db = client['mentor_connect']  # Database name
users_collection = db['users']
mentors_collection = db['mentors']

def test_connection():
    """Test MongoDB connection and basic operations"""
    try:
        # Try a basic operation
        test_doc = {"test": "connection"}
        result = db['test'].insert_one(test_doc)
        db['test'].delete_one({"_id": result.inserted_id})
        
        return {
            "status": "success",
            "message": "Successfully connected to MongoDB"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Connection failed: {str(e)}"
        }

def add_user_to_db(user_data):
    """
    Add a new user to the database
    
    Args:
        user_data (dict): User information including id, name, and email
        
    Returns:
        dict: Status of the operation and document reference
    """
    # Validate required fields
    if 'id' not in user_data:
        return {'status': 'error', 'message': 'Missing required id field'}

    try:
        # Check if user already exists
        existing_user = users_collection.find_one({"id": user_data["id"]})
        
        if existing_user:
            return {
                "status": "error",
                "message": "User with this ID already exists"
            }
        
        # Add timestamp and userType
        user_data["created_at"] = datetime.now(timezone.utc)
        if "userType" not in user_data:
            user_data["userType"] = "mentee"
        
        # Insert the user document
        result = users_collection.insert_one(user_data)
        
        return {
            "status": "success",
            "id": user_data["id"]
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def add_mentor_to_db(user_data):
    """
    Add a new mentor to the database
    
    Args:
        user_data (dict): User information including name, email, and optional id
        
    Returns:
        dict: Status of the operation and document reference
    """
    try:
        # Generate a new ID if not provided
        if 'id' not in user_data:
            user_data['id'] = str(ObjectId())
            
        # Check if user already exists
        existing_user = users_collection.find_one({"id": user_data["id"]})
        if existing_user:
            return {
                "status": "error",
                "message": "User with this ID already exists"
            }
        
        # Add timestamp and userType
        user_data["created_at"] = datetime.now(timezone.utc)
        user_data["userType"] = "mentor"
        
        # Insert the user document
        result = users_collection.insert_one(user_data)
        
        return {
            "status": "success",
            "id": user_data["id"]
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def add_mentor_application(mentor_data):
    """Store mentor application in MongoDB."""
    try:
        mentor_data["created_at"] = datetime.now(timezone.utc)
        mentor_data["updated_at"] = datetime.now(timezone.utc)
        result = mentors_collection.insert_one(mentor_data)
        return {
            "status": "success",
            "id": str(result.inserted_id)
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def update_cal_user_id(user_id, cal_user_id):
    """
    Update user document with Cal.com user ID
    
    Args:
        user_id (str): User ID
        cal_user_id (str): Cal.com user ID
        
    Returns:
        dict: Status of the operation
    """
    try:
        user_doc = users_collection.find_one({"id": user_id})
        
        if not user_doc:
            return {
                "status": "error",
                "message": "User not found"
            }
            
        users_collection.update_one(
            {"id": user_id},
            {"$set": {'cal_user_id': cal_user_id}}
        )
        
        return {
            "status": "success",
            "message": "Cal.com ID updated successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def get_user_by_id(user_id):
    """Retrieve a user by their ID"""
    try:
        user_doc = users_collection.find_one({"id": user_id})
        
        if user_doc:
            user_data = dict(user_doc)
            user_data.pop('_id', None)  # Remove MongoDB internal ID
            return {"status": "success", "user": user_data}
        else:
            return {"status": "error", "message": "User not found"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def get_user_by_email(email):
    """Retrieve a user by their email"""
    try:
        user_doc = users_collection.find_one({"email": email})
        if user_doc:
            user_data = dict(user_doc)
            user_data.pop('_id', None)
            return {"status": "success", "user": user_data}
        else:
            return {"status": "error", "message": "User not found"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def verify_user_type(user_id, role):
    """
    Verify if a user exists and has the correct userType
    
    Args:
        user_id (str): User ID
        role (str): Expected role ('mentee' or 'mentor')
        
    Returns:
        dict: Status and user data if successful, error message if not
    """
    try:
        user_doc = users_collection.find_one({"id": user_id})
        
        if not user_doc:
            return {
                "status": "error",
                "message": "User not found in database"
            }
            
        user_data = dict(user_doc)
        user_data.pop('_id', None)  # Remove MongoDB internal ID
        
        if user_data.get('userType') != role:
            return {
                "status": "error",
                "message": f"User is not registered as a {role}"
            }
            
        return {
            "status": "success",
            "user": user_data
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
