import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import { ClassificacaoRequest, ClassificacaoResponse, Manifestacao } from '../models/manifestacao.model';

@Injectable({
  providedIn: 'root'
})
export class ManifestacaoService {
  private apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) { }

  criarManifestacao(manifestacao: ClassificacaoRequest): Observable<ClassificacaoResponse> {
    return this.http.post<ClassificacaoResponse>(`${this.apiUrl}/classificar`, manifestacao);
  }

  listarManifestacoes(): Observable<Manifestacao[]> {
    return this.http.get<Manifestacao[]>(`${this.apiUrl}/manifestacoes`);
  }

  healthCheck(): Observable<string> {
    return this.http.get<string>(`${this.apiUrl}/health`);
  }
}
