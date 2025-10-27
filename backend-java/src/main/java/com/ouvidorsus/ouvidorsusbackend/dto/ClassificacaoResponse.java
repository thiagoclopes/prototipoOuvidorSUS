package com.ouvidorsus.ouvidorsusbackend.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ClassificacaoResponse {
    
    private String categoria;
    private String areaResponsavel;
}
