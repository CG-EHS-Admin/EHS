import axios from "axios";

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000"; // fallback for dev

const api = axios.create({
  baseURL: API_URL,
  headers: {
    "Content-Type": "application/json"
  }
});

// Example usage
export const fetchUsers = () => api.get("/users");
export const login = (credentials) => api.post("/api/auth/login", credentials);

export default api;
