from codigo_principal.sistema_descontos_avancado import calcular_desconto_c2

def test_condicao_preco_verdadeira_vip_falsa():
    assert calcular_desconto_c2(600, False) == 600

def test_condicao_preco_falsa_vip_verdadeira():
    assert calcular_desconto_c2(400, True) == 400

def test_condicao_preco_verdadeira_vip_verdadeira():
    assert calcular_desconto_c2(800, True) == 680

def test_condicao_preco_falsa_vip_falsa():
    assert calcular_desconto_c2(300, False) == 300