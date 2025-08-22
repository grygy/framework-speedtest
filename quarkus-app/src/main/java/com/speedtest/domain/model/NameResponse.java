package com.speedtest.domain.model;

import java.time.LocalDateTime;

import com.fasterxml.jackson.annotation.JsonFormat;
import com.speedtest.database.entity.Name;

public class NameResponse {

    public Integer id;
    public String name;
    public String birthdate;
    public String email;
    public Integer age;
    public String city;
    public String country;
    public String occupation;
    public String phone;
    public Boolean isActive;
    
    @JsonFormat(pattern = "yyyy-MM-dd'T'HH:mm:ss.SSS'Z'")
    public LocalDateTime createdAt;
    
    @JsonFormat(pattern = "yyyy-MM-dd'T'HH:mm:ss.SSS'Z'")
    public LocalDateTime updatedAt;

    // Default constructor
    public NameResponse() {}

    // Constructor from entity
    public NameResponse(Name name) {
        this.id = name.id;
        this.name = name.name;
        this.birthdate = name.birthdate;
        this.email = name.email;
        this.age = name.age;
        this.city = name.city;
        this.country = name.country;
        this.occupation = name.occupation;
        this.phone = name.phone;
        this.isActive = name.isActive;
        this.createdAt = name.createdAt;
        this.updatedAt = name.updatedAt;
    }

    // Factory method to create from entity
    public static NameResponse from(Name name) {
        return new NameResponse(name);
    }
}
