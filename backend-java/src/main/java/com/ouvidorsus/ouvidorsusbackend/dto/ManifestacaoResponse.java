package com.ouvidorsus.ouvidorsusbackend.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ManifestacaoResponse {
    
    private String id;
    private String texto;
    private String categoria;
    private String areaResponsavel;
    private LocalDateTime dataCriacao;
}
