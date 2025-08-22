package com.speedtest.database.entity;

import java.time.LocalDateTime;

import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import io.quarkus.hibernate.reactive.panache.PanacheEntityBase;
import jakarta.persistence.*;
import jakarta.validation.constraints.*;

@Entity
@Table(name = "names")
public class Name extends PanacheEntityBase {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    public Integer id;

    @NotBlank(message = "Name is required")
    @Size(max = 100, message = "Name must be less than 100 characters")
    @Column(name = "name", nullable = false, length = 100)
    public String name;

    @NotBlank(message = "Birthdate is required")
    @Pattern(regexp = "^\\d{4}-\\d{2}-\\d{2}$", message = "Birthdate must be in YYYY-MM-DD format")
    @Column(name = "birthdate", nullable = false, length = 10)
    public String birthdate;

    @NotBlank(message = "Email is required")
    @Email(message = "Invalid email format")
    @Size(max = 255, message = "Email must be less than 255 characters")
    @Column(name = "email", nullable = false, length = 255)
    public String email;

    @NotNull(message = "Age is required")
    @Min(value = 0, message = "Age must be positive")
    @Max(value = 150, message = "Age must be less than 150")
    @Column(name = "age", nullable = false)
    public Integer age;

    @NotBlank(message = "City is required")
    @Size(max = 50, message = "City must be less than 50 characters")
    @Column(name = "city", nullable = false, length = 50)
    public String city;

    @NotBlank(message = "Country is required")
    @Size(max = 50, message = "Country must be less than 50 characters")
    @Column(name = "country", nullable = false, length = 50)
    public String country;

    @NotBlank(message = "Occupation is required")
    @Size(max = 100, message = "Occupation must be less than 100 characters")
    @Column(name = "occupation", nullable = false, length = 100)
    public String occupation;

    @NotBlank(message = "Phone is required")
    @Pattern(regexp = "^\\+?[\\d\\s\\-\\(\\)]+$", message = "Invalid phone number format")
    @Size(max = 20, message = "Phone must be less than 20 characters")
    @Column(name = "phone", nullable = false, length = 20)
    public String phone;

    @Column(name = "is_active", nullable = false)
    public Boolean isActive = true;

    @CreationTimestamp
    @Column(name = "created_at", nullable = false, updatable = false)
    public LocalDateTime createdAt;

    @UpdateTimestamp
    @Column(name = "updated_at", nullable = false)
    public LocalDateTime updatedAt;

    // Default constructor required by JPA
    public Name() {}

    // Constructor for creating new instances
    public Name(String name, String birthdate, String email, Integer age, 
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
