"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.names = void 0;
const pg_core_1 = require("drizzle-orm/pg-core");
exports.names = (0, pg_core_1.pgTable)('names', {
    id: (0, pg_core_1.serial)('id').primaryKey(),
    name: (0, pg_core_1.varchar)('name', { length: 100 }).notNull(),
    birthdate: (0, pg_core_1.varchar)('birthdate', { length: 10 }).notNull(), // YYYY-MM-DD format
    email: (0, pg_core_1.varchar)('email', { length: 255 }).notNull(),
    age: (0, pg_core_1.integer)('age').notNull(),
    city: (0, pg_core_1.varchar)('city', { length: 50 }).notNull(),
    country: (0, pg_core_1.varchar)('country', { length: 50 }).notNull(),
    occupation: (0, pg_core_1.varchar)('occupation', { length: 100 }).notNull(),
    phone: (0, pg_core_1.varchar)('phone', { length: 20 }).notNull(),
    isActive: (0, pg_core_1.boolean)('is_active').notNull().default(true),
    createdAt: (0, pg_core_1.timestamp)('created_at').defaultNow().notNull(),
    updatedAt: (0, pg_core_1.timestamp)('updated_at').defaultNow().notNull(),
});
//# sourceMappingURL=schema.js.map