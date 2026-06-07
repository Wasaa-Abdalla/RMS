import { useEffect, useContext } from "react";
import { UserContext } from "../context/UserContext";
import { Table, TableBody, TableCell, TableHead, TableHeadCell, TableRow, Button } from "flowbite-react";
import { useNavigate } from "react-router-dom";

function ViewUsers() {
  const { users, fetchUsers, deleteUser } = useContext(UserContext);
  const navigate = useNavigate();

  useEffect(() => {
    fetchUsers();
  }, [fetchUsers]);

  const handleView = (id) => {
    navigate(`/view-user/${id}`);
  };

  const handleUpdate = (id) => {
    navigate(`/update-user/${id}`);
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center py-10">
      <section className="w-full max-w-7xl bg-white rounded-lg shadow-lg p-8">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold text-slate-900">RMS Users</h1>
          <Button color="primary" size="lg" onClick={() => navigate("/add-user")}>
            + Add User
          </Button>
        </div>

        <div className="overflow-x-auto">
          <Table hoverable>
            <TableHead className="bg-blue-900">
              <TableRow>
                <TableHeadCell className="text-lg text-white px-6 py-4">Username</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">First Name</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Last Name</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Email</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">User Type</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Actions</TableHeadCell>
              </TableRow>
            </TableHead>
            <TableBody className="divide-y">
              {users.map((user) => (
                <TableRow key={user.id} className="bg-gray-100">
                  <TableCell className="font-semibold text-black text-base py-4 px-6">{user.username}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{user.fname}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{user.lname}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{user.email}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{user.userType}</TableCell>
                  <TableCell className="flex gap-2 py-4 px-6">
                    <Button size="xs" color="primary" onClick={() => handleView(user.id)}>View</Button>
                    <Button size="xs" color="primary" onClick={() => handleUpdate(user.id)}>Update</Button>
                    <Button size="xs" color="failure" onClick={() => deleteUser(user.id)}>Delete</Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </div>
      </section>
    </div>
  );
}

export default ViewUsers;
