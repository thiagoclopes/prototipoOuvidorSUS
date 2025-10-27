package com.ouvidorsus.ouvidorsusbackend.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;
import java.util.Map;
import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DashboardResponse {
    
    private Long total;
    private Map<String, Long> categorias;
    private Map<String, Long> areas;
    private List<UltimaManifestacao> ultimasManifestacoes;
    
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    public static class UltimaManifestacao {
        private String id;
        private String texto;
        private String categoria;
        private String areaResponsavel;
        private LocalDateTime dataCriacao;
    }
}
