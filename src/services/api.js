export const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:5000').replace(/\/$/, '');
const API_PREFIX = `${API_BASE_URL}/api`;

// Helper function for API calls
async function apiCall(endpoint, options = {}) {
  const url = `${API_PREFIX}${endpoint}`;
  const config = {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    credentials: 'include', // Important for cookies/sessions
  };

  try {
    const response = await fetch(url, config);
    const data = await response.json();
    
    if (!response.ok) {
      throw new Error(data.error || data.message || 'Request failed');
    }
    
    return { success: true, data };
  } catch (error) {
    console.error(`API Error (${endpoint}):`, error);
    return { success: false, error: error.message };
  }
}

// Authentication APIs
export const authAPI = {
  // Check if email exists
  checkEmail: async (email) => {
    return apiCall('/check-email', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  },

  // Sign up
  signup: async (name, email, password) => {
    return apiCall('/signup', {
      method: 'POST',
      body: JSON.stringify({ name, email, password }),
    });
  },

  // Login
  login: async (email, password, role) => {
    return apiCall('/login', {
      method: 'POST',
      body: JSON.stringify({ email, password, role }),
    });
  },

  // Google Signup
  googleSignup: async (idToken) => {
    return apiCall('/google_signup', {
      method: 'POST',
      body: JSON.stringify({ id_token: idToken }),
    });
  },

  // Google Login
  googleLogin: async (idToken) => {
    return apiCall('/google_login', {
      method: 'POST',
      body: JSON.stringify({ id_token: idToken }),
    });
  },

  // Facebook Signup
  facebookSignup: async (idToken) => {
    return apiCall('/facebook_signup', {
      method: 'POST',
      body: JSON.stringify({ id_token: idToken }),
    });
  },

  // Facebook Login
  facebookLogin: async (idToken) => {
    return apiCall('/facebook_login', {
      method: 'POST',
      body: JSON.stringify({ id_token: idToken }),
    });
  },

  // Get current user
  getCurrentUser: async () => {
    return apiCall('/current-user', {
      method: 'GET',
    });
  },

  // Logout
  logout: async () => {
    return apiCall('/logout', {
      method: 'POST',
    });
  },

  // Test connection
  testConnection: async () => {
    return apiCall('/test-connection', {
      method: 'GET',
    });
  },
};
