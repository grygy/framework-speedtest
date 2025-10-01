import { z } from 'zod';

export const createNameSchema = z.object({
  name: z.string().min(1, 'Name is required').max(100, 'Name must be less than 100 characters'),
  birthdate: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Birthdate must be in YYYY-MM-DD format'),
  email: z.string().email('Invalid email format').max(255, 'Email must be less than 255 characters'),
  age: z.number().int('Age must be an integer').min(0, 'Age must be positive').max(150, 'Age must be less than 150'),
  city: z.string().min(1, 'City is required').max(50, 'City must be less than 50 characters'),
  country: z.string().min(1, 'Country is required').max(50, 'Country must be less than 50 characters'),
  occupation: z.string().min(1, 'Occupation is required').max(100, 'Occupation must be less than 100 characters'),
  phone: z.string().regex(/^\+?[\d\s\-\(\)]+$/, 'Invalid phone number format').max(20, 'Phone must be less than 20 characters'),
  isActive: z.boolean().default(true),
});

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
