package com.ouvidorsus.ouvidorsusbackend.controller;

import com.ouvidorsus.ouvidorsusbackend.dto.DashboardResponse;
import com.ouvidorsus.ouvidorsusbackend.dto.InsightsResponse;
import com.ouvidorsus.ouvidorsusbackend.service.DashboardService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.web.servlet.MockMvc;

import java.util.HashMap;
import java.util.Map;

import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@WebMvcTest(DashboardController.class)
class InsightsControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private DashboardService dashboardService;

    @Test
    void testObterInsights_Success() throws Exception {
        Map<String, Long> categorias = new HashMap<>();
        categorias.put("Reclamação", 5L);
        
        Map<String, Long> areas = new HashMap<>();
        areas.put("Atendimento", 10L);
        
        DashboardResponse dashboardResponse = new DashboardResponse(25L, categorias, areas, null);
        
        when(dashboardService.obterEstatisticas()).thenReturn(dashboardResponse);

        mockMvc.perform(get("/api/dashboard/insights"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.totalManifestacoes").value(25));
    }
}
