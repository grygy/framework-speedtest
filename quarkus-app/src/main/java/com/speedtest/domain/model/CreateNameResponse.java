package com.speedtest.domain.model;

public class CreateNameResponse {

    public Integer id;

    // Default constructor
    public CreateNameResponse() {}

    // Constructor with id
    public CreateNameResponse(Integer id) {
        this.id = id;
    }

    // Factory method
    public static CreateNameResponse of(Integer id) {
        return new CreateNameResponse(id);
    }
}
