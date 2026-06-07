import { useEffect, useContext } from "react";
import { ClientContext } from "../context/ClientContext";
import { Table, TableBody, TableCell, TableHead, TableHeadCell, TableRow, Button } from "flowbite-react";
import { useNavigate } from "react-router-dom";

function ViewClients() {
  const { clients, fetchClients, deleteClient } = useContext(ClientContext);
  const navigate = useNavigate();

  useEffect(() => {
    fetchClients();
  }, [fetchClients]);

  const handleView = (id) => {
    navigate(`/view-client/${id}`);
  };

  const handleUpdate = (id) => {
    navigate(`/update-client/${id}`);
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center py-10">
      <section className="w-full max-w-7xl bg-white rounded-lg shadow-lg p-8">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold text-slate-900">RMS Clients</h1>
          <Button color="primary" size="lg" onClick={() => navigate("/add-client")}>
            + Add Client
          </Button>
        </div>

        <div className="overflow-x-auto">
          <Table hoverable>
            <TableHead className="bg-blue-900">
              <TableRow>
                <TableHeadCell className="text-lg text-white px-6 py-4">Client Name</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Email</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Client Type</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Document Number</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">City/Town</TableHeadCell>
                <TableHeadCell className="text-lg text-white px-6 py-4">Actions</TableHeadCell>
              </TableRow>
            </TableHead>
            <TableBody className="divide-y">
              {clients.map((client) => (
                <TableRow key={client.id} className="bg-gray-100">
                  <TableCell className="font-semibold text-black text-base py-4 px-6">{client.clientName}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{client.email}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{client.clientType}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{client.identificationDocumentNumber}</TableCell>
                  <TableCell className="text-base text-black py-4 px-6">{client.cityTown}</TableCell>
                  <TableCell className="flex gap-2 py-4 px-6">
                    <Button size="xs" color="primary" onClick={() => handleView(client.id)}>View</Button>
                    <Button size="xs" color="primary" onClick={() => handleUpdate(client.id)}>Update</Button>
                    <Button size="xs" color="failure" onClick={() => deleteClient(client.id)}>Delete</Button>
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

export default ViewClients;
