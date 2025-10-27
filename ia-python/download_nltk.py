#!/usr/bin/env python3
import nltk
import time
import sys

def download_nltk_data():
    try:
        nltk.data.find('tokenizers/punkt')
        print("Dados do NLTK já disponíveis")
        return True
    except LookupError:
        print("Baixando dados do NLTK...")
        
        for attempt in range(3):
            try:
                nltk.download('punkt', quiet=True)
                print("Dados do NLTK baixados com sucesso")
                return True
            except Exception as e:
                print(f"Tentativa {attempt + 1} falhou: {e}")
                if attempt < 2:
                    print("Aguardando 5 segundos antes da próxima tentativa...")
                    time.sleep(5)
        
        print("Falha ao baixar dados do NLTK após 3 tentativas")
        return False

if __name__ == "__main__":
    success = download_nltk_data()
    sys.exit(0 if success else 1)
