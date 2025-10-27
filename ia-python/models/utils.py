import os
import json
import joblib
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)


def load_training_data(training_file: str = None) -> Tuple[List[str], List[str], List[str]]:
    if training_file is None:
        training_file = os.path.join(os.path.dirname(__file__), '..', 'training_data.json')
    
    try:
        with open(training_file, 'r', encoding='utf-8') as f:
            training_data = json.load(f)
        
        texts = [item['texto'] for item in training_data]
        categorias = [item['categoria'] for item in training_data]
        areas = [item['area'] for item in training_data]
        
        logger.info(f"Carregados {len(texts)} exemplos de treinamento do arquivo {training_file}")
        return texts, categorias, areas
        
    except FileNotFoundError:
        logger.error(f"Arquivo de dados de treinamento não encontrado: {training_file}")
        raise
    except json.JSONDecodeError as e:
        logger.error(f"Erro ao decodificar JSON do arquivo de treinamento: {e}")
        raise
    except Exception as e:
        logger.error(f"Erro ao carregar dados de treinamento: {e}")
        raise


def save_models(categoria_model, area_model, models_dir: str = 'models'):
    try:
        os.makedirs(models_dir, exist_ok=True)
        joblib.dump(categoria_model, os.path.join(models_dir, 'categoria_model.pkl'))
        joblib.dump(area_model, os.path.join(models_dir, 'area_model.pkl'))
        logger.info("Modelos salvos com sucesso!")
    except Exception as e:
        logger.error(f"Erro ao salvar modelos: {e}")


def load_models(models_dir: str = 'models'):
    try:
        categoria_path = os.path.join(models_dir, 'categoria_model.pkl')
        area_path = os.path.join(models_dir, 'area_model.pkl')
        
        if os.path.exists(categoria_path) and os.path.exists(area_path):
            categoria_model = joblib.load(categoria_path)
            area_model = joblib.load(area_path)
            logger.info("Modelos carregados com sucesso!")
            return categoria_model, area_model
        return None, None
    except Exception as e:
        logger.error(f"Erro ao carregar modelos: {e}")
        return None, None


def setup_logging(level: str = 'INFO'):
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
