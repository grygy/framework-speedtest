"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const cluster_1 = __importDefault(require("cluster"));
const cors_1 = __importDefault(require("cors"));
const express_1 = __importDefault(require("express"));
const helmet_1 = __importDefault(require("helmet"));
const nameRoutes_1 = __importDefault(require("./presentation/routes/nameRoutes"));
// Single CPU core configuration
if (cluster_1.default.isPrimary && process.env.NODE_ENV === 'production') {
    // Create only 1 worker (single CPU core)
    cluster_1.default.fork();
    cluster_1.default.on('exit', (worker, code, signal) => {
        console.log(`Worker ${worker.process.pid} died`);
        cluster_1.default.fork();
    });
}
else {
    // Worker process
    const app = (0, express_1.default)();
    const PORT = process.env.PORT || 3001;
    // Set thread pool size to 1 for single CPU core usage
    process.env.UV_THREADPOOL_SIZE = '1';
    // Middleware
    app.use((0, helmet_1.default)());
    app.use((0, cors_1.default)());
    app.use(express_1.default.json({ limit: '10mb' }));
    app.use(express_1.default.urlencoded({ extended: true }));
    // Routes
    app.use('/api', nameRoutes_1.default);
    // Health check endpoint
    app.get('/health', (req, res) => {
        res.status(200).json({ status: 'OK', timestamp: new Date().toISOString() });
    });
    // 404 handler
    app.use((req, res) => {
        res.status(404).json({ error: 'Route not found' });
    });
    // Start server
    app.listen(PORT, () => {
        console.log(`Express server running on port ${PORT} (Worker PID: ${process.pid})`);
        console.log(`Single CPU core mode enabled`);
    });
    // Graceful shutdown
    process.on('SIGTERM', () => {
        console.log('SIGTERM signal received: closing HTTP server');
        process.exit(0);
    });
}
exports.default = express_1.default;
//# sourceMappingURL=app.js.map