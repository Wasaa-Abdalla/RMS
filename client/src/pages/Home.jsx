import { useEffect, useState } from "react";
import axios from "axios";

function Home() {

  return (
    <section className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow">
      <h1 className="text-3xl font-bold text-slate-950">Here we go!</h1>
      <p className="mt-3 text-slate-700">
        Welcome to the E-Commerce App! Here’s what you can do:
      </p>

      <ul className="mt-4 space-y-3 list-disc list-inside text-slate-600">
        <li>
          Any <span className="font-semibold">logged in Customer</span> can view products by category, Add/remove items from cart
        </li>
        <li>
          Logged in Customers can place order and view order history
        </li>
        <li>
          Only the Admins can add new products,update and delete products.
        </li>
        <li>
          Register as an admin using this link "http://localhost:5173/registerAdmin"
        </li>
        <li>
          <span className="font-semibold">Enjoy my App</span>
        </li>
      </ul>
    </section>
  );
}
export default Home;
