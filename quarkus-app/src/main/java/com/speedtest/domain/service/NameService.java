package com.speedtest.domain.service;

import java.util.List;

import com.speedtest.database.entity.Name;
import com.speedtest.database.repository.NameRepository;
import com.speedtest.domain.model.CreateNameRequest;
import com.speedtest.domain.model.CreateNameResponse;
import com.speedtest.domain.model.NameResponse;

import io.smallrye.mutiny.Uni;
import jakarta.enterprise.context.ApplicationScoped;
import jakarta.inject.Inject;
import io.quarkus.hibernate.reactive.panache.common.WithTransaction;
import io.quarkus.hibernate.reactive.panache.common.WithSession;

@ApplicationScoped
public class NameService {

    @Inject
    NameRepository nameRepository;

    /**
     * Create a new name
     */
    @WithTransaction
    public Uni<CreateNameResponse> createName(CreateNameRequest request) {
        Name name = new Name(
            request.name,
            request.birthdate,
            request.email,
            request.age,
            request.city,
            request.country,
            request.occupation,
            request.phone,
            request.isActive
        );

        return nameRepository.create(name)
            .map(savedName -> CreateNameResponse.of(savedName.id));
    }

    /**
     * Get name by ID
     */
    @WithSession
    public Uni<NameResponse> getNameById(Integer id) {
        return nameRepository.findById(id)
            .map(name -> {
                if (name == null) {
                    return null;
                }
                return NameResponse.from(name);
            });
    }

    /**
     * Get all names
     */
    @WithSession
    public Uni<List<NameResponse>> getAllNames() {
        return nameRepository.findAll()
            .map(names -> names.stream()
                .map(NameResponse::from)
                .toList());
    }

    /**
     * Check if name exists by ID
     */
    @WithSession
    public Uni<Boolean> nameExists(Integer id) {
        return nameRepository.existsById(id);
    }

    /**
     * Get names count
     */
    @WithSession
    public Uni<Long> getNamesCount() {
        return nameRepository.count();
    }
}
