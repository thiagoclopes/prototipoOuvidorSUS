import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { ManifestacaoService } from '../../services/manifestacao.service';
import { ClassificacaoRequest, ClassificacaoResponse } from '../../models/manifestacao.model';

@Component({
  selector: 'app-manifestacoes',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './manifestacoes.component.html',
  styleUrls: ['./manifestacoes.component.css']
})
export class ManifestacoesComponent {
  manifestacao: { texto: string } = {
    texto: ''
  };

  isLoading = false;
  successMessage = '';
  errorMessage = '';
  resultado: ClassificacaoResponse | null = null;

  constructor(private manifestacaoService: ManifestacaoService) { }

  onSubmit() {
    if (!this.manifestacao.texto.trim()) {
      this.errorMessage = 'Por favor, digite sua manifestação.';
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';
    this.successMessage = '';
    this.resultado = null;

    const request: ClassificacaoRequest = {
      texto: this.manifestacao.texto
    };

    this.manifestacaoService.criarManifestacao(request).subscribe({
      next: (response) => {
        this.isLoading = false;
        this.successMessage = 'Manifestação enviada com sucesso!';
        this.resultado = response;
        this.manifestacao.texto = '';
      },
      error: (error) => {
        this.isLoading = false;
        this.errorMessage = 'Erro ao enviar manifestação. Tente novamente.';
        console.error('Erro:', error);
      }
    });
  }
}
