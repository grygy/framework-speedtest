import { pgTable, serial, varchar, integer, boolean, timestamp } from 'drizzle-orm/pg-core';

export const names = pgTable('names', {
  id: serial('id').primaryKey(),
  name: varchar('name', { length: 100 }).notNull(),
  birthdate: varchar('birthdate', { length: 10 }).notNull(), // YYYY-MM-DD format
  email: varchar('email', { length: 255 }).notNull(),
  age: integer('age').notNull(),
  city: varchar('city', { length: 50 }).notNull(),
  country: varchar('country', { length: 50 }).notNull(),
  occupation: varchar('occupation', { length: 100 }).notNull(),
  phone: varchar('phone', { length: 20 }).notNull(),
  isActive: boolean('is_active').notNull().default(true),
  createdAt: timestamp('created_at').defaultNow().notNull(),
  updatedAt: timestamp('updated_at').defaultNow().notNull(),
});

export type Name = typeof names.$inferSelect;
export type NewName = typeof names.$inferInsert;
