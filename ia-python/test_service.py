import requests
import json
import time

def test_classification_service():
    base_url = "http://localhost:5000"
    
    print("Aguardando serviço inicializar...")
    time.sleep(5)
    
    print("\n=== Teste 1: Health Check ===")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Erro: {e}")
    
    print("\n=== Teste 2: Model Info ===")
    try:
        response = requests.get(f"{base_url}/model-info")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Erro: {e}")
    
    test_cases = [
        {
            "texto": "A farmácia da UBS está sem remédio para pressão alta",
            "expected_categoria": "Reclamação",
            "expected_area": "Farmácia"
        },
        {
            "texto": "Solicito agendamento de consulta médica",
            "expected_categoria": "Solicitação", 
            "expected_area": "Atendimento"
        },
        {
            "texto": "Parabéns pelo excelente atendimento médico",
            "expected_categoria": "Elogio",
            "expected_area": "Atendimento"
        },
        {
            "texto": "Denuncio irregularidade na farmácia",
            "expected_categoria": "Denúncia",
            "expected_area": "Farmácia"
        },
        {
            "texto": "O ar condicionado da UBS está quebrado",
            "expected_categoria": "Reclamação",
            "expected_area": "Infraestrutura"
        }
    ]
    
    print("\n=== Teste 3: Classificação de Exemplos ===")
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n--- Exemplo {i} ---")
        print(f"Texto: {test_case['texto']}")
        print(f"Esperado: {test_case['expected_categoria']} | {test_case['expected_area']}")
        
        try:
            response = requests.post(
                f"{base_url}/classify",
                json={"texto": test_case["texto"]},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Resultado: {result['categoria']} | {result['areaResponsavel']}")
                print(f"Confiança: {result['confidence']:.2f}")
                
                categoria_correct = result['categoria'] == test_case['expected_categoria']
                area_correct = result['areaResponsavel'] == test_case['expected_area']
                
                if categoria_correct and area_correct:
                    print("✅ Classificação CORRETA")
                else:
                    print("❌ Classificação INCORRETA")
            else:
                print(f"Erro HTTP: {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"Erro: {e}")
    
    print("\n=== Teste 4: Casos Extremos ===")
    
    edge_cases = [
        {"texto": "", "description": "Texto vazio"},
        {"texto": "   ", "description": "Texto apenas com espaços"},
        {"texto": "a", "description": "Texto muito curto"},
        {"texto": "Este é um texto muito longo que não contém palavras-chave específicas mas deveria ser classificado como reclamação por padrão quando não há indicadores claros de outras categorias", "description": "Texto longo sem palavras-chave"}
    ]
    
    for i, case in enumerate(edge_cases, 1):
        print(f"\n--- Caso Extremo {i}: {case['description']} ---")
        print(f"Texto: '{case['texto']}'")
        
        try:
            response = requests.post(
                f"{base_url}/classify",
                json={"texto": case["texto"]},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Resultado: {result['categoria']} | {result['areaResponsavel']}")
                print(f"Confiança: {result['confidence']:.2f}")
            elif response.status_code == 400:
                print(f"Erro esperado (400): {response.json()['detail']}")
            else:
                print(f"Erro HTTP: {response.status_code}")
                
        except Exception as e:
            print(f"Erro: {e}")

if __name__ == "__main__":
    test_classification_service()

