import { NextRequest, NextResponse } from 'next/server';
import { NameService } from '../../domain/services/nameService';
import { createNameSchema } from '../../domain/models/nameModel';

export class NameController {
  private nameService: NameService;

  constructor() {
    this.nameService = new NameService();
  }

  async createName(req: NextRequest): Promise<NextResponse> {
    try {
      const body = await req.json();
      
      // Validate request body
      const validatedData = createNameSchema.parse(body);
      
      // Create name using service
      const result = await this.nameService.createName(validatedData);
      
      // Return response with ID
      return NextResponse.json({ id: result.id }, { status: 200 });
    } catch (error: any) {
      if (error.name === 'ZodError') {
        return NextResponse.json({ error: 'Validation failed', details: error.errors }, { status: 400 });
      }
      return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
    }
  }

  async getName(id: number): Promise<NextResponse> {
    try {
      const result = await this.nameService.getNameById(id);
      
      if (result) {
        return NextResponse.json(result, { status: 200 });
      } else {
        return NextResponse.json({ error: 'Name not found' }, { status: 404 });
      }
    } catch (error) {
      return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
    }
  }

  async getAllNames(): Promise<NextResponse> {
    try {
      const results = await this.nameService.getAllNames();
      return NextResponse.json(results, { status: 200 });
    } catch (error) {
      return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
    }
  }
}
