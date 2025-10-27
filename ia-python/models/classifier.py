import logging
from typing import Dict, Tuple
from .preprocess import TextPreprocessor
from .training import ModelTrainer
from .utils import load_models

logger = logging.getLogger(__name__)


class ClassificationService:
    
    def __init__(self):
        self.categoria_model = None
        self.area_model = None
        self.preprocessor = TextPreprocessor()
        self.trainer = ModelTrainer()
        self.model_version = "2.0.0"
        
        self.load_or_train_models()
    
    def load_or_train_models(self):
        categoria_model, area_model = load_models()
        
        if categoria_model is not None and area_model is not None:
            self.categoria_model = categoria_model
            self.area_model = area_model
            logger.info("Modelos carregados com sucesso!")
        else:
            logger.info("Modelos não encontrados, treinando novos...")
            self.train_models()
    
    def train_models(self) -> Tuple[float, float]:
        categoria_acc, area_acc = self.trainer.train_models()
        
        self.categoria_model = self.trainer.categoria_model
        self.area_model = self.trainer.area_model
        
        return categoria_acc, area_acc
    
    def classify_text(self, text: str) -> Dict[str, any]:
        if not text or not text.strip():
            raise ValueError("Texto não pode estar vazio")
 
        processed_text = self.preprocessor.preprocess_text(text)
 
        categoria_pred = self.categoria_model.predict([processed_text])[0]
        area_pred = self.area_model.predict([processed_text])[0]
 
        categoria_proba = self.categoria_model.predict_proba([processed_text])[0]
        area_proba = self.area_model.predict_proba([processed_text])[0]
 
        categoria_conf = max(categoria_proba)
        area_conf = max(area_proba)
        confidence = (categoria_conf + area_conf) / 2
        
        logger.info(f"Texto: '{text[:50]}...' | Categoria: {categoria_pred} | Área: {area_pred} | Confiança: {confidence:.2f}")
        
        return {
            "categoria": categoria_pred,
            "areaResponsavel": area_pred,
            "confidence": confidence
        }
    
    def evaluate_models_with_split(self) -> Tuple[float, float, int]:
        return self.trainer.evaluate_models_with_split()