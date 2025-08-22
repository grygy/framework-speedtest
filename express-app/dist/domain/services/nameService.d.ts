import { CreateNameInput, NameResponse } from '../models/nameModel';
export declare class NameService {
    private nameRepository;
    constructor();
    createName(nameData: CreateNameInput): Promise<NameResponse>;
    getNameById(id: number): Promise<NameResponse | null>;
    getAllNames(): Promise<NameResponse[]>;
    private mapToResponse;
}
//# sourceMappingURL=nameService.d.ts.map