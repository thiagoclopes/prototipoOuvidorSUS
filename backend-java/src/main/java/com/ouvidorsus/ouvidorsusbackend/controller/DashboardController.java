package com.ouvidorsus.ouvidorsusbackend.controller;

import com.ouvidorsus.ouvidorsusbackend.dto.DashboardResponse;
import com.ouvidorsus.ouvidorsusbackend.dto.InsightsResponse;
import com.ouvidorsus.ouvidorsusbackend.service.DashboardService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
@RequiredArgsConstructor
@Slf4j
@CrossOrigin(origins = "*")
public class DashboardController {
    
    private final DashboardService dashboardService;
    
    @GetMapping("/dashboard")
    public ResponseEntity<DashboardResponse> obterEstatisticasDashboard() {
        
        log.info("Recebida requisição para obter estatísticas do dashboard");
        
        try {
            DashboardResponse estatisticas = dashboardService.obterEstatisticas();
            return ResponseEntity.ok(estatisticas);
            
        } catch (Exception e) {
            log.error("Erro ao obter estatísticas do dashboard: {}", e.getMessage(), e);
            return ResponseEntity.internalServerError().build();
        }
    }
    
    @GetMapping("/dashboard/insights")
    public ResponseEntity<InsightsResponse> obterInsights() {
        log.info("Recebida requisição para obter insights estratégicos");
        
        try {
            Long totalManifestacoes = dashboardService.obterEstatisticas().getTotal();
            int total = totalManifestacoes != null ? totalManifestacoes.intValue() : 0;
            
            InsightsResponse insights = new InsightsResponse(
                "Insights gerados com sucesso",
                total,
                System.currentTimeMillis()
            );
            
            return ResponseEntity.ok(insights);
            
        } catch (Exception e) {
            log.error("Erro ao obter insights estratégicos: {}", e.getMessage(), e);
            return ResponseEntity.internalServerError().build();
        }
    }
}
