export default function Home() {
  return (
    <main style={{ fontFamily: "system-ui", padding: "3rem" }}>
      <h1 style={{ fontSize: "2.5rem", marginBottom: "1rem" }}>
        Binance Frontend
      </h1>
      <p style={{ fontSize: "1.1rem" }}>
        Placeholder dashboard connected to
        <strong style={{ marginLeft: "0.5rem" }}>
          {process.env.NEXT_PUBLIC_BINANCE_BASE_URL ?? "(not configured)"}
        </strong>
      </p>
    </main>
  );
}
