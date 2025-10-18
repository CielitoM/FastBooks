package com.fastbooks.controller;

import com.fastbooks.model.Libro;
import com.fastbooks.model.Prestamo;
import com.fastbooks.model.Usuario;
import com.fastbooks.repository.LibroRepository;
import com.fastbooks.repository.PrestamoRepository;
import com.fastbooks.repository.UsuarioRepository;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/prestamos")
public class PrestamoController {

    @Autowired
    private PrestamoRepository prestamoRepo;
        @Autowired
    private LibroRepository libroRepo;  
    @Autowired
    private UsuarioRepository usuarioRepo; 


    @GetMapping
    public List<Prestamo> listarPrestamos() {
        return prestamoRepo.findAll();
    }

    @GetMapping("/{id}")
    public ResponseEntity<Prestamo> obtenerPrestamo(@PathVariable Long id) {
        return prestamoRepo.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    @PostMapping
    public ResponseEntity<?> crearPrestamo(@RequestBody Prestamo prestamo) {
        // Cargar libro desde la base de datos
        Optional<Libro> libroOpt = libroRepo.findById(prestamo.getLibro().getId());
        if (libroOpt.isEmpty()) {
            return ResponseEntity.badRequest().body("Error: Libro no encontrado");
        }

        Libro libro = libroOpt.get();

        // Cargar usuario desde la base de datos
        Optional<Usuario> usuarioOpt = usuarioRepo.findById(prestamo.getUsuario().getId());
        if (usuarioOpt.isEmpty()) {
            return ResponseEntity.badRequest().body("Error: Usuario no encontrado");
        }

        Usuario usuario = usuarioOpt.get();

        // Validación: libro no puede estar ya prestado
        boolean yaPrestado = prestamoRepo.findAll().stream()
                .anyMatch(p -> p.getLibro().getId().equals(libro.getId())
                        && p.getFechaDevolucion() == null);

        if (yaPrestado) {
            return ResponseEntity.badRequest()
                    .body("Error: El libro ya está prestado y no puede prestarse nuevamente.");
        }

        // Registrar fecha de préstamo automáticamente si no se envía
        if (prestamo.getFechaPrestamo() == null) {
            prestamo.setFechaPrestamo(LocalDate.now());
        }

        // Asignar las entidades cargadas
        prestamo.setLibro(libro);
        prestamo.setUsuario(usuario);

        // Cambiar estado del libro a prestado
        libro.setPrestado(true);
        libroRepo.save(libro);

        Prestamo guardado = prestamoRepo.save(prestamo);
        return ResponseEntity.ok(guardado);
    }


    @PutMapping("/{id}/devolver")
    public ResponseEntity<?> devolverPrestamo(@PathVariable Long id) {
        Optional<Prestamo> prestamoOpt = prestamoRepo.findById(id);
        if (prestamoOpt.isEmpty()) {
            return ResponseEntity.badRequest().body("Prestamo no encontrado");
        }

        Prestamo prestamo = prestamoOpt.get();

        // Validación: libro ya devuelto
        if (prestamo.getFechaDevolucion() != null) {
            return ResponseEntity.badRequest().body("Error: El libro ya fue devuelto");
        }

        prestamo.setFechaDevolucion(LocalDate.now());

        // Cambiar estado del libro a no prestado
        Libro libro = prestamo.getLibro();
        libro.setPrestado(false);
        libroRepo.save(libro);

        Prestamo actualizado = prestamoRepo.save(prestamo);
        return ResponseEntity.ok(actualizado);
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> eliminarPrestamo(@PathVariable Long id) {
        if (prestamoRepo.existsById(id)) {
            prestamoRepo.deleteById(id);
            return ResponseEntity.noContent().build();
        }
        return ResponseEntity.notFound().build();
    }
}
