// src/pages/Customers.jsx
// Fetches customers from Flask on page load. Shows 3 states:
// loading, error, or the actual list.

import { useEffect, useState } from "react";
import DataService from "../api/DataService";
import Customer from "../models/Customer";
import "./Customers.css";

export default function Customers() {
  const [customers, setCustomers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    DataService.getCustomers()
      .then((res) => {
        const list = Array.isArray(res) ? res.map((c) => Customer.from(c)) : [];
        setCustomers(list);
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading customers...</p>;
  if (error) return <p className="error-text">Error: {error}</p>;
  if (customers.length === 0) return <p>No customers found.</p>;

  return (
    <div>
      <h2>Customers</h2>
      {customers.map((c) => (
        <div key={c.id} className="customer-card">
          <p className="customer-name">{c.name}</p>
          <p className="customer-detail">{c.email} — {c.accountType}</p>
          <p className="customer-balance">${c.balance}</p>
        </div>
      ))}
    </div>
  );
}