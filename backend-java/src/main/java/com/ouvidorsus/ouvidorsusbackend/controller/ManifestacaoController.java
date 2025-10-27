package com.ouvidorsus.ouvidorsusbackend.controller;

import com.ouvidorsus.ouvidorsusbackend.dto.ClassificacaoRequest;
import com.ouvidorsus.ouvidorsusbackend.dto.ManifestacaoResponse;
import com.ouvidorsus.ouvidorsusbackend.service.ManifestacaoService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api")
@RequiredArgsConstructor
@Slf4j
@CrossOrigin(origins = "*")
public class ManifestacaoController {
    
    private final ManifestacaoService manifestacaoService;
    
    @PostMapping("/classificar")
    public ResponseEntity<ManifestacaoResponse> classificarManifestacao(
            @Valid @RequestBody ClassificacaoRequest request) {
        
        log.info("Recebida requisição para classificar manifestação: {}", request.getTexto());
        
        try {
            ManifestacaoResponse response = manifestacaoService.classificarManifestacao(request);
            return ResponseEntity.status(HttpStatus.CREATED).body(response);
            
        } catch (Exception e) {
            log.error("Erro ao processar classificação: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).build();
        }
    }
    
    @GetMapping("/manifestacoes")
    public ResponseEntity<List<ManifestacaoResponse>> listarManifestacoes() {
        
        log.info("Recebida requisição para listar manifestações");
        
        try {
            List<ManifestacaoResponse> manifestacoes = manifestacaoService.listarManifestacoes();
            return ResponseEntity.ok(manifestacoes);
            
        } catch (Exception e) {
            log.error("Erro ao listar manifestações: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).build();
        }
    }
    
    @GetMapping("/health")
    public ResponseEntity<String> healthCheck() {
        return ResponseEntity.ok("OuvidorSUS Backend está funcionando!");
    }
}
