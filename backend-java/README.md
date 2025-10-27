# OuvidorSUS Backend

Backend do sistema OuvidorSUS para classificação automática de manifestações usando inteligência artificial.

## 📋 Funcionalidades

- **Classificação de Manifestações**: Recebe texto de manifestação e retorna categoria e área responsável
- **Integração com IA**: Comunica com microserviço Python para classificação automática
- **Persistência**: Salva manifestações classificadas no banco PostgreSQL
- **API REST**: Endpoints para classificar e listar manifestações

## 🚀 Tecnologias

- **Java 17**
- **Spring Boot 3.5.6**
- **Spring Data JPA**
- **PostgreSQL**
- **Lombok**
- **Maven**

## 📦 Estrutura do Projeto

```
src/main/java/com/ouvidorsus/ouvidorsusbackend/
├── config/
│   └── RestTemplateConfig.java
├── controller/
│   └── ManifestacaoController.java
├── dto/
│   ├── ClassificacaoRequest.java
│   ├── ClassificacaoResponse.java
│   └── ManifestacaoResponse.java
├── model/
│   └── Manifestacao.java
├── repository/
│   └── ManifestacaoRepository.java
├── service/
│   └── ManifestacaoService.java
└── OuvidorSusBackendApplication.java
```

## 🔧 Configuração

### Variáveis de Ambiente

```bash
SPRING_DATASOURCE_URL=jdbc:postgresql://postgres:5432/ouvidorsus
SPRING_DATASOURCE_USERNAME=postgres
SPRING_DATASOURCE_PASSWORD=postgres
IA_SERVICE_URL=http://ia-python:5000
```

### application.properties

```properties
spring.application.name=ouvidorsus-backend
spring.datasource.url=${SPRING_DATASOURCE_URL}
spring.datasource.username=${SPRING_DATASOURCE_USERNAME}
spring.datasource.password=${SPRING_DATASOURCE_PASSWORD}
spring.datasource.driver-class-name=org.postgresql.Driver
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
```

## 🌐 Endpoints

### POST /api/classificar
Classifica uma manifestação usando IA.

**Request:**
```json
{
  "texto": "falta de medicamento na UBS Central"
}
```

**Response:**
```json
{
  "id": "uuid",
  "texto": "falta de medicamento na UBS Central",
  "categoria": "Reclamação",
  "areaResponsavel": "Farmácia",
  "dataCriacao": "2024-01-01T10:00:00"
}
```

### GET /api/manifestacoes
Lista todas as manifestações classificadas.

**Response:**
```json
[
  {
    "id": "uuid",
    "texto": "falta de medicamento na UBS Central",
    "categoria": "Reclamação",
    "areaResponsavel": "Farmácia",
    "dataCriacao": "2024-01-01T10:00:00"
  }
]
```

### GET /api/health
Verifica se o serviço está funcionando.

**Response:**
```
OuvidorSUS Backend está funcionando!
```

## 🐳 Docker

### Build da Imagem
```bash
docker build -t ouvidorsus-backend .
```

### Execução
```bash
docker run -p 8080:8080 \
  -e SPRING_DATASOURCE_URL=jdbc:postgresql://postgres:5432/ouvidorsus \
  -e SPRING_DATASOURCE_USERNAME=postgres \
  -e SPRING_DATASOURCE_PASSWORD=postgres \
  -e IA_SERVICE_URL=http://ia-python:5000 \
  ouvidorsus-backend
```

## 🧪 Testes

```bash
# Compilar
mvn clean compile

# Executar testes
mvn test

# Executar aplicação
mvn spring-boot:run
```

## 📊 Banco de Dados

### Tabela: manifestacoes

| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | UUID | Identificador único |
| texto | TEXT | Texto da manifestação |
| categoria | VARCHAR | Categoria classificada |
| areaResponsavel | VARCHAR | Área responsável |
| dataCriacao | TIMESTAMP | Data de criação |

## 🔗 Integração com IA

O serviço se comunica com o microserviço Python através do endpoint:
- **URL**: `${IA_SERVICE_URL}/classify`
- **Método**: POST
- **Content-Type**: application/json

**Request para IA:**
```json
{
  "texto": "falta de medicamento na UBS"
}
```

**Response da IA:**
```json
{
  "categoria": "Reclamação",
  "areaResponsavel": "Farmácia"
}
```
