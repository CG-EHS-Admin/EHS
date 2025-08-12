import axios from "axios";

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_URL,
  headers: {
    "Content-Type": "application/json"
  }
});

// Corrected login endpoint
export const fetchUsers = () => api.get("/api/users");
export const login = (credentials) => api.post("api/auth/login.html", credentials);

export default api;
