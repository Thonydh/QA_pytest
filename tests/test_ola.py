# 
# i
import requests

def test_investigar_erro_403():
    url = "https://reqres.in/api/users"
    
    # TENTATIVA 1: Vamos tentar SEM headers (o ReqRes costuma aceitar 'pelado')
    # Às vezes, o User-Agent falso é o que ativa o bloqueio.
    
    novo_usuario = {
        "name": "Thony Debug",
        "job": "QA Investigador"
    }
    
    print("\n--- INICIANDO INVESTIGACAO ---")
    
    # Adicionando verify=False para ignorar problemas de SSL (comum em empresas)
    # Aviso: Isso gera um 'warning' no terminal, mas ajuda a testar.
    try:
        resposta = requests.post(url, json=novo_usuario, verify=False)
    except Exception as e:
        print(f"O Python nem conseguiu sair para a internet. Erro: {e}")
        return

    print(f"Status Code recebido: {resposta.status_code}")
    print("--- O QUE O SERVIDOR RESPONDEU ---")
    print(resposta.text)  # <--- AQUI ESTÁ A RESPOSTA DO MISTÉRIO
    print("----------------------------------")

    # O teste só passa se for 201, mas queremos ver o erro acima primeiro
    assert resposta.status_code == 201