import logging
from typing import Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

from .preprocess import TextPreprocessor
from .utils import load_training_data, save_models

logger = logging.getLogger(__name__)


class ModelTrainer:
    
    def __init__(self, model_version: str = "2.0.0"):
        self.model_version = model_version
        self.preprocessor = TextPreprocessor()
        self.categoria_model = None
        self.area_model = None
    
    def create_models(self):
        self.categoria_model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                ngram_range=(1, 2),
                min_df=1,
                max_df=0.8
            )),
            ('classifier', SVC(kernel='linear', probability=True, random_state=42))
        ])

        self.area_model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                ngram_range=(1, 2),
                min_df=1,
                max_df=0.8
            )),
            ('classifier', SVC(kernel='linear', probability=True, random_state=42))
        ])
    
    def train_models(self) -> Tuple[float, float]:
        logger.info("Treinando modelos de classificação...")

        texts, categorias, areas = load_training_data()
        
        X_train, X_test, y_cat_train, y_cat_test, y_area_train, y_area_test = train_test_split(
            texts, categorias, areas, 
            test_size=0.2, 
            random_state=42, 
            stratify=categorias
        )
        
        logger.info(f"Dados de treino: {len(X_train)} amostras")
        logger.info(f"Dados de teste: {len(X_test)} amostras")

        processed_train = self.preprocessor.preprocess_batch(X_train)

        self.create_models()
        
        self.categoria_model.fit(processed_train, y_cat_train)
        self.area_model.fit(processed_train, y_area_train)
        
        processed_test = self.preprocessor.preprocess_batch(X_test)
        categoria_pred = self.categoria_model.predict(processed_test)
        area_pred = self.area_model.predict(processed_test)
        
        categoria_acc = accuracy_score(y_cat_test, categoria_pred)
        area_acc = accuracy_score(y_area_test, area_pred)
        
        logger.info(f"Acurácia categoria (TESTE): {categoria_acc:.2f}")
        logger.info(f"Acurácia área (TESTE): {area_acc:.2f}")
 
        logger.info("=== Relatório de Classificação - Categoria ===")
        logger.info(classification_report(y_cat_test, categoria_pred))
        
        logger.info("=== Relatório de Classificação - Área ===")
        logger.info(classification_report(y_area_test, area_pred))
 
        save_models(self.categoria_model, self.area_model)
        
        return categoria_acc, area_acc
    
    def evaluate_models_with_split(self) -> Tuple[float, float, int]:
        try:
            texts, categorias, areas = load_training_data()
            
            X_train, X_test, y_cat_train, y_cat_test, y_area_train, y_area_test = train_test_split(
                texts, categorias, areas, 
                test_size=0.2, 
                random_state=42, 
                stratify=categorias
            )
            
            processed_test = self.preprocessor.preprocess_batch(X_test)
            categoria_pred = self.categoria_model.predict(processed_test)
            area_pred = self.area_model.predict(processed_test)
            
            categoria_acc = accuracy_score(y_cat_test, categoria_pred)
            area_acc = accuracy_score(y_area_test, area_pred)
            
            return categoria_acc, area_acc, len(texts)
            
        except Exception as e:
            logger.error(f"Erro ao avaliar modelos: {e}")
            raise
