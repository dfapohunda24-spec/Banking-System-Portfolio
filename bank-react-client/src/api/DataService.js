// src/api/DataService.js
// One place all API calls go through - points at your Flask backend.
const BASE_URL = "http://localhost:8080";

async function request(path, opts = {}) {
  const res = await fetch(`${BASE_URL}${path}`, opts);
  if (!res.ok) {
    const body = await res.text().catch(() => "");
    throw new Error(`HTTP ${res.status}: ${body}`);
  }
  return res.json();
}

const DataService = {
  getCustomers() {
    return request("/api/customers");
  },
  createCustomer(payload) {
    return request("/api/customers", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  },
};

export default DataService;