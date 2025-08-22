"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = require("express");
const nameController_1 = require("../controllers/nameController");
const router = (0, express_1.Router)();
const nameController = new nameController_1.NameController();
// POST /api/names - Create a new name
router.post('/names', nameController.createName);
// GET /api/names/:id - Get a name by ID
router.get('/names/:id', nameController.getName);
// GET /api/names - Get all names
router.get('/names', nameController.getAllNames);
exports.default = router;
//# sourceMappingURL=nameRoutes.js.map