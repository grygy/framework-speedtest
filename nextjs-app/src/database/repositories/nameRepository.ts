import { eq } from 'drizzle-orm';
import { db } from '../connection';
import { names, NewName, Name } from '../schema';

export class NameRepository {
  async create(nameData: Omit<NewName, 'id' | 'createdAt' | 'updatedAt'>): Promise<Name> {
    const [result] = await db.insert(names).values(nameData).returning();
    return result;
  }

  async findById(id: number): Promise<Name | undefined> {
    const [result] = await db.select().from(names).where(eq(names.id, id));
    return result;
  }

  async findAll(): Promise<Name[]> {
    return await db.select().from(names);
  }
}
