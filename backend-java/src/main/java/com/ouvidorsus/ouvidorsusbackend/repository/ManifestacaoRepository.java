package com.ouvidorsus.ouvidorsusbackend.repository;

import com.ouvidorsus.ouvidorsusbackend.model.Manifestacao;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ManifestacaoRepository extends JpaRepository<Manifestacao, String> {
    
    List<Manifestacao> findAllByOrderByDataCriacaoDesc();
}
