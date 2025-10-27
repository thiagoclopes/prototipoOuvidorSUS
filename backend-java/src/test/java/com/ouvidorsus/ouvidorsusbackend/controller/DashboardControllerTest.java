package com.ouvidorsus.ouvidorsusbackend.controller;

import com.ouvidorsus.ouvidorsusbackend.dto.DashboardResponse;
import com.ouvidorsus.ouvidorsusbackend.service.DashboardService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.web.servlet.MockMvc;

import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@WebMvcTest(DashboardController.class)
class DashboardControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private DashboardService dashboardService;

    @Test
    void obterEstatisticasDashboard_DeveRetornarEstatisticas() throws Exception {
        // Arrange
        Map<String, Long> categorias = new HashMap<>();
        categorias.put("Reclamação", 120L);
        categorias.put("Solicitação", 80L);
        categorias.put("Elogio", 30L);
        categorias.put("Denúncia", 20L);

        Map<String, Long> areas = new HashMap<>();
        areas.put("Farmácia", 100L);
        areas.put("Atendimento", 90L);
        areas.put("Infraestrutura", 60L);

        DashboardResponse.UltimaManifestacao ultimaManifestacao = new DashboardResponse.UltimaManifestacao(
                "5cc04afa-cb21-4ee3-8365-62442097c51d",
                "Fui hoje à UBS do meu bairro...",
                "Reclamação",
                "Farmácia",
                LocalDateTime.now()
        );

        DashboardResponse response = new DashboardResponse(
                250L,
                categorias,
                areas,
                List.of(ultimaManifestacao)
        );

        when(dashboardService.obterEstatisticas()).thenReturn(response);

        // Act & Assert
        mockMvc.perform(get("/api/dashboard"))
                .andExpect(status().isOk())
                .andExpect(content().contentType("application/json"))
                .andExpect(jsonPath("$.total").value(250))
                .andExpect(jsonPath("$.categorias.Reclamação").value(120))
                .andExpect(jsonPath("$.categorias.Solicitação").value(80))
                .andExpect(jsonPath("$.areas.Farmácia").value(100))
                .andExpect(jsonPath("$.ultimasManifestacoes[0].id").value("5cc04afa-cb21-4ee3-8365-62442097c51d"))
                .andExpect(jsonPath("$.ultimasManifestacoes[0].categoria").value("Reclamação"));
    }
}
