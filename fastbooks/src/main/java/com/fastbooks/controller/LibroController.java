package com.fastbooks.controller;

import com.fastbooks.model.Libro;
import com.fastbooks.repository.LibroRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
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

    @GetMapping("/{id}")
    public ResponseEntity<Libro> getLibroPorId(@PathVariable Long id) {
        return libroRepo.findById(id)
                .map(libro -> ResponseEntity.ok(libro))
                .orElse(ResponseEntity.notFound().build());
    }

    @PutMapping("/{id}")
    public Libro actualizarLibro(@PathVariable Long id, @RequestBody Libro libroActualizado) {
        return libroRepo.findById(id)
                .map(libro -> {
                    libro.setTitulo(libroActualizado.getTitulo());
                    libro.setAutor(libroActualizado.getAutor());
                    libro.setPrestado(libroActualizado.isPrestado());
                    return libroRepo.save(libro);
                })
                .orElseThrow(() -> new RuntimeException("Libro no encontrado con id " + id));
    }

    @DeleteMapping("/{id}")
    public String eliminarLibro(@PathVariable Long id) {
        return libroRepo.findById(id)
                .map(libro -> {
                    libroRepo.delete(libro);
                    return "Libro eliminado con id " + id;
                })
                .orElseThrow(() -> new RuntimeException("Libro no encontrado con id " + id));
    }


}
