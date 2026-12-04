'''
CT002: Criação de Modelos de Ata

Objetivo: Permitir que o usuário possa cadastrar novos Modelos de Ata.

Requisitos: 
    - #25292 - Criação de Modelos de Ata

Ator:
    - Diretor
    - Administrador

Responsável:
    Artur da Silva Souza
'''


import unittest

from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# -------------------------------------------------------------------------
# CONFIGURAÇÕES E CLASSE BASE
# -------------------------------------------------------------------------

class BaseTest(unittest.TestCase):

    BASE_URL = "http://localhost:port"
    URL_MODELOS_ATA = f"{BASE_URL}/path"
    TIMEOUT = 10

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, self.TIMEOUT)
        self.driver.get(self.URL_MODELOS_ATA)

    def tearDown(self):
        self.driver.quit()

    # ---------------------------------------------------------------------
    # MÉTODOS AUXILIARES
    # ---------------------------------------------------------------------

    def encontrar(self, by, valor):
        return self.wait.until(
            EC.presence_of_element_located((by, valor))
        )

    def encontrar_visivel(self, by, valor):
        return self.wait.until(
            EC.visibility_of_element_located((by, valor))
        )

    def encontrar_clicavel(self, by, valor):
        return self.wait.until(
            EC.element_to_be_clickable((by, valor))
        )

    def clicar(self, by, valor):
        elemento = self.encontrar_clicavel(by, valor)
        elemento.click()
        return elemento

    def preencher(self, by, valor, texto):
        elemento = self.encontrar_visivel(by, valor)
        elemento.clear()
        elemento.send_keys(str(texto))
        return elemento

    def existe(self, by, valor):
        return len(self.driver.find_elements(by, valor)) > 0

    def obter_texto(self, by, valor):
        return self.encontrar_visivel(by, valor).text

    def obter_modelos(self):
        return self.driver.find_elements(
            By.CSS_SELECTOR,
            "[data-testid='modelo-ata-item']"
        )

    def obter_campos_variaveis(self):
        return self.driver.find_elements(
            By.CSS_SELECTOR,
            "[data-testid='campo-variavel']"
        )

    def obter_valor(self, elemento, atributo):
        return elemento.get_attribute(atributo)

    def selecionar_radio(self, valor):
        radio = self.encontrar(
            By.CSS_SELECTOR,
            f"input[type='radio'][value='{valor}']"
        )

        if not radio.is_selected():
            radio.click()

        return radio

    def verificar_data(self, data_texto, data_minima, data_maxima):
        data = datetime.strptime(data_texto, "%d/%m/%Y").date()

        if data_minima:
            self.assertGreaterEqual(
                data,
                datetime.strptime(data_minima, "%d/%m/%Y").date()
            )

        if data_maxima:
            self.assertLessEqual(
                data,
                datetime.strptime(data_maxima, "%d/%m/%Y").date()
            )

    # ---------------------------------------------------------------------
    # MÉTODOS AUXILIARES DE VERIFICAÇÃO
    # ---------------------------------------------------------------------

    def verificar_elementos(self, elementos, by=By.ID):
        for elemento in elementos:
            self.assertTrue(
                self.existe(by, elemento),
                f"Elemento não encontrado: {elemento}"
            )

    def verificar_valor(self, by, seletor, valor_esperado):
        self.assertEqual(
            self.encontrar(by, seletor).get_attribute("value"),
            str(valor_esperado)
        )

    def verificar_mensagem(self, seletor):
        mensagem = self.encontrar_visivel(
            By.CSS_SELECTOR,
            seletor
        )

        self.assertTrue(mensagem.is_displayed())
        return mensagem

    def verificar_pagina(self):
        self.assertEqual(
            self.driver.current_url,
            self.URL_MODELOS_ATA
        )

    def verificar_listagem(self):
        self.assertTrue(
            self.existe(
                By.CSS_SELECTOR,
                "[data-testid='lista-modelos-ata']"
            )
        )

    # ---------------------------------------------------------------------
    # MÉTODOS AUXILIARES DE FILTROS
    # ---------------------------------------------------------------------

    def preencher_filtros(self, filtros):
        for campo, valor in filtros.items():
            self.preencher(By.ID, campo, valor)

    def verificar_filtros(self, filtros):
        for campo, valor in filtros.items():
            self.verificar_valor(By.ID, campo, valor)

    def aplicar_filtros(self):
        self.clicar(By.ID, "btn-aplicar-filtros")

    def filtrar_status(self, status):
        self.encontrar_visivel(
            By.ID,
            "filtro-status"
        ).send_keys(status)

        self.aplicar_filtros()

    # ---------------------------------------------------------------------
    # MÉTODOS AUXILIARES DO FORMULÁRIO
    # ---------------------------------------------------------------------

    def abrir_formulario_modelo(self):
        self.clicar(By.ID, "btn-criar-modelo-ata")

        self.encontrar_visivel(
            By.ID,
            "popup-modelo-ata"
        )

    def verificar_formulario_modelo(self):
        self.verificar_elementos([
            "sessao-cabecalho",
            "sessao-variaveis",
            "estrutura-cabecalho",
            "btn-adicionar-variavel",
            "btn-salvar-modelo",
            "form-modelo-ata"
        ])

    def adicionar_variavel(self):
        quantidade_anterior = len(
            self.obter_campos_variaveis()
        )

        self.clicar(By.ID, "btn-adicionar-variavel")

        self.wait.until(
            lambda driver: len(
                driver.find_elements(
                    By.CSS_SELECTOR,
                    "[data-testid='campo-variavel']"
                )
            ) > quantidade_anterior
        )

        campos = self.obter_campos_variaveis()

        self.assertEqual(
            len(campos),
            quantidade_anterior + 1
        )

        return campos[-1]

    def preencher_variavel(self, nome, identificador, indice=-1):
        campos = self.obter_campos_variaveis()
        campo = campos[indice]

        for seletor, valor in [
            ("[data-testid='nome-variavel']", nome),
            ("[data-testid='identificador-variavel']", identificador)
        ]:
            elemento = campo.find_element(
                By.CSS_SELECTOR,
                seletor
            )
            elemento.clear()
            elemento.send_keys(valor)

        return campo

    def preencher_cabecalho(self, texto):
        return self.preencher(
            By.ID,
            "estrutura-cabecalho",
            texto
        )

    def salvar_modelo(self):
        self.clicar(By.ID, "btn-salvar-modelo")

    # ---------------------------------------------------------------------
    # MÉTODOS AUXILIARES DE MODELOS
    # ---------------------------------------------------------------------

    def obter_modelo_por_id(self, modelo_id):
        seletor = (
            f"[data-testid='modelo-ata-item']"
            f"[data-modelo-id='{modelo_id}']"
        )

        return self.encontrar(
            By.CSS_SELECTOR,
            seletor
        )

    def verificar_modelos_filtrados(
        self,
        nome=None,
        quantidade_minima=None,
        quantidade_maxima=None,
        data_minima=None,
        data_maxima=None,
        status=None
    ):

        modelos = self.obter_modelos()

        for modelo in modelos:
            nome_modelo = modelo.find_element(
                By.CSS_SELECTOR,
                "[data-testid='modelo-nome']"
            ).text

            quantidade = int(
                modelo.find_element(
                    By.CSS_SELECTOR,
                    "[data-testid='modelo-quantidade-variaveis']"
                ).text
            )

            data_criacao = modelo.find_element(
                By.CSS_SELECTOR,
                "[data-testid='modelo-data-criacao']"
            ).text

            status_modelo = modelo.get_attribute("data-status")

            if nome:
                self.assertIn(nome.lower(), nome_modelo.lower())

            if quantidade_minima is not None:
                self.assertGreaterEqual(quantidade, quantidade_minima)

            if quantidade_maxima is not None:
                self.assertLessEqual(quantidade, quantidade_maxima)

            if data_minima or data_maxima:
                self.verificar_data(
                    data_criacao,
                    data_minima,
                    data_maxima
                )

            if status:
                self.assertEqual(status_modelo, status)

# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------


class TestFluxoPrincipal(BaseTest):

    # 1. O ator acessa a página de modelos de atas cadastradas
    def test_fluxo_principal(self):
        # Verifica se a página foi acessada corretamente.
        self.verificar_pagina()

        # Verifica se a página terminou de carregar.
        self.wait.until(
            lambda driver:
            driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Verifica se o título ou identificação da página existe.
        self.assertTrue(
            self.existe(
                By.CSS_SELECTOR,
                "[data-testid='titulo-listagem-modelos']"
            )
        )

    # 2. O sistema deve listar todos os modelos de ata que possuem status = "Ativo", apresentando em cada visualização de Modelo de Ata seus campos: nome, quantidade de variáveis, data de criação e "Desativada" (caso o ator defina no filtro que queira visualizar também modelos de atas desativados. Caso isso nao aconteca o status não precisa ser exibido).

        # Verifica se a listagem de modelos existe.
        modelos = self.obter_modelos()

        # Verifica se todos os modelos exibidos possuem status Ativo.
        for modelo in modelos:
            self.assertEqual(
                modelo.get_attribute("data-status"),
                "Ativo"
            )

            # Verifica se cada modelo possui nome.
            # Verifica se cada modelo possui quantidade de variáveis.
            # Verifica se cada modelo possui data de criação.
            self.assertTrue(
                all([
                    modelo.find_elements(
                        By.CSS_SELECTOR,
                        "[data-testid='modelo-nome']"
                    ),
                    modelo.find_elements(
                        By.CSS_SELECTOR,
                        "[data-testid='modelo-quantidade-variaveis']"
                    ),
                    modelo.find_elements(
                        By.CSS_SELECTOR,
                        "[data-testid='modelo-data-criacao']"
                    )
                ])
            )

        # Verifica se o filtro de status existe.
        self.assertTrue(
            self.existe(By.ID, "filtro-status")
        )

        # Seleciona a opção para visualizar também os modelos desativados.
        self.filtrar_status("Todos")

        # Verifica se os modelos desativados apresentam a identificação
        # "Desativada".
        for modelo in self.obter_modelos():
            if modelo.get_attribute("data-status") == "Desativado":
                self.assertTrue(
                    modelo.find_elements(
                        By.CSS_SELECTOR,
                        "[data-testid='modelo-status-desativado']"
                    )
                )

    # 3. O ator seleciona os filtros que ele quer que sejam aplicados na exibição dos modelos de atas (nome, quantidade mínima de variáveis, quantidade máxima de variáveis, data criação mínima, data criação máxima e status ("Ativo", "Desativado")).
    def test_selecao_dos_filtros(self):

        # Verifica se todos os campos de filtro existem.
        campos_filtro = [
            "filtro-nome",
            "filtro-quantidade-minima",
            "filtro-quantidade-maxima",
            "filtro-data-minima",
            "filtro-data-maxima",
            "filtro-status"
        ]

        self.verificar_elementos(campos_filtro)

        # Preenche os filtros desejados.
        filtros = {
            "filtro-nome": "Modelo de Ata",
            "filtro-quantidade-minima": 1,
            "filtro-quantidade-maxima": 10,
            "filtro-data-minima": "01/01/2025",
            "filtro-data-maxima": "31/12/2025"
        }

        self.preencher_filtros(filtros)

        self.encontrar_visivel(
            By.ID,
            "filtro-status"
        ).send_keys("Ativo")

        # Verifica se os filtros foram preenchidos corretamente.
        self.verificar_filtros(filtros)

    # 4. O sistema deve atualizar a lista e exibir apenas os modelos de ata que atendam aos filtros estabelecidos pelo ator.

        # Aplica os filtros selecionados.
        self.aplicar_filtros()

        # Aguarda a atualização da listagem.
        self.wait.until(
            EC.presence_of_all_elements_located(
                (
                    By.CSS_SELECTOR,
                    "[data-testid='modelo-ata-item']"
                )
            )
        )

        # Verifica se todos os modelos apresentados atendem aos filtros.
        self.verificar_modelos_filtrados(
            nome="Modelo de Ata",
            quantidade_minima=1,
            quantidade_maxima=10,
            data_minima="01/01/2025",
            data_maxima="31/12/2025",
            status="Ativo"
        )

# -------------------------------------------------------------------------
#      🟡 [FA1] - Gerar Modelo de Ata
# -------------------------------------------------------------------------


class TestGerarModeloAta(BaseTest):

    # 1. O ator acessa a página de listagem de modelos de atas
    def test_gerar_modelo_ata(self):
        # Verifica se o usuário está na página correta.
        self.verificar_pagina()

        # Verifica se a listagem está disponível.
        self.verificar_listagem()

    # 2. O ator aperta o botão "Criar novo Modelo de Ata"

        # Verifica se o botão existe.
        self.assertTrue(
            self.existe(By.ID, "btn-criar-modelo-ata")
        )

        # Clica no botão.
        self.abrir_formulario_modelo()

    # 3. O sistema abre um popup e exibe um formulário com uma sessão (sessão 1) que contém um campo para o ator definir a estrutura do cabeçalho do modelo de atas e onde cada variável vai ficar nesse cabeçalho, e outra sessão (sessão 2) com uma opção "Adicionar campo de variável" que, ao ser apertado pelo ator, adiciona à sessão 2 mais um campo de definição de variáveis, onde o ator deve definir o nome dessa variável e seu identificador (identificador esse que será adicionado à estrutura do cabeçalho, na sessão 1, pelo ator); todo campo de definição de variáveis, na sessão 2, deve conter um botão "Excluir" para que o ator possa excluir a definição de variável. Ao fim do formulário tem um botão "Salvar Modelo de Ata".
        # Verifica se o popup foi aberto.
        self.encontrar_visivel(By.ID, "popup-modelo-ata")

        # Verifica se a sessão 1 existe.
        # Verifica se a sessão 2 existe.
        # Verifica se o campo de estrutura do cabeçalho existe.
        # Verifica se o botão de adicionar variável existe.
        # Verifica se o botão de salvar existe.
        # Verifica se o formulário está disponível.
        self.verificar_formulario_modelo()

    # 4. O ator aperta no botão "Adicionar campo de variável"

        # Registra a quantidade atual de campos de variáveis.
        quantidade_anterior = len(self.obter_campos_variaveis())

        # Clica no botão de adicionar variável.
        novo_campo = self.adicionar_variavel()

    # 5. O sistema adiciona à sessão 2 do formulário um novo campo de definição de variável, contendo input para definir o nome da variável, acompanhado de um label "Nome da variável"; e um outro input para definir a identificação dessa variável, acompanhado de um label "Identificador da variável"
        # Aguarda o novo campo aparecer.
        campos = self.obter_campos_variaveis()

        # Verifica se foi adicionado exatamente um novo campo.
        self.assertEqual(len(campos), quantidade_anterior + 1)

        novo_campo = campos[-1]

        # Verifica se existe input para o nome da variável.
        # Verifica se existe input para o identificador.
        self.assertTrue(
            novo_campo.find_elements(
                By.CSS_SELECTOR,
                "[data-testid='nome-variavel']"
            )
        )

        self.assertTrue(
            novo_campo.find_elements(
                By.CSS_SELECTOR,
                "[data-testid='identificador-variavel']"
            )
        )

        # Verifica se existe o label Nome da variável.
        # Verifica se existe o label Identificador da variável.
        self.assertIn("Nome da variável", novo_campo.text)
        self.assertIn("Identificador da variável", novo_campo.text)

        # Verifica se existe botão Excluir.
        self.assertTrue(
            novo_campo.find_elements(
                By.XPATH,
                ".//button[contains(text(), 'Excluir')]"
            )
        )

    # 6. O ator insere o nome da variável e o identificador dela

        # Define os dados da variável.
        nome_variavel = "Nome do Diretor"
        identificador_variavel = "{{nome_diretor}}"

        # Preenche o nome da variável.
        # Preenche o identificador da variável.
        self.preencher_variavel(
            nome_variavel,
            identificador_variavel
        )

        # Verifica se os valores foram inseridos corretamente.
        self.verificar_valor(
            By.CSS_SELECTOR,
            "[data-testid='nome-variavel']",
            nome_variavel
        )

        self.verificar_valor(
            By.CSS_SELECTOR,
            "[data-testid='identificador-variavel']",
            identificador_variavel
        )

    # 7. O ator escreve a estrutura do cabeçalho do modelo de ata, na sessão 1, e dentro desse cabeçalho que ele escreveu também, ele escreve também as identificações das variáveis que ele definiu na sessão 2, seperadas do resto do texto por espaços.

        # Define a estrutura do cabeçalho.
        estrutura_cabecalho = (
            "Ata de Reunião\n"
            "Diretor: {{nome_diretor}}\n"
            "Data: 01/01/2025"
        )

        # Preenche a estrutura do cabeçalho.
        self.preencher_cabecalho(estrutura_cabecalho)

        # Verifica se o cabeçalho foi preenchido corretamente.
        valor_cabecalho = self.encontrar(
            By.ID,
            "estrutura-cabecalho"
        ).get_attribute("value")

        self.assertEqual(valor_cabecalho, estrutura_cabecalho)

        # Verifica se o identificador da variável está presente no cabeçalho.
        self.assertIn(identificador_variavel, valor_cabecalho)

    # 8. O ator aperta no botão "Salvar Modelo de Ata"

        # Verifica se o botão salvar existe e está habilitado.
        botao_salvar = self.encontrar_clicavel(
            By.ID,
            "btn-salvar-modelo"
        )

        self.assertTrue(botao_salvar.is_enabled())

        # Clica no botão salvar.
        botao_salvar.click()

    # 9. O sistema realiza as verificações determinadas no [RN1] e, caso os dados do formulário estejam preenchidos corretamente, ele salva o novo modelo no banco, já com o status "Ativo".

        # Aguarda a confirmação de sucesso.
        mensagem_sucesso = self.verificar_mensagem(
            "[data-testid='mensagem-sucesso']"
        )

        # Verifica se a operação foi concluída com sucesso.
        self.assertTrue(mensagem_sucesso.is_displayed())

        # Verifica se o popup foi fechado.
        self.wait.until(
            EC.invisibility_of_element_located(
                (By.ID, "popup-modelo-ata")
            )
        )

    # 10. Após salvar, o sistema exibe o novo modelo de ata criado na página de listagem de modelos de atas (conforme o filtro definido pelo usuário)

        # Aguarda o novo modelo aparecer na listagem.
        self.wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "[data-testid='modelo-ata-item']"
                )
            )
        )

        # Verifica se o modelo criado está presente na listagem.
        modelos = self.obter_modelos()

        modelo_encontrado = next(
            (
                modelo for modelo in modelos
                if modelo.find_element(
                    By.CSS_SELECTOR,
                    "[data-testid='modelo-nome']"
                ).text == "Modelo de Ata"
            ),
            None
        )

        self.assertIsNotNone(
            modelo_encontrado,
            "O novo modelo de ata não foi encontrado na listagem."
        )

        # Verifica se o modelo está ativo.
        self.assertEqual(
            modelo_encontrado.get_attribute("data-status"),
            "Ativo"
        )

# -------------------------------------------------------------------------
# EXECUÇÃO DOS TESTES
# -------------------------------------------------------------------------

if __name__ == "__main__":

    unittest.main(verbosity=2)
