import { drizzle } from "drizzle-orm/postgres-js";
import postgres from "postgres";
import { getEnv } from "@/lib/env";
import * as schema from "./schema";

/**
 * Cliente de BD único por proceso. En dev, Next recarga módulos: se cachea en
 * globalThis para no agotar conexiones.
 */
const globalForDb = globalThis as unknown as {
  __iqmxCrmSql?: ReturnType<typeof postgres>;
};

function createClient() {
  const env = getEnv();
  return postgres(env.DATABASE_URL, {
    max: 10,
    idle_timeout: 20,
    max_lifetime: 60 * 15,
    connect_timeout: 10,
    keep_alive: 30,
    onnotice: () => {},
    connection: {
      search_path: "crm, public",
      timezone: "UTC",
    },
  });
}

export function getSql() {
  if (!globalForDb.__iqmxCrmSql) globalForDb.__iqmxCrmSql = createClient();
  return globalForDb.__iqmxCrmSql;
}

let cachedDb: ReturnType<typeof drizzle<typeof schema>> | null = null;

export function getDb() {
  if (!cachedDb) cachedDb = drizzle(getSql(), { schema });
  return cachedDb;
}

export { schema };
