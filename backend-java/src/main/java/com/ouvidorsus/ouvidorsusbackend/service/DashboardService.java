package com.ouvidorsus.ouvidorsusbackend.service;

import com.ouvidorsus.ouvidorsusbackend.dto.DashboardResponse;
import com.ouvidorsus.ouvidorsusbackend.model.Manifestacao;
import com.ouvidorsus.ouvidorsusbackend.repository.ManifestacaoRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
@Slf4j
public class DashboardService {
    
    private final ManifestacaoRepository manifestacaoRepository;
    
    public DashboardResponse obterEstatisticas() {
        log.info("Obtendo estatísticas do dashboard");
        
        List<Manifestacao> manifestacoes = manifestacaoRepository.findAllByOrderByDataCriacaoDesc();
        
        Long total = (long) manifestacoes.size();
        
        Map<String, Long> categorias = manifestacoes.stream()
                .collect(Collectors.groupingBy(
                        Manifestacao::getCategoria,
                        Collectors.counting()
                ));

        Map<String, Long> areas = manifestacoes.stream()
                .collect(Collectors.groupingBy(
                        Manifestacao::getAreaResponsavel,
                        Collectors.counting()
                ));
  
        List<DashboardResponse.UltimaManifestacao> ultimasManifestacoes = manifestacoes.stream()
                .limit(5)
                .map(this::converterParaUltimaManifestacao)
                .collect(Collectors.toList());
        
        log.info("Estatísticas calculadas - Total: {}, Categorias: {}, Áreas: {}", 
                total, categorias.size(), areas.size());
        
        return new DashboardResponse(total, categorias, areas, ultimasManifestacoes);
    }
    
    private DashboardResponse.UltimaManifestacao converterParaUltimaManifestacao(Manifestacao manifestacao) {
        DashboardResponse.UltimaManifestacao ultimaManifestacao = new DashboardResponse.UltimaManifestacao();
        ultimaManifestacao.setId(manifestacao.getId());
        ultimaManifestacao.setTexto(manifestacao.getTexto());
        ultimaManifestacao.setCategoria(manifestacao.getCategoria());
        ultimaManifestacao.setAreaResponsavel(manifestacao.getAreaResponsavel());
        ultimaManifestacao.setDataCriacao(manifestacao.getDataCriacao());
        return ultimaManifestacao;
    }
}
