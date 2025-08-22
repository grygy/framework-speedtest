package com.speedtest.domain.model;

import jakarta.validation.constraints.*;

public class CreateNameRequest {

    @NotBlank(message = "Name is required")
    @Size(max = 100, message = "Name must be less than 100 characters")
    public String name;

    @NotBlank(message = "Birthdate is required")
    @Pattern(regexp = "^\\d{4}-\\d{2}-\\d{2}$", message = "Birthdate must be in YYYY-MM-DD format")
    public String birthdate;

    @NotBlank(message = "Email is required")
    @Email(message = "Invalid email format")
    @Size(max = 255, message = "Email must be less than 255 characters")
    public String email;

    @NotNull(message = "Age is required")
    @Min(value = 0, message = "Age must be positive")
    @Max(value = 150, message = "Age must be less than 150")
    public Integer age;

    @NotBlank(message = "City is required")
    @Size(max = 50, message = "City must be less than 50 characters")
    public String city;

    @NotBlank(message = "Country is required")
    @Size(max = 50, message = "Country must be less than 50 characters")
    public String country;

    @NotBlank(message = "Occupation is required")
    @Size(max = 100, message = "Occupation must be less than 100 characters")
    public String occupation;

    @NotBlank(message = "Phone is required")
    @Pattern(regexp = "^\\+?[\\d\\s\\-\\(\\)]+$", message = "Invalid phone number format")
    @Size(max = 20, message = "Phone must be less than 20 characters")
    public String phone;

    public Boolean isActive = true;

    // Default constructor
    public CreateNameRequest() {}

    // Constructor with all fields
    public CreateNameRequest(String name, String birthdate, String email, Integer age, 
                           String city, String country, String occupation, String phone, Boolean isActive) {
        this.name = name;
        this.birthdate = birthdate;
        this.email = email;
        this.age = age;
        this.city = city;
        this.country = country;
        this.occupation = occupation;
        this.phone = phone;
        this.isActive = isActive != null ? isActive : true;
    }
}
