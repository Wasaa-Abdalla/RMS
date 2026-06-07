import { createContext, useState } from "react";
import { api_url } from "../config.json";
import { toast } from "react-hot-toast";
import axios from "axios";
import { useNavigate } from "react-router-dom";

export const ClientContext = createContext();

export const ClientProvider = ({ children }) => {
  const nav = useNavigate();
  const [clients, setClients] = useState([]);

  // Fetch all clients
  const fetchClients = async () => {
    try {
      const response = await axios.get(`${api_url}/clients`);
      setClients(response.data);
    } catch (err) {
      console.error("Failed to fetch clients", err);
      toast.error("Could not load clients");
    }
  };

  // Delete a client
  const deleteClient = async (id) => {
    if (window.confirm("Are you sure you want to delete this client?")) {
      try {
        await axios.delete(`${api_url}/clients/${id}`);
        setClients(clients.filter((client) => client.id !== id));
        toast.success("Client deleted successfully!");
      } catch (err) {
        console.error("Failed to delete client", err);
        toast.error("Failed to delete client");
      }
    }
  };

  const context_data = {
    clients,
    fetchClients,
    deleteClient,
  };

  return (
    <ClientContext.Provider value={context_data}>
      {children}
    </ClientContext.Provider>
  );
};
