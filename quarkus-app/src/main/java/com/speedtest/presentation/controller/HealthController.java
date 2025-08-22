package com.speedtest.presentation.controller;

import java.time.Instant;
import java.util.Map;

import jakarta.ws.rs.GET;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;
import jakarta.ws.rs.core.Response;

@Path("/health")
@Produces(MediaType.APPLICATION_JSON)
public class HealthController {

    /**
     * Health check endpoint
     * GET /health
     */
    @GET
    public Response health() {
        return Response.ok(Map.of(
            "status", "OK",
            "timestamp", Instant.now().toString()
        )).build();
    }
}
