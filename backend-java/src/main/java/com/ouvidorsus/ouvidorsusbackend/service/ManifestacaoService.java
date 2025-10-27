package com.ouvidorsus.ouvidorsusbackend.service;

import com.ouvidorsus.ouvidorsusbackend.dto.ClassificacaoRequest;
import com.ouvidorsus.ouvidorsusbackend.dto.ClassificacaoResponse;
import com.ouvidorsus.ouvidorsusbackend.dto.ManifestacaoResponse;
import com.ouvidorsus.ouvidorsusbackend.model.Manifestacao;
import com.ouvidorsus.ouvidorsusbackend.repository.ManifestacaoRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import java.util.List;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
@Slf4j
public class ManifestacaoService {
    
    private final ManifestacaoRepository manifestacaoRepository;
    private final RestTemplate restTemplate;
    
    @Value("${IA_SERVICE_URL:http://ia-python:5000}")
    private String iaServiceUrl;
    
    public ManifestacaoResponse classificarManifestacao(ClassificacaoRequest request) {
        log.info("Iniciando classificação da manifestação: {}", request.getTexto());
        
        try {
            ClassificacaoResponse classificacao = chamarServicoIA(request.getTexto());
            
            Manifestacao manifestacao = new Manifestacao();
            manifestacao.setTexto(request.getTexto());
            manifestacao.setCategoria(classificacao.getCategoria());
            manifestacao.setAreaResponsavel(classificacao.getAreaResponsavel());
            
            Manifestacao manifestacaoSalva = manifestacaoRepository.save(manifestacao);
            
            log.info("Manifestação classificada e salva com ID: {}", manifestacaoSalva.getId());
            
            return converterParaResponse(manifestacaoSalva);
            
        } catch (Exception e) {
            log.error("Erro ao classificar manifestação: {}", e.getMessage(), e);
            throw new RuntimeException("Erro ao classificar manifestação: " + e.getMessage(), e);
        }
    }
    
    public List<ManifestacaoResponse> listarManifestacoes() {
        log.info("Listando todas as manifestações");
        
        List<Manifestacao> manifestacoes = manifestacaoRepository.findAllByOrderByDataCriacaoDesc();
        
        return manifestacoes.stream()
                .map(this::converterParaResponse)
                .collect(Collectors.toList());
    }
    
    private ClassificacaoResponse chamarServicoIA(String texto) {
        log.info("Chamando serviço de IA em: {}", iaServiceUrl);
        
        try {
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            
            ClassificacaoRequest request = new ClassificacaoRequest(texto);
            HttpEntity<ClassificacaoRequest> entity = new HttpEntity<>(request, headers);
            
            String url = iaServiceUrl + "/classify";
            ResponseEntity<ClassificacaoResponse> response = restTemplate.exchange(
                    url,
                    HttpMethod.POST,
                    entity,
                    ClassificacaoResponse.class
            );
            
            log.info("Resposta do serviço de IA: {}", response.getBody());
            return response.getBody();
            
        } catch (Exception e) {
            log.error("Erro ao chamar serviço de IA: {}", e.getMessage(), e);
            throw new RuntimeException("Erro ao comunicar com o serviço de IA: " + e.getMessage(), e);
        }
    }
    
    private ManifestacaoResponse converterParaResponse(Manifestacao manifestacao) {
        ManifestacaoResponse response = new ManifestacaoResponse();
        response.setId(manifestacao.getId());
        response.setTexto(manifestacao.getTexto());
        response.setCategoria(manifestacao.getCategoria());
        response.setAreaResponsavel(manifestacao.getAreaResponsavel());
        response.setDataCriacao(manifestacao.getDataCriacao());
        return response;
    }
}
