# OuvidorSUS – Protótipo de Sistema de Ouvidoria Inteligente do SUS

## Visão Geral

O OuvidorSUS é um sistema completo de ouvidoria para o Sistema Único de Saúde (SUS) que utiliza inteligência artificial para classificar automaticamente manifestações dos cidadãos. O sistema é composto por três microsserviços principais que trabalham em conjunto para fornecer uma solução completa de gestão de manifestações.

## Como Executar

### Pré-requisitos
- Docker e Docker Compose
- Java 17 (para desenvolvimento local)
- Node.js 16+ (para desenvolvimento local)
- Python 3.8+ (para desenvolvimento local)

### Execução com Docker
```bash
# Na raiz do projeto
docker-compose up --build
```

### Acessos
- **Frontend:** http://localhost:4200
- **Backend API:** http://localhost:8080
- **Serviço IA:** http://localhost:5000
- **PostgreSQL:** localhost:5432

### Desenvolvimento Local

**Backend Java:**
```bash
cd backend-java
./mvnw spring-boot:run
```

**Frontend Angular:**
```bash
cd frontend-angular
npm install
ng serve
```

**Serviço IA Python:**
```bash
cd ia-python
pip install -r requirements.txt
python app.py
```

## Arquitetura do Sistema

O projeto utiliza uma arquitetura de microsserviços com os seguintes componentes:

- **Frontend Angular** (Porta 4200/80): Interface web responsiva
- **Backend Java Spring Boot** (Porta 8080): API REST e lógica de negócio
- **Serviço de IA Python** (Porta 5000): Classificação automática de manifestações
- **Banco PostgreSQL** (Porta 5432): Persistência de dados

## Microsserviços

### 1. Frontend Angular (`frontend-angular/`)

**Tecnologias:** Angular 16, Angular Material, Chart.js, TypeScript

**Funcionalidades:**
- Interface web moderna e responsiva
- Dashboard com visualizações estatísticas
- Formulário para submissão de manifestações
- Visualização de manifestações classificadas
- Página informativa sobre o sistema

**Principais Componentes:**
- `HomeComponent`: Página inicial com informações sobre o sistema
- `ManifestacoesComponent`: Interface para visualizar manifestações
- `DashboardComponent`: Painel com estatísticas e gráficos
- `SobreComponent`: Informações sobre o projeto

**Rotas:**
- `/` - Página inicial
- `/manifestacoes` - Lista de manifestações
- `/dashboard` - Painel estatístico
- `/insights` - Insights estratégicos
- `/sobre` - Informações sobre o sistema

**Serviços:**
- `DashboardService`: Comunicação com API para dados do dashboard
- `ManifestacaoService`: Gerenciamento de manifestações
- `InsightsService`: Busca de insights estratégicos

### 2. Backend Java Spring Boot (`backend-java/`)

**Tecnologias:** Spring Boot 3.5.6, Java 17, JPA/Hibernate, PostgreSQL, Lombok

**Funcionalidades:**
- API REST para gerenciamento de manifestações
- Integração com serviço de IA para classificação automática
- Dashboard com estatísticas e insights estratégicos
- Persistência de dados no PostgreSQL
- Validação de dados de entrada

**Principais Controllers:**
- `ManifestacaoController`: 
  - `POST /api/classificar` - Classifica uma manifestação usando IA
  - `GET /api/manifestacoes` - Lista todas as manifestações
  - `GET /api/health` - Health check do serviço

- `DashboardController`:
  - `GET /api/dashboard` - Estatísticas gerais do sistema
  - `GET /api/dashboard/insights` - Insights estratégicos baseados nos dados

**Serviços:**
- `ManifestacaoService`: Lógica de negócio para manifestações
- `DashboardService`: Geração de estatísticas e métricas

**Modelos:**
- `Manifestacao`: Entidade principal que representa uma manifestação
- DTOs para requisições e respostas da API

**Configurações:**
- `RestTemplateConfig`: Configuração para comunicação HTTP com outros serviços
- Conexão com PostgreSQL via JPA
- Integração com serviço de IA Python

### 3. Serviço de IA Python (`ia-python/`)

**Tecnologias:** FastAPI, scikit-learn, pandas, numpy, NLTK, spaCy

**Funcionalidades:**
- Classificação automática de manifestações por categoria e área responsável
- Treinamento e retreinamento de modelos de machine learning
- Avaliação de performance dos modelos
- Preprocessamento de texto com técnicas de NLP

**Endpoints da API:**
- `GET /health` - Status do serviço e modelos carregados
- `POST /classify` - Classifica texto de manifestação
- `GET /model-info` - Informações sobre performance dos modelos
- `POST /retrain` - Retreina os modelos com novos dados
- `GET /` - Informações gerais do serviço e endpoints disponíveis

**Componentes Principais:**
- `ClassificationService`: Serviço principal de classificação
- `TextPreprocessor`: Preprocessamento de texto (limpeza, normalização)
- `ModelTrainer`: Treinamento e avaliação de modelos
- `Classifier`: Lógica de classificação usando scikit-learn

**Modelos de ML:**
- Modelo para classificação por categoria
- Modelo para classificação por área responsável
- Utiliza algoritmos de machine learning do scikit-learn
- Suporte a retreinamento incremental

**Dependências Python:**
- FastAPI para API REST
- scikit-learn para machine learning
- pandas e numpy para manipulação de dados
- NLTK e spaCy para processamento de linguagem natural

## Banco de Dados

**PostgreSQL** é utilizado para persistir:
- Manifestações dos cidadãos
- Metadados de classificação
- Estatísticas e métricas do sistema

**Configuração:**
- Usuário: `ouvidor`
- Senha: `ouvidor123`
- Database: `ouvidordb`
- Porta: `5432`

## Docker e Orquestração

O sistema utiliza Docker Compose para orquestração dos microsserviços:

```yaml
services:
  backend-java:    # API Spring Boot
  ia-python:       # Serviço de IA
  frontend-angular: # Interface web
  postgres:        # Banco de dados
```

**Rede:** `ouvidorsus-net` (bridge)

**Volumes:** `postgres_data` para persistência do banco

## Fluxo de Funcionamento

1. **Submissão:** Usuário submete manifestação via frontend Angular
2. **Processamento:** Backend Java recebe a requisição e valida os dados
3. **Classificação:** Backend chama o serviço de IA Python para classificar automaticamente
4. **Persistência:** Manifestação classificada é salva no PostgreSQL
5. **Visualização:** Dados são apresentados no dashboard com estatísticas e insights estratégicos

## Funcionalidades Especiais

### Insights Estratégicos
O sistema oferece uma página dedicada de insights (`/insights`) que apresenta uma análise estratégica das manifestações, incluindo:
- Distribuição por categoria (Reclamações, Elogios, Sugestões, Denúncias, Solicitações)
- Distribuição por área responsável (Atendimento, Farmácia, Infraestrutura)
- Recomendações estratégicas baseadas nos dados coletados
- Métricas de tempo de processamento
- Total de manifestações analisadas

Esta funcionalidade utiliza dados simulados no frontend para demonstrar o potencial de análise do sistema, mantendo a arquitetura desacoplada e permitindo futura integração com serviços de análise avançada.