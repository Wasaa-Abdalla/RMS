import { useState,useContext } from "react";
import { toast } from "react-hot-toast";
import { AuthContext } from "../context/AuthContext";

function Login() {
  const {login} = useContext(AuthContext)
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const formSubmit = (e) => {
    e.preventDefault();

    login(email, password)
  };

  return (
    // Full screen container with light background
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <section className="w-full max-w-md">
        <h1 className="text-3xl font-bold text-slate-900 mb-4">Login</h1>

        <form
          onSubmit={formSubmit}
          className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow"
        >
          <div>
            <label
              htmlFor="email"
              className="block text-sm font-medium text-slate-700"
            >
              Email
            </label>
            <input
              onChange={(e) => setEmail(e.target.value)}
              value={email}
              type="email"
              className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 outline-none focus:border-slate-900 focus:ring-2 focus:ring-slate-200"
              placeholder="you@example.com"
            />
          </div>

          <div>
            <label
              htmlFor="password"
              className="block text-sm font-medium text-slate-700"
            >
              Password
            </label>
            <input
              onChange={(e) => setPassword(e.target.value)}
              value={password}
              type="password"
              className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 outline-none focus:border-slate-900 focus:ring-2 focus:ring-slate-200"
              placeholder="Enter password"
            />
          </div>

          <button
            type="submit"
            className="w-full rounded-md bg-slate-900 px-4 py-2 text-sm font-semibold text-white hover:bg-slate-700"
          >
            Login
          </button>
        </form>
      </section>
    </div>
  );
}

export default Login;
