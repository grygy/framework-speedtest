import { z } from 'zod';
export declare const createNameSchema: z.ZodObject<{
    name: z.ZodString;
    birthdate: z.ZodString;
    email: z.ZodString;
    age: z.ZodNumber;
    city: z.ZodString;
    country: z.ZodString;
    occupation: z.ZodString;
    phone: z.ZodString;
    isActive: z.ZodDefault<z.ZodBoolean>;
}, z.core.$strip>;
export type CreateNameInput = z.infer<typeof createNameSchema>;
export interface NameResponse {
    id: number;
    name: string;
    birthdate: string;
    email: string;
    age: number;
    city: string;
    country: string;
    occupation: string;
    phone: string;
    isActive: boolean;
    createdAt: Date;
    updatedAt: Date;
}
//# sourceMappingURL=nameModel.d.ts.map