package com.speedtest.presentation.controller;

import java.util.List;
import java.util.Map;

import jakarta.validation.ConstraintViolation;
import jakarta.validation.ConstraintViolationException;
import jakarta.ws.rs.core.Response;
import jakarta.ws.rs.ext.ExceptionMapper;
import jakarta.ws.rs.ext.Provider;

@Provider
public class GlobalExceptionHandler implements ExceptionMapper<Exception> {

    @Override
    public Response toResponse(Exception exception) {
        
        // Handle validation errors
        if (exception instanceof ConstraintViolationException) {
            ConstraintViolationException cve = (ConstraintViolationException) exception;
            
            List<Map<String, String>> errors = cve.getConstraintViolations().stream()
                .map(violation -> Map.of(
                    "field", getFieldName(violation),
                    "message", violation.getMessage()
                ))
                .toList();
            
            return Response.status(Response.Status.BAD_REQUEST)
                .entity(Map.of(
                    "error", "Validation failed",
                    "details", errors
                ))
                .build();
        }
        
        // Handle other exceptions
        System.err.println("Unhandled exception: " + exception.getMessage());
        return Response.status(Response.Status.INTERNAL_SERVER_ERROR)
            .entity(Map.of("error", "Internal server error"))
            .build();
    }
    
    private String getFieldName(ConstraintViolation<?> violation) {
        String propertyPath = violation.getPropertyPath().toString();
        // Extract the field name from the property path
        String[] parts = propertyPath.split("\\.");
        return parts[parts.length - 1];
    }
}
