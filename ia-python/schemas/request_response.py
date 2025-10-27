from pydantic import BaseModel
from typing import Dict, List, Tuple


class ClassificacaoRequest(BaseModel):
    texto: str


class ClassificacaoResponse(BaseModel):
    categoria: str
    areaResponsavel: str
    confidence: float


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool

    model_config = {
		'protected_namespaces': ()
	}


class ModelInfo(BaseModel):
    categoria_accuracy: float
    area_accuracy: float
    total_samples: int
    model_version: str

    model_config = {
		'protected_namespaces': ()
	}


class TrainingData(BaseModel):
    texto: str
    categoria: str
    area: str
