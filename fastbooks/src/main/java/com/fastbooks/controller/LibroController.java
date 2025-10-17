package com.ejemplo.fastbooks.controller;

import com.ejemplo.fastbooks.model.Libro;
import com.ejemplo.fastbooks.repository.LibroRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/libros")
public class LibroController {

    @Autowired
    private LibroRepository libroRepo;

    @GetMapping
    public List<Libro> getLibros() {
        return libroRepo.findAll();
    }

    @PostMapping
    public Libro crearLibro(@RequestBody Libro libro) {
        return libroRepo.save(libro);
    }
}
