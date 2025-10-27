import re
import nltk
from nltk.tokenize import word_tokenize
import logging
import time

logger = logging.getLogger(__name__)

def ensure_nltk_data():
    try:
        nltk.data.find('tokenizers/punkt')
        logger.info("Dados do NLTK já disponíveis")
        return True
    except LookupError:
        logger.info("Baixando dados do NLTK...")
        for attempt in range(3):
            try:
                nltk.download('punkt', quiet=True)
                logger.info("Dados do NLTK baixados com sucesso")
                return True
            except Exception as e:
                logger.warning(f"Tentativa {attempt + 1} falhou: {e}")
                if attempt < 2:
                    time.sleep(5)
        logger.error("Falha ao baixar dados do NLTK após 3 tentativas")
        return False

ensure_nltk_data()

class TextPreprocessor:
    
    def __init__(self):
        self.stop_words = {
            'a', 'ao', 'aos', 'aquela', 'aquelas', 'aquele', 'aqueles', 'aquilo', 'as', 'até', 'com', 'como', 'da', 'das', 'do', 'dos', 'e', 'ela', 'elas', 'ele', 'eles', 'em', 'entre', 'era', 'eram', 'essa', 'essas', 'esse', 'esses', 'esta', 'estamos', 'estas', 'estava', 'estavam', 'este', 'esteja', 'estejam', 'estejamos', 'estes', 'esteve', 'estive', 'estivemos', 'estiver', 'estivera', 'estiveram', 'estiverem', 'estivermos', 'estivesse', 'estivessem', 'estivéramos', 'estivéssemos', 'estou', 'está', 'estão', 'eu', 'foi', 'fomos', 'for', 'fora', 'foram', 'forem', 'formos', 'fosse', 'fossem', 'fui', 'fôramos', 'fôssemos', 'haja', 'hajam', 'hajamos', 'havemos', 'havia', 'hei', 'houve', 'houvemos', 'houver', 'houvera', 'houveram', 'houverei', 'houverem', 'houveremos', 'houveria', 'houveriam', 'houveríamos', 'houverá', 'houverão', 'houveríamos', 'houvesse', 'houvessem', 'houvéramos', 'houvéssemos', 'há', 'hão', 'isso', 'isto', 'já', 'lhe', 'lhes', 'mais', 'mas', 'me', 'mesmo', 'meu', 'meus', 'minha', 'minhas', 'muito', 'na', 'nas', 'nem', 'no', 'nos', 'nossa', 'nossas', 'nosso', 'nossos', 'num', 'numa', 'não', 'nós', 'o', 'os', 'ou', 'para', 'pela', 'pelas', 'pelo', 'pelos', 'por', 'qual', 'quando', 'que', 'quem', 'se', 'seja', 'sejam', 'sejamos', 'sem', 'ser', 'seria', 'seriam', 'será', 'serão', 'seríamos', 'seu', 'seus', 'só', 'sua', 'suas', 'são', 'são', 'também', 'te', 'tem', 'temos', 'tenha', 'tenham', 'tenhamos', 'tenho', 'ter', 'terei', 'teremos', 'teria', 'teriam', 'terá', 'terão', 'teríamos', 'teve', 'tinha', 'tinham', 'tive', 'tivemos', 'tiver', 'tivera', 'tiveram', 'tiverem', 'tivermos', 'tivesse', 'tivessem', 'tivéramos', 'tivéssemos', 'tu', 'tua', 'tuas', 'tém', 'tínhamos', 'um', 'uma', 'você', 'vocês', 'vos', 'à', 'às', 'éramos', 'éramos'
        }
    
    def simple_stem(self, word: str) -> str:
        if len(word) <= 3:
            return word
        
        suffixes = [
            'mente', 'ção', 'ções', 'dade', 'dades', 'idade', 'idades',
            'ismo', 'ismos', 'ista', 'istas', 'oso', 'osa', 'osos', 'osas',
            'inho', 'inha', 'inhos', 'inhas', 'eiro', 'eira', 'eiros', 'eiras',
            'al', 'ais', 'ar', 'ares', 'er', 'eres', 'ir', 'ires',
            'ando', 'endo', 'indo', 'ado', 'ido', 'ada', 'ida',
            'am', 'em', 'im', 'ão', 'ões', 'ã', 'ãs'
        ]
        
        for suffix in suffixes:
            if word.endswith(suffix) and len(word) > len(suffix) + 2:
                return word[:-len(suffix)]
        
        return word
    
    def preprocess_text(self, text: str) -> str:
        if not text:
            return ""
        
        text = text.lower()
        
        text = re.sub(r'[^a-zA-ZÀ-ÿ\s]', '', text)

        try:
            tokens = word_tokenize(text)
        except LookupError:
            logger.warning("NLTK punkt não disponível, usando tokenização simples")
            tokens = re.findall(r'\b\w+\b', text)

        processed_tokens = []
        for token in tokens:
            if token not in self.stop_words and len(token) > 2:
                stemmed_token = self.simple_stem(token)
                processed_tokens.append(stemmed_token)
        
        return ' '.join(processed_tokens)
    
    def preprocess_batch(self, texts: list) -> list:
        return [self.preprocess_text(text) for text in texts]
