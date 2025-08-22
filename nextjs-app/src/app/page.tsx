export default function Home() {
  return (
    <main style={{ padding: '20px' }}>
      <h1>Next.js Speed Test Application</h1>
      <p>This is a performance testing application.</p>
      <p>API Endpoints:</p>
      <ul>
        <li>POST /api/names - Create a new name</li>
        <li>GET /api/names - Get all names</li>
        <li>GET /api/names/[id] - Get a specific name</li>
      </ul>
    </main>
  )
}
