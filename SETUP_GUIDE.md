# Mentor Connect - Setup and Running Guide

## Prerequisites

Before running the project, ensure you have:
- **Node.js** (v16 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.8 or higher) - [Download](https://www.python.org/downloads/)
- **Git** - [Download](https://git-scm.com/downloads)

## Quick Start Guide

### Step 1: Environment Variables Setup

1. Copy the `.env.example` file to create your `.env` file:
   ```bash
   copy .env.example .env
   ```

2. Edit the `.env` file and add your actual values:
   - **SECRET_KEY**: Generate a random secret key for Flask sessions (you can use: `python -c "import secrets; print(secrets.token_hex(32))"`)
   - **OPENAI_API_KEY**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

### Step 2: Frontend Setup

The frontend dependencies are already installed. To verify or reinstall:

```bash
npm install
```

### Step 3: Backend Setup

The Python virtual environment and dependencies are already set up. To verify:

1. **Activate the virtual environment**:
   ```bash
   cd backend
   .\venv\Scripts\activate
   ```

2. **Verify dependencies** (optional):
   ```bash
   pip list
   ```

3. **If you need to reinstall dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Step 4: Running the Application

#### Option A: Run Frontend and Backend Separately (Recommended for Development)

**Terminal 1 - Backend Server:**
```bash
cd backend
.\venv\Scripts\activate
python server.py
```
The backend will run on `http://localhost:5000`

**Terminal 2 - Frontend Development Server:**
```bash
npm run dev
```
The frontend will run on `http://localhost:5173` (or another port if 5173 is busy)

#### Option B: Run with Docker (Production-like)

```bash
docker-compose up
```

This will start both frontend and backend services.

### Step 5: Access the Application

- **Frontend (Development)**: http://localhost:5173
- **Backend API**: http://localhost:5000
- **Backend API Test**: http://localhost:5000/api/test-connection

## Troubleshooting

### Backend Issues

1. **Port 5000 already in use**:
   - Change the port in `backend/server.py` (line 66)
   - Or stop the process using port 5000

2. **Firebase Authentication Error**:
   - Ensure `guideme-2c89d-firebase-adminsdk-nk9hq-00add1eee5.json` exists in the `backend` folder
   - Verify Firebase project configuration

3. **OpenAI API Error**:
   - Check your `.env` file has the correct `OPENAI_API_KEY`
   - Verify your OpenAI account has credits

### Frontend Issues

1. **Port already in use**:
   - Vite will automatically use the next available port
   - Or specify a port: `npm run dev -- --port 3000`

2. **Module not found errors**:
   - Delete `node_modules` and `package-lock.json`
   - Run `npm install` again

3. **CORS errors**:
   - Ensure backend CORS settings in `backend/server.py` include your frontend URL
   - Check `.env` CORS_ORIGINS configuration

## Project Structure

```
mentor-connect/
├── backend/           # Flask backend server
│   ├── server.py     # Main Flask application
│   ├── requirements.txt
│   └── venv/         # Python virtual environment
├── src/              # React frontend source code
├── public/           # Static assets
├── package.json      # Frontend dependencies
├── vite.config.js    # Vite configuration
└── .env              # Environment variables (create from .env.example)
```

## Development Tips

1. **Hot Reload**: Both frontend (Vite) and backend (Flask debug mode) support hot reload
2. **API Testing**: Use Postman or curl to test backend endpoints
3. **Logs**: Check terminal output for both frontend and backend logs
4. **Database**: Firebase Firestore is used for data storage

## Next Steps

- Configure Firebase project settings
- Set up GetStream for chat functionality
- Configure Cal.com for calendar bookings
- Add your OpenAI API key for AI features

## Need Help?

Check the main README.md for more details about the project features and technologies used.

