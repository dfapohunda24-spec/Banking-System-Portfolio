// src/models/Customer.js
// Normalizes backend data into one consistent shape for the UI to use,
// regardless of whether the backend sends "_id" (MongoDB) or "id".
export default class Customer {
  constructor({ id = "", name = "", email = "", accountType = "", balance = 0 } = {}) {
    this.id = id;
    this.name = name;
    this.email = email;
    this.accountType = accountType;
    this.balance = balance;
  }

  static from(obj) {
    return new Customer({
      id: obj.id || obj._id || "",
      name: obj.name || "",
      email: obj.email || "",
      accountType: obj.accountType || "",
      balance: obj.balance || 0,
    });
  }
}