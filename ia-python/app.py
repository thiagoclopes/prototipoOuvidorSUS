import uvicorn
import logging
from fastapi import FastAPI, HTTPException

from models.classifier import ClassificationService
from schemas.request_response import (
    ClassificacaoRequest, 
    ClassificacaoResponse, 
    HealthResponse, 
    ModelInfo
)
from models.utils import setup_logging

setup_logging('INFO')
logger = logging.getLogger(__name__)

app = FastAPI(
    title="OuvidorSUS IA Classification Service",
    description="Microserviço de IA para classificação automática de manifestações usando scikit-learn",
    version="2.0.0"
)

classification_service = ClassificationService()


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="ok",
        model_loaded=classification_service.categoria_model is not None
    )


@app.get("/model-info", response_model=ModelInfo)
async def model_info():
    try:
        categoria_acc, area_acc, total_samples = classification_service.evaluate_models_with_split()
        
        return ModelInfo(
            categoria_accuracy=categoria_acc,
            area_accuracy=area_acc,
            total_samples=total_samples,
            model_version=classification_service.model_version
        )
    except Exception as e:
        logger.error(f"Erro ao obter informações do modelo: {e}")
        raise HTTPException(status_code=500, detail="Erro ao obter informações do modelo")


@app.post("/classify", response_model=ClassificacaoResponse)
async def classify_manifestation(request: ClassificacaoRequest):
    try:
        if not request.texto or not request.texto.strip():
            raise HTTPException(
                status_code=400, 
                detail="Campo 'texto' é obrigatório e não pode estar vazio"
            )
        
        result = classification_service.classify_text(request.texto)
        
        return ClassificacaoResponse(
            categoria=result["categoria"],
            areaResponsavel=result["areaResponsavel"],
            confidence=result["confidence"]
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Erro interno na classificação: {str(e)}")
        raise HTTPException(status_code=500, detail="Erro interno do servidor")


@app.post("/retrain")
async def retrain_models():
    try:
        categoria_acc, area_acc = classification_service.train_models()
        return {
            "message": "Modelos retreinados com sucesso",
            "categoria_accuracy": categoria_acc,
            "area_accuracy": area_acc
        }
    except Exception as e:
        logger.error(f"Erro ao retreinar modelos: {e}")
        raise HTTPException(status_code=500, detail="Erro ao retreinar modelos")


@app.get("/")
async def root():
    return {
        "service": "OuvidorSUS IA Classification Service",
        "version": "2.0.0",
        "ml_framework": "scikit-learn",
        "endpoints": {
            "health": "/health",
            "classify": "/classify (POST)",
            "model-info": "/model-info",
            "retrain": "/retrain (POST)"
        }
    }


if __name__ == "__main__":
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=5000,
        log_level="info"
    )
