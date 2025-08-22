import cluster from 'cluster';
import cors from 'cors';
import express from 'express';
import helmet from 'helmet';
import nameRoutes from './presentation/routes/nameRoutes';

// Single CPU core configuration
if (cluster.isPrimary && process.env.NODE_ENV === 'production') {
  // Create only 1 worker (single CPU core)
  cluster.fork();
  
  cluster.on('exit', (worker, code, signal) => {
    console.log(`Worker ${worker.process.pid} died`);
    cluster.fork();
  });
} else {
  // Worker process
  const app = express();
  const PORT = process.env.PORT || 3001;

  // Set thread pool size to 1 for single CPU core usage
  process.env.UV_THREADPOOL_SIZE = '1';

  // Middleware
  app.use(helmet());
  app.use(cors());
  app.use(express.json({ limit: '10mb' }));
  app.use(express.urlencoded({ extended: true }));

  // Routes
  app.use('/api', nameRoutes);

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

export default express;
