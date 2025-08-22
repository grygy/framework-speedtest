"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.NameController = void 0;
const nameService_1 = require("../../domain/services/nameService");
const nameModel_1 = require("../../domain/models/nameModel");
class NameController {
    nameService;
    constructor() {
        this.nameService = new nameService_1.NameService();
    }
    createName = async (req, res) => {
        try {
            // Validate request body
            const validatedData = nameModel_1.createNameSchema.parse(req.body);
            // Create name using service
            const result = await this.nameService.createName(validatedData);
            // Return response with ID
            res.status(200).json({ id: result.id });
        }
        catch (error) {
            if (error.name === 'ZodError') {
                res.status(400).json({ error: 'Validation failed', details: error.errors });
            }
            else {
                res.status(500).json({ error: 'Internal server error' });
            }
        }
    };
    getName = async (req, res) => {
        try {
            const id = parseInt(req.params.id);
            const result = await this.nameService.getNameById(id);
            if (result) {
                res.status(200).json(result);
            }
            else {
                res.status(404).json({ error: 'Name not found' });
            }
        }
        catch (error) {
            res.status(500).json({ error: 'Internal server error' });
        }
    };
    getAllNames = async (req, res) => {
        try {
            const results = await this.nameService.getAllNames();
            res.status(200).json(results);
        }
        catch (error) {
            res.status(500).json({ error: 'Internal server error' });
        }
    };
}
exports.NameController = NameController;
//# sourceMappingURL=nameController.js.map