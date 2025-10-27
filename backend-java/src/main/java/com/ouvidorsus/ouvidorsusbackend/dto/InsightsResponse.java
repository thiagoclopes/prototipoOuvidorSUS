package com.ouvidorsus.ouvidorsusbackend.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class InsightsResponse {
    private String insights;
    private int totalManifestacoes;
    private long tempoProcessamentoMs;
}
