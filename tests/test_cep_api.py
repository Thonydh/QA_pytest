# import requests

# def test_consulta_cep_valido():
#     # 1. Configura - Define o CEP da Praça da Sé (SP)
#     url = "https://viacep.com.br/ws/01001000/json/"
    
#     # 2. Executa - Manda a requisição GET
#     resposta = requests.get(url)
    
#     # 3. Valida (Asserts)
#     # Verifica se o site respondeu "OK" (Código 200)
#     assert resposta.status_code == 200
    
#     # Transforma a resposta em dicionário Python
#     dados = resposta.json()
    
#     # Verifica se o logradouro está correto
#     assert dados["logradouro"] == "Praça da Sé"
#     assert dados["uf"] == "SP"

# def test_consulta_cep_inexistente():
#     # CEP com formato válido (8 dígitos), mas que não existe
#     url = "https://viacep.com.br/ws/99999999/json/"
    
#     resposta = requests.get(url)
    
#     # A ViaCEP retorna 200 mesmo se não achar, mas manda um campo "erro": true
#     assert resposta.status_code == 200
#     dados = resposta.json()
    
#     # Verifica se a API avisou que deu erro
#     assert "erro" in dados