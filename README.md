QA Automação — testes de login com Playwright

Portfólio de estudos de QA de Marcus Vinícius Montanari Jeronymo: testes automatizados de login escritos em Python com Playwright e pytest, sobre o site de treino Sauce Demo.

Sou formado em Ciências da Computação e estou cursando um tecnólogo em Inteligência Artificial na FMU. Este repositório registra, com código executável, o que venho estudando de QA: casos de teste, caminho feliz e caminho negativo.

Testes
Arquivo	O que verifica
test_login_valido.py	Login com credenciais válidas chega à página de produtos (inventory.html, título "Products"). É o caminho crítico: a tela que todo usuário atravessa para acessar o que quer.
test_login_invalido.py	Login com senha errada é recusado, o alerta genérico "Username and password do not match" aparece e o usuário continua na tela de login.
Por que o teste negativo importa

Testar só o login válido prova que a porta abre para quem tem a chave. O login inválido prova o outro lado: a porta continua fechada e silenciosa para quem não tem. A mensagem de erro genérica é uma decisão de segurança — se o sistema dissesse qual campo errou, usuário ou senha, ele ajudaria usuários mal-intencionados a ficar testando até descobrir o correto, por exemplo confirmando que um usuário existe. Por isso considero o teste negativo tão importante quanto o válido, talvez até mais.

Como rodar

Pré-requisitos: Python e Git instalados.

bash
python -m pip install pytest-playwright

python -m playwright install chromium

python -m pytest -v


Resultado esperado: 2 passed.

Tecnologias
- Python
- Playwright (via pytest-playwright)
- pytest
- Git e GitHub