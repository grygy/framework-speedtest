/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    // Configure for single CPU core
    workerThreads: false,
    cpus: 1,
  },
  env: {
    UV_THREADPOOL_SIZE: '1',
  },
  // Optimize for performance testing
  poweredByHeader: false,
  compress: true,
}

module.exports = nextConfig
