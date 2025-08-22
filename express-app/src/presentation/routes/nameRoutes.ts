import { Router } from 'express';
import { NameController } from '../controllers/nameController';

const router = Router();
const nameController = new NameController();

// POST /api/names - Create a new name
router.post('/names', nameController.createName);

// GET /api/names/:id - Get a name by ID
router.get('/names/:id', nameController.getName);

// GET /api/names - Get all names
router.get('/names', nameController.getAllNames);

export default router;
