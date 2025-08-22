package com.speedtest;

import java.util.logging.Logger;

import io.quarkus.runtime.Startup;
import jakarta.enterprise.context.ApplicationScoped;

@ApplicationScoped
@Startup
public class Application {
    
    private static final Logger logger = Logger.getLogger(Application.class.getName());
    
    public void init() {
        logger.info("Quarkus speedtest application starting...");
        logger.info("Single CPU core mode enabled (event-loops-pool-size=1, worker-pool-size=1)");
        logger.info("API endpoints available:");
        logger.info("  POST /api/names - Create a new name");
        logger.info("  GET /api/names - Get all names");
        logger.info("  GET /api/names/{id} - Get name by ID");
        logger.info("  GET /health - Health check");
    }
}
