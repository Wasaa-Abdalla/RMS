import { useEffect, useState, useContext } from "react";
import { useParams } from "react-router-dom";
import { UserContext } from "../context/UserContext";

function ViewOneUser() {
  const { id } = useParams();
  const {
    singleUser,
    roles,
    fetchUserById,
    fetchRoles,
    addRoleToUser,
    removeRoleFromUser,
  } = useContext(UserContext);

  const [selectedRole, setSelectedRole] = useState("");

  useEffect(() => {
    fetchUserById(id);
    fetchRoles();
  }, [id, fetchUserById, fetchRoles]);

  const handleAddRole = () => {
    if (!selectedRole) return;
    addRoleToUser(id, selectedRole);
    setSelectedRole("");
  };

  const handleRemoveRole = (roleName) => {
    removeRoleFromUser(id, roleName);
  };

  if (!singleUser) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-600">Loading user...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center py-10">
      <section className="w-full max-w-3xl bg-white rounded-xl shadow-lg p-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">User Details</h1>

        {/* User Info */}
        <div className="space-y-4 mb-8">
          <p><span className="font-semibold">Username:</span> {singleUser.username}</p>
          <p><span className="font-semibold">Name:</span> {singleUser.fname} {singleUser.lname}</p>
          <p><span className="font-semibold">Email:</span> {singleUser.email}</p>
          <p><span className="font-semibold">User Type:</span> {singleUser.userType}</p>
        </div>

        {/* Roles Section */}
        <div>
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Roles</h2>
          {singleUser.roles.length > 0 ? (
            <ul className="list-disc list-inside mb-4">
              {singleUser.roles.map((role) => (
                <li key={role} className="flex justify-between items-center">
                  <span>{role}</span>
                  <button
                    onClick={() => handleRemoveRole(role)}
                    className="ml-4 px-3 py-1 text-sm rounded bg-red-600 text-white hover:bg-red-700"
                  >
                    Remove
                  </button>
                </li>
              ))}
            </ul>
          ) : (
            <p className="text-gray-600 mb-4">No roles assigned</p>
          )}

          {/* Add Role */}
          <div className="flex gap-2 items-center">
            <select
              value={selectedRole}
              onChange={(e) => setSelectedRole(e.target.value)}
              className="flex-1 rounded-md border border-gray-300 px-3 py-2 shadow-sm focus:border-indigo-600 focus:ring focus:ring-indigo-200 focus:ring-opacity-50"
            >
              <option value="">Select role</option>
              {roles.map((role) => (
                <option key={role.id} value={role.name}>
                  {role.name}
                </option>
              ))}
            </select>
            <button
              onClick={handleAddRole}
              className="px-4 py-2 rounded-md bg-indigo-600 text-white font-semibold hover:bg-indigo-700"
            >
              Add Role
            </button>
          </div>
        </div>
      </section>
    </div>
  );
}

export default ViewOneUser;
