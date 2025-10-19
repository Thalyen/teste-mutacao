from codigo_principal.sistema_descontos import calcular_desconto_c1

def test_caminho_verdadeiro_com_desconto():
    assert calcular_desconto_c1(200) == 180.0

def test_caminho_falso_sem_desconto():
    assert calcular_desconto_c1(50) == 50.0