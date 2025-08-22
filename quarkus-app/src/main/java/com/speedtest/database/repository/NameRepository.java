package com.speedtest.database.repository;

import java.util.List;

import com.speedtest.database.entity.Name;

import io.smallrye.mutiny.Uni;
import jakarta.enterprise.context.ApplicationScoped;

@ApplicationScoped
public class NameRepository {

    /**
     * Create a new name record
     */
    public Uni<Name> create(Name name) {
        return name.persist();
    }

    /**
     * Find a name by ID
     */
    public Uni<Name> findById(Integer id) {
        return Name.findById(id);
    }

    /**
     * Find all names
     */
    public Uni<List<Name>> findAll() {
        return Name.listAll();
    }

    /**
     * Check if a name exists by ID
     */
    public Uni<Boolean> existsById(Integer id) {
        return Name.findById(id).map(name -> name != null);
    }

    /**
     * Delete a name by ID
     */
    public Uni<Boolean> deleteById(Integer id) {
        return Name.deleteById(id);
    }

    /**
     * Count all names
     */
    public Uni<Long> count() {
        return Name.count();
    }
}
