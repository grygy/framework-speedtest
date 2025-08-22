import { Request, Response } from 'express';
import { NameService } from '../../domain/services/nameService';
import { createNameSchema } from '../../domain/models/nameModel';

export class NameController {
  private nameService: NameService;

  constructor() {
    this.nameService = new NameService();
  }

  createName = async (req: Request, res: Response): Promise<void> => {
    try {
      // Validate request body
      const validatedData = createNameSchema.parse(req.body);
      
      // Create name using service
      const result = await this.nameService.createName(validatedData);
      
      // Return response with ID
      res.status(200).json({ id: result.id });
    } catch (error: any) {
      if (error.name === 'ZodError') {
        res.status(400).json({ error: 'Validation failed', details: error.errors });
      } else {
        res.status(500).json({ error: 'Internal server error' });
      }
    }
  };

  getName = async (req: Request, res: Response): Promise<void> => {
    try {
      const id = parseInt(req.params.id);
      const result = await this.nameService.getNameById(id);
      
      if (result) {
        res.status(200).json(result);
      } else {
        res.status(404).json({ error: 'Name not found' });
      }
    } catch (error) {
      res.status(500).json({ error: 'Internal server error' });
    }
  };

  getAllNames = async (req: Request, res: Response): Promise<void> => {
    try {
      const results = await this.nameService.getAllNames();
      res.status(200).json(results);
    } catch (error) {
      res.status(500).json({ error: 'Internal server error' });
    }
  };
}
