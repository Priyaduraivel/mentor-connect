from flask import Flask, send_from_directory, session, jsonify, request, make_response
from flask_cors import CORS
import os
from pathlib import Path
from dotenv import load_dotenv
from firebase_init import initialize_firebase, get_auth, get_firestore
from calendar_auth import calendar_routes
from ai_integration import ai_routes
from auth import auth_routes
from db import test_connection as mongo_test_connection
from test.test_routes import test_routes
from chat import chat_routes
from ats import ats_routes
from cal import cal_routes

app = Flask(__name__, static_folder='../dist')

ROOT_DIR = Path(__file__).parent.parent

load_dotenv(ROOT_DIR / '.env')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

cors_origins_env = os.getenv('CORS_ORIGINS', '')
cors_origins = [o.strip() for o in cors_origins_env.split(',') if o.strip()]
if not cors_origins:
    cors_origins = [
        "http://localhost:5000",
        "http://127.0.0.1:5000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

CORS(app, resources={
    r"/*": {
        "origins": cors_origins,
        "supports_credentials": True
    }
})

# Secure session cookie settings
is_production = os.getenv('FLASK_ENV') == 'production'
app.config.update(
    SESSION_COOKIE_SECURE=is_production,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    PERMANENT_SESSION_LIFETIME=3600  # 60 minutes
)

initialize_firebase()
auth = get_auth()

# Register auth routes blueprint
app.register_blueprint(auth_routes, url_prefix='/api')
# Register test routes blueprint
app.register_blueprint(test_routes, url_prefix='/api/test')
# Register chat routes blueprint
app.register_blueprint(chat_routes, url_prefix='/api')
# Register calendar routes blueprint
app.register_blueprint(calendar_routes, url_prefix='/api')
# Register AI routes blueprint
app.register_blueprint(ai_routes, url_prefix='/api')
# Register ATS routes blueprint
app.register_blueprint(ats_routes, url_prefix='/api')
# Register cal routes blueprint
app.register_blueprint(cal_routes, url_prefix='/api')


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    
    # Check if index.html exists (production mode)
    if os.path.exists(os.path.join(app.static_folder, 'index.html')):
        return send_from_directory(app.static_folder, 'index.html')
        
    # Development mode fallback (when dist/ doesn't exist)
    return jsonify({
        "status": "online",
        "message": "Backend is running! (Frontend build not found - use 'npm run dev' for frontend)",
        "endpoints": {
            "test": "/api/test/session",
            "docs": "Check README.md"
        }
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    """Lightweight health check for non-Firebase services."""
    mongo_result = mongo_test_connection()
    openai_configured = bool(os.getenv('OPENAI_API_KEY'))
    cal_configured = bool(os.getenv('CAL_API_KEY')) and bool(os.getenv('CAL_CLIENT_ID')) and os.getenv('CAL_API_KEY') != 'your_cal_api_key'
    
    # Check Firebase status
    bypass_firebase = os.getenv("BYPASS_FIREBASE", "false").lower() in ("1", "true", "yes")
    firebase_status = "bypassed" if bypass_firebase else "configured"
    try:
        if not bypass_firebase and not get_auth():
             firebase_status = "failed"
    except Exception:
        firebase_status = "error"

    status = "ok" if mongo_result.get("status") == "success" else "degraded"
    
    return jsonify({
        "status": status,
        "services": {
            "mongo": mongo_result,
            "openai_configured": openai_configured,
            "cal_configured": cal_configured,
            "firebase": firebase_status
        },
        "config_tips": {
             "cal": "Set CAL_API_KEY and CAL_CLIENT_ID in .env if missing",
             "openai": "Set OPENAI_API_KEY in .env if missing"
        }
    }), 200 if status == "ok" else 503





if __name__ == '__main__':
   app.run(debug=True, host='0.0.0.0', port=5000) # remove debug=True for production
