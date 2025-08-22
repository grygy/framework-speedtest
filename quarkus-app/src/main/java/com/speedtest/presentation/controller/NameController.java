package com.speedtest.presentation.controller;

import java.util.Map;

import com.speedtest.domain.model.CreateNameRequest;
import com.speedtest.domain.service.NameService;

import io.smallrye.mutiny.Uni;
import jakarta.inject.Inject;
import jakarta.validation.Valid;
import jakarta.ws.rs.*;
import jakarta.ws.rs.core.MediaType;
import jakarta.ws.rs.core.Response;

@Path("/api/names")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class NameController {

    @Inject
    NameService nameService;

    /**
     * Create a new name
     * POST /api/names
     */
    @POST
    public Uni<Response> createName(@Valid CreateNameRequest request) {
        return nameService.createName(request)
            .map(result -> Response.ok(result).build())
            .onFailure()
            .recoverWithItem(throwable -> {
                // Log the error (in production, use proper logging)
                System.err.println("Error creating name: " + throwable.getMessage());
                return Response.status(Response.Status.INTERNAL_SERVER_ERROR)
                    .entity(Map.of("error", "Internal server error"))
                    .build();
            });
    }

    /**
     * Get name by ID
     * GET /api/names/{id}
     */
    @GET
    @Path("/{id}")
    public Uni<Response> getName(@PathParam("id") Integer id) {
        return nameService.getNameById(id)
            .map(nameResponse -> {
                if (nameResponse == null) {
                    return Response.status(Response.Status.NOT_FOUND)
                        .entity(Map.of("error", "Name not found"))
                        .build();
                }
                return Response.ok(nameResponse).build();
            })
            .onFailure()
            .recoverWithItem(throwable -> {
                System.err.println("Error getting name: " + throwable.getMessage());
                return Response.status(Response.Status.INTERNAL_SERVER_ERROR)
                    .entity(Map.of("error", "Internal server error"))
                    .build();
            });
    }

    /**
     * Get all names
     * GET /api/names
     */
    @GET
    public Uni<Response> getAllNames() {
        return nameService.getAllNames()
            .map(names -> Response.ok(names).build())
            .onFailure()
            .recoverWithItem(throwable -> {
                System.err.println("Error getting all names: " + throwable.getMessage());
                return Response.status(Response.Status.INTERNAL_SERVER_ERROR)
                    .entity(Map.of("error", "Internal server error"))
                    .build();
            });
    }
}
