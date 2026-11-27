import { useHealth } from "./hooks/useHealth";

export default function App() {
  const { data, error, loading } = useHealth();

  return (
    <main style={{ fontFamily: "monospace", padding: 24 }}>
      <h1>TRAINING LOG</h1>
      {loading && <p>Conectando...</p>}
      {error && <p>[ERROR] Sin conexión con la API: {error}</p>}
      {data && <p>[OK] API: {data.status} · BD: {data.database}</p>}
    </main>
  );
}