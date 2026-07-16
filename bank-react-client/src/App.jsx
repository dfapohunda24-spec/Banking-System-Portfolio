// src/App.jsx
// Root component: renders the Header, then the page content below it.
import Header from "./components/Header";
import Customers from "./pages/Customers";
import "./App.css";

function App() {
  return (
    <div>
      <Header />
      <main className="page-container">
        <Customers />
      </main>
    </div>
  );
}

export default App;