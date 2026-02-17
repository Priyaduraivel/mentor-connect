import { initializeApp, getApp } from 'firebase/app';
import { getFirestore } from 'firebase/firestore';
import { getAuth } from 'firebase/auth';
import { getStorage } from 'firebase/storage';

// Your Firebase configuration
const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY || "AIzaSyDOlQpCooeW1SAAaUH2ZfyEL0lElFTOm5I",
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || "my-mentor-connect-a7a0d.firebaseapp.com",
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID || "my-mentor-connect-a7a0d",
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || "my-mentor-connect-a7a0d.firebasestorage.app",
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || "367630767126",
  appId: import.meta.env.VITE_FIREBASE_APP_ID || "1:367630767126:web:81817335017b9ac66e9137",
  measurementId: import.meta.env.VITE_FIREBASE_MEASUREMENT_ID || "G-SREZNNE3WF",
};

// Initialize Firebase
let app;
let db;
let auth;
let storage;

try {
  // Try to get existing app first
  app = getApp();
  console.log('Using existing Firebase app');
} catch (error) {
  // If no app exists, initialize a new one
  app = initializeApp(firebaseConfig);
  console.log('✅ Firebase initialized successfully');
  console.log('Firebase Project:', firebaseConfig.projectId);
}

// Get services from the app
db = getFirestore(app);
auth = getAuth(app);
storage = getStorage(app);

// Verify auth is initialized
if (!auth) {
  console.error('❌ Firebase Auth failed to initialize');
} else {
  console.log('✅ Firebase Auth initialized');
}

export { app, db, auth, storage };
