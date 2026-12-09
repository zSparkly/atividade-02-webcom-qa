import json
from pathlib import Path

ACCOUNT = ("Abra /login, preencha nome Ana QA e um e-mail inédito no formato "
           "webcom.qa.<datahora>@example.com e clique em Signup. No formulário, informe senha TesteWeb123, "
           "nome Ana, sobrenome QA, endereço 10 Example Street, país Canada, estado Ontario, cidade Ottawa, "
           "CEP K1A0B1 e telefone 6135550100. Clique em Create Account e Continue.")
ITEM = "Abra /product_details/1, ajuste a quantidade para 1, clique em Add to cart e depois em View Cart."
ANON = "Nova sessão em navegador, com carrinho vazio e sem autenticação."
CASES = [
 ("REG-01","Registrar conta com dados válidos",ANON,[(ACCOUNT,"Conta criada e sessão autenticada como Ana QA.")],True),
 ("REG-02","Rejeitar e-mail cadastrado","Sessão nova. Cadastre uma conta temporária conforme REG-01 e guarde seu e-mail.",[("Saia da conta, abra /login, informe nome Bruno QA e o e-mail da conta temporária em New User Signup. Clique Signup.","A página mostra Email Address already exist! e não abre um novo formulário de conta.")],True),
 ("REG-03","Rejeitar formato inválido",ANON,[("Em /login, informe Ana QA e ana-sem-arroba no formulário New User Signup. Clique Signup.","O campo de e-mail é marcado como inválido e o formulário de conta não abre.")],False),
 ("REG-04","Exigir senha no cadastro",ANON,[("Abra /login. Inicie cadastro com o nome e e-mail novo de REG-01. No formulário seguinte, preencha os dados de endereço de REG-01 e deixe a senha vazia. Clique Create Account.","O campo de senha é marcado como obrigatório e a confirmação de conta não aparece.")],False),
 ("PRO-01","Pesquisar Blue Top",ANON,[("Abra /products, digite Blue Top e acione a busca.","Searched Products contém Blue Top.")],True),
 ("PRO-02","Conferir detalhes de Blue Top",ANON,[("Em /products, abra View Product do Blue Top.","Detalhes exibem Blue Top, Rs. 500 e informação de categoria.")],True),
 ("PRO-03","Pesquisar termo sem correspondência",ANON,[("Em /products, pesquise xyzwebcom20261209.","A seção Searched Products abre sem produtos.")],False),
 ("PRO-04","Distinguir produtos pesquisados",ANON,[("Em /products, pesquise Men Tshirt e abra o resultado com esse nome.","O detalhe mostra Men Tshirt e um preço. Blue Top não é exibido como resultado dessa pesquisa.")],False),
 ("CAR-01","Adicionar uma unidade",ANON,[(ITEM,"Carrinho contém somente Blue Top, quantidade 1, preço e total Rs. 500.")],True),
 ("CAR-02","Adicionar três unidades",ANON,[("Abra /product_details/1, altere a quantidade para 3, clique Add to cart e View Cart.","A linha de Blue Top tem quantidade 3 e total Rs. 1500.")],True),
 ("CAR-03","Remover único item",ANON,[(ITEM,"Blue Top está no carrinho."),("Clique no X da linha Blue Top.","O carrinho exibe Cart is empty! e a linha desaparece.")],False),
 ("CAR-04","Adicionar dois produtos distintos",ANON,[(ITEM,"Blue Top aparece no carrinho."),("Abra /product_details/2, adicione uma unidade e clique View Cart.","O carrinho tem duas linhas, Blue Top e Men Tshirt, com uma unidade em cada.")],False),
 ("CHK-01","Finalizar compra simulada","Conta temporária criada com REG-01 e sessão autenticada.",[(ITEM,"Blue Top aparece no carrinho."),("Clique Proceed To Checkout. Confira 10 Example Street, clique Place Order, informe Ana QA, cartão de teste 4111111111111111, CVC 123, mês 12, ano 2030 e confirme.","O endereço de entrega aparece na revisão e, após o pagamento simulado, o site exibe confirmação do pedido.")],True),
 ("CHK-02","Solicitar login do visitante",ANON,[(ITEM,"Blue Top aparece no carrinho."),("Clique Proceed To Checkout.","O modal de checkout oferece Register / Login e não abre o pagamento.")],True),
 ("CHK-03","Conferir revisão do pedido","Conta temporária criada com REG-01 e sessão autenticada.",[(ITEM,"Blue Top aparece no carrinho."),("Clique Proceed To Checkout e confira a tela antes de Place Order.","O endereço de entrega contém Ana QA e 10 Example Street. A linha e o total do pedido refletem a unidade de Blue Top a Rs. 500.")],False),
 ("CHK-04","Exigir número de cartão","Conta temporária criada com REG-01 e sessão autenticada.",[(ITEM,"Blue Top aparece no carrinho."),("Abra Proceed To Checkout e Place Order. Preencha Ana QA, CVC 123, mês 12, ano 2030 e deixe o número do cartão vazio. Clique Pay and Confirm Order.","O campo de número do cartão é marcado como obrigatório e a confirmação não aparece.")],False),
]

if __name__ == "__main__":
    print(json.dumps(CASES, ensure_ascii=False, indent=2))
