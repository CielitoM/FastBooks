package com.fastbooks.controller;

import com.fastbooks.model.Prestamo;
import com.fastbooks.repository.PrestamoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/prestamos")
public class PrestamoController {

    @Autowired
    private PrestamoRepository prestamoRepo;

    @GetMapping
    public List<Prestamo> listarPrestamos() {
        return prestamoRepo.findAll();
    }

    @PostMapping
    public Prestamo crearPrestamo(@RequestBody Prestamo prestamo) {
        return prestamoRepo.save(prestamo);
    }
}
