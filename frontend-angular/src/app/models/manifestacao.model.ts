export interface Manifestacao {
  id?: string;
  texto: string;
  categoria?: string;
  areaResponsavel?: string;
  dataCriacao?: Date;
}

export interface ClassificacaoRequest {
  texto: string;
}

export interface ClassificacaoResponse {
  categoria: string;
  areaResponsavel: string;
  id: string;
  texto: string;
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message?: string;
}
