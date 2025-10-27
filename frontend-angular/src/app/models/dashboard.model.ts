export interface UltimaManifestacao {
  id: string;
  texto: string;
  categoria: string;
  areaResponsavel: string;
  dataCriacao: string;
}

export interface DashboardResponse {
  total: number;
  categorias: { [key: string]: number };
  areas: { [key: string]: number };
  ultimasManifestacoes: UltimaManifestacao[];
}

export interface CategoriaChartData {
  categoria: string;
  quantidade: number;
  porcentagem: number;
}

export interface AreaChartData {
  area: string;
  quantidade: number;
  porcentagem: number;
}

