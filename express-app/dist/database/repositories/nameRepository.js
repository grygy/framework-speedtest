"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.NameRepository = void 0;
const drizzle_orm_1 = require("drizzle-orm");
const connection_1 = require("../connection");
const schema_1 = require("../schema");
class NameRepository {
    async create(nameData) {
        const [result] = await connection_1.db.insert(schema_1.names).values(nameData).returning();
        return result;
    }
    async findById(id) {
        const [result] = await connection_1.db.select().from(schema_1.names).where((0, drizzle_orm_1.eq)(schema_1.names.id, id));
        return result;
    }
    async findAll() {
        return await connection_1.db.select().from(schema_1.names);
    }
}
exports.NameRepository = NameRepository;
//# sourceMappingURL=nameRepository.js.map