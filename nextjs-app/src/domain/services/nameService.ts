import { NameRepository } from '../../database/repositories/nameRepository';
import { CreateNameInput, NameResponse } from '../models/nameModel';
import { Name } from '../../database/schema';

export class NameService {
  private nameRepository: NameRepository;

  constructor() {
    this.nameRepository = new NameRepository();
  }

  async createName(nameData: CreateNameInput): Promise<NameResponse> {
    const result = await this.nameRepository.create(nameData);
    return this.mapToResponse(result);
  }

  async getNameById(id: number): Promise<NameResponse | null> {
    const result = await this.nameRepository.findById(id);
    return result ? this.mapToResponse(result) : null;
  }

  async getAllNames(): Promise<NameResponse[]> {
    const results = await this.nameRepository.findAll();
    return results.map(this.mapToResponse);
  }

  private mapToResponse(name: Name): NameResponse {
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
