"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.NameService = void 0;
const nameRepository_1 = require("../../database/repositories/nameRepository");
class NameService {
    nameRepository;
    constructor() {
        this.nameRepository = new nameRepository_1.NameRepository();
    }
    async createName(nameData) {
        const result = await this.nameRepository.create(nameData);
        return this.mapToResponse(result);
    }
    async getNameById(id) {
        const result = await this.nameRepository.findById(id);
        return result ? this.mapToResponse(result) : null;
    }
    async getAllNames() {
        const results = await this.nameRepository.findAll();
        return results.map(this.mapToResponse);
    }
    mapToResponse(name) {
        return {
            id: name.id,
            name: name.name,
            birthdate: name.birthdate,
            email: name.email,
            age: name.age,
            city: name.city,
            country: name.country,
            occupation: name.occupation,
            phone: name.phone,
            isActive: name.isActive,
            createdAt: name.createdAt,
            updatedAt: name.updatedAt,
        };
    }
}
exports.NameService = NameService;
//# sourceMappingURL=nameService.js.map