// src/components/DashboardCard.jsx
export default function DashboardCard({ title, value, color }) {
  return (
    <div className={`p-6 rounded-lg shadow-md ${color} text-white`}>
      <h3 className="text-lg font-semibold">{title}</h3>
      <p className="text-3xl font-bold">{value}</p>
      <button className="mt-2 text-sm underline">View Details</button>
    </div>
  );
}
