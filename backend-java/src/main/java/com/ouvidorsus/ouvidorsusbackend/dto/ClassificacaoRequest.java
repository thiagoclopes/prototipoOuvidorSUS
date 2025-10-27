package com.ouvidorsus.ouvidorsusbackend.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ClassificacaoRequest {
    
    @NotBlank(message = "O texto da manifestação é obrigatório")
    @Size(min = 10, max = 1000, message = "O texto deve ter entre 10 e 1000 caracteres")
    private String texto;
}
