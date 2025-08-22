import { NewName, Name } from '../schema';
export declare class NameRepository {
    create(nameData: Omit<NewName, 'id' | 'createdAt' | 'updatedAt'>): Promise<Name>;
    findById(id: number): Promise<Name | undefined>;
    findAll(): Promise<Name[]>;
}
//# sourceMappingURL=nameRepository.d.ts.map