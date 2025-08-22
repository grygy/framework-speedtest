import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import * as schema from './schema';

const connectionString = process.env.DATABASE_URL || 'postgres://testuser:testpass@localhost:5432/speedtest';

const client = postgres(connectionString, { 
  max: 1, // Single connection to limit resource usage
  idle_timeout: 20,
  connect_timeout: 10,
});

export const db = drizzle(client, { schema });
export { client };
