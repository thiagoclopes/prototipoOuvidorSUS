package com.ouvidorsus.ouvidorsusbackend.model;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Entity
@Table(name = "manifestacoes")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Manifestacao {
    
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private String id;
    
    @Column(nullable = false, columnDefinition = "TEXT")
    private String texto;
    
    @Column(nullable = false)
    private String categoria;
    
    @Column(nullable = false)
    private String areaResponsavel;
    
    @Column(nullable = false)
    private LocalDateTime dataCriacao = LocalDateTime.now();
}
