import { createContext, useState } from "react";
import { api_url } from "../config.json";
import { toast } from "react-hot-toast";
import axios from "axios";
import { useNavigate } from "react-router-dom";

export const UserContext = createContext();

export const UserProvider = ({ children }) => {
  const nav = useNavigate();
  const [userTypes, setUserTypes] = useState([]);
  const [users, setUsers] = useState([]);
  const [roles, setRoles] = useState([]);
  const [singleUser, setSingleUser] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  // Fetch user types
  const fetchUserTypes = async () => {
    try {
      const response = await axios.get(`${api_url}/user-types`);
      setUserTypes(response.data);
    } catch (err) {
      console.error("Failed to fetch user types", err);
      toast.error("Could not load user types");
    }
  };

  // Fetch all users
  const fetchUsers = async () => {
    try {
      const response = await axios.get(`${api_url}/users`);
      setUsers(response.data);
    } catch (err) {
      console.error("Failed to fetch users", err);
      toast.error("Could not load users");
    }
  };

  // Fetch single user by ID
  const fetchUserById = async (id) => {
    try {
      const response = await axios.get(`${api_url}/users/${id}`);
      setSingleUser(response.data);
    } catch (err) {
      console.error("Failed to fetch user", err);
      toast.error("Could not load user");
    }
  };

  // Fetch all roles
  const fetchRoles = async () => {
    try {
      const response = await axios.get(`${api_url}/roles`);
      setRoles(response.data);
    } catch (err) {
      console.error("Failed to fetch roles", err);
      toast.error("Could not load roles");
    }
  };

  // Add role to user
  const addRoleToUser = async (userId, roleName) => {
    try {
      await axios.post(`${api_url}/users/${userId}/roles`, { roleName });
      toast.success("Role added successfully!");
      fetchUserById(userId); // refresh user
    } catch (err) {
      console.error("Failed to add role", err);
      toast.error(err.response?.data?.error || "Failed to add role");
    }
  };

  // Remove role from user
  const removeRoleFromUser = async (userId, roleName) => {
    try {
      await axios.delete(`${api_url}/users/${userId}/roles/${roleName}`);
      toast.success("Role removed successfully!");
      fetchUserById(userId); // refresh user
    } catch (err) {
      console.error("Failed to remove role", err);
      toast.error(err.response?.data?.error || "Failed to remove role");
    }
  };

  // Delete a user
  const deleteUser = async (id) => {
    if (window.confirm("Are you sure you want to delete this user?")) {
      try {
        await axios.delete(`${api_url}/users/${id}`);
        setUsers(users.filter((user) => user.id !== id));
        toast.success("User deleted successfully!");
      } catch (err) {
        console.error("Failed to delete user", err);
        toast.error("Failed to delete user");
      }
    }
  };

  // Add user
  const addUser = async (formData, resetForm) => {
    setIsSubmitting(true);
    try {
      const response = await axios.post(`${api_url}/usersByAdmin`, formData);
      toast.success(response.data.success || "User added successfully!");
      resetForm();
      nav("/view-users");
    } catch (err) {
      console.error("Failed to add user", err);
      toast.error(err.response?.data?.error || "Failed to add user");
    } finally {
      setIsSubmitting(false);
    }
  };

  const context_data = {
    userTypes,
    users,
    roles,
    singleUser,
    fetchUserTypes,
    fetchUsers,
    fetchUserById,
    fetchRoles,
    addUser,
    deleteUser,
    addRoleToUser,
    removeRoleFromUser,
    isSubmitting,
  };

  return (
    <UserContext.Provider value={context_data}>
      {children}
    </UserContext.Provider>
  );
};
