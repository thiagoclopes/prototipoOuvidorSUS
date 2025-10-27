import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_insights_endpoint():
    
    test_data = {
        "textos": [
            "Reclamo da demora no atendimento médico na UBS do centro",
            "Sugiro melhorar a infraestrutura do hospital municipal",
            "Elogio o atendimento da equipe de enfermagem",
            "Reclamo da falta de medicamentos na farmácia",
            "Sugiro ampliar o horário de funcionamento da UBS"
        ]
    }
    
    print("🧪 Testando endpoint de insights...")
    print(f"📊 Enviando {len(test_data['textos'])} manifestações para análise")
    
    try:
        response = requests.post(
            f"{BASE_URL}/insights",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        end_time = time.time()
        
        print(f"⏱️  Tempo de resposta: {end_time - start_time:.2f}s")
        print(f"📡 Status HTTP: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ SUCESSO! Insights gerados:")
            print("=" * 50)
            print(result["insights"])
            print("=" * 50)
        else:
            print(f"❌ ERRO: {response.status_code}")
            print(f"Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ ERRO: Não foi possível conectar ao microserviço")
        print("Certifique-se de que o microserviço está rodando em http://localhost:5000")
    except requests.exceptions.Timeout:
        print("❌ ERRO: Timeout na requisição")
    except Exception as e:
        print(f"❌ ERRO: {e}")

def test_health_endpoint():
    
    print("\n🏥 Testando endpoint de health check...")
    
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Serviço está funcionando: {result['status']}")
            print(f"🤖 Modelo carregado: {result['model_loaded']}")
        else:
            print(f"❌ ERRO: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ ERRO: Não foi possível conectar ao microserviço")
    except Exception as e:
        print(f"❌ ERRO: {e}")

def test_classify_endpoint():
    
    print("\n🔍 Testando endpoint de classificação...")
    
    test_data = {
        "texto": "Reclamo da demora no atendimento médico na UBS"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/classify",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Classificação realizada:")
            print(f"   Categoria: {result['categoria']}")
            print(f"   Área: {result['areaResponsavel']}")
            print(f"   Confiança: {result['confidence']:.2f}")
        else:
            print(f"❌ ERRO: {response.status_code}")
            
    except Exception as e:
        print(f"❌ ERRO: {e}")

if __name__ == "__main__":
    print("🚀 Iniciando testes do microserviço Python...")
    print(f"🌐 URL base: {BASE_URL}")
    
    test_health_endpoint()
    
    test_classify_endpoint()
    
    test_insights_endpoint()
    
    print("\n✨ Testes concluídos!")
