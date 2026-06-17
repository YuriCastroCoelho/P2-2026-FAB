API de Produtos (Guia de Testes)
Pré-requisitos

    Docker e Docker Compose

    Python 3.10 ou superior

1. Instalação

Instale as dependências obrigatórias:

pip install -r requirements.txt

2. Iniciar o Banco de Dados de Teste

Os testes rodam de forma isolada em um container dedicado (porta 5434). Suba o banco antes de executar o Pytest:

docker-compose up -d db_test

(Não requerido) Verifique se o container está ativo:

docker-compose ps

3. Executando os Testes

Com o container db_test ativo, execute o comando na raiz do projeto:

pytest --cov=main -v

Opções úteis para o terminal:

    pytest --cov=main -v : Execução padrão com relatório de cobertura e status de cada teste.

    pytest -s : Exibe saídas de print() e logs diretamente no terminal.

    pytest --tb=short : Mostra um resumo simplificado apenas dos testes que falharem.

Saída esperada no terminal:

============================================================================ test session starts =================================
platform win32 -- Python 3.13.3, pytest-9.1.0, pluggy-1.6.0 -- C:\Users\Admin\Downloads\Denovo 2026\Fabricio\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Admin\Downloads\Denovo 2026\Fabricio
configfile: pytest.ini
plugins: anyio-4.14.0, asyncio-1.4.0, cov-7.1.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 13 items                                                                                                                                                           

tests/test_produtos.py::test_listar_banco_vazio PASSED                                                                                                                 [  7%]
tests/test_produtos.py::test_criar_produto PASSED                                                                                                                      [ 15%]
tests/test_produtos.py::test_produto_aparece_na_listagem PASSED                                                                                                        [ 23%]
tests/test_produtos.py::test_buscar_produto_por_id PASSED                                                                                                              [ 30%]
tests/test_produtos.py::test_buscar_produto_inexistente PASSED                                                                                                         [ 38%]
tests/test_produtos.py::test_deletar_produto PASSED                                                                                                                    [ 46%]
tests/test_produtos.py::test_deletar_e_confirmar_remocao PASSED                                                                                                        [ 53%]
tests/test_produtos.py::test_deletar_produto_inexistente PASSED                                                                                                        [ 61%]
tests/test_produtos.py::test_criar_produto_payload_invalido[payload_invalido0] PASSED                                                                                  [ 69%]
tests/test_produtos.py::test_criar_produto_payload_invalido[payload_invalido1] PASSED                                                                                  [ 76%]
tests/test_produtos.py::test_criar_produto_payload_invalido[payload_invalido2] PASSED                                                                                  [ 84%]
tests/test_produtos.py::test_criar_produto_payload_invalido[payload_invalido3] PASSED                                                                                  [ 92%]
tests/test_produtos.py::test_isolamento_banco_limpo PASSED                                                                                                             [100%]

============================================================================== tests coverage ========================================
______________________________________________________________ coverage: platform win32, python 3.13.3-final-0 ______________________________________________________________

Name      Stmts   Miss  Cover
-----------------------------
main.py      66      6    91%
-----------------------------
TOTAL        66      6    91%

============================================================================ 13 passed in 0.89s ===============================

Como o Isolamento Funciona (Resumo Prático)

A independência entre os testes é garantida automaticamente por uma fixture no arquivo conftest.py que executa três etapas a cada teste:

    Antes: Cria as tabelas do zero (Base.metadata.create_all).

    Durante: Substitui o banco de produção pelo de testes via app.dependency_overrides.

    Depois: Apaga todas as tabelas e dados (Base.metadata.drop_all), deixando o banco limpo para o próximo teste.