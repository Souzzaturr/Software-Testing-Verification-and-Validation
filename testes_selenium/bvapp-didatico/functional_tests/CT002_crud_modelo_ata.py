'''
GAA001: Criação de Modelos de Ata

Objetivo: Permitir que o usuário possa cadastrar novos Modelos de Ata.

Requisitos: 
    - #25292 - Criação de Modelos de Ata

Ator:
    - Diretor
    - Administrador

Responsável:
    Artur da Silva Souza
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de modelos de atas cadastradas
# 2. O sistema deve listar todos os modelos de ata que possuem status = "Ativo", apresentando em cada visualização de Modelo de Ata seus campos: nome, quantidade de variáveis, data de criação e "Desativada" (caso o ator defina no filtro que queira visualizar também modelos de atas desativados. Caso isso nao aconteca o status não precisa ser exibido).

# 3. O ator seleciona os filtros que ele quer que sejam aplicados na exibição dos modelos de atas (nome, quantidade mínima de variáveis, quantidade máxima de variáveis, data criação mínima, data criação máxima e status ("Ativo", "Desativado")).
# 4. O sistema deve atualizar a lista e exibir apenas os modelos de ata que atendam aos filtros estabelecidos pelo ator.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Gerar Modelo de Ata
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de modelos de atas
# 2. O ator aperta o botão "Criar novo Modelo de Ata"
# 3. O sistema abre um popup e exibe um formulário com uma sessão (sessão 1) que contém um campo para o ator definir a estrutura do cabeçalho do modelo de atas e onde cada variável vai ficar nesse cabeçalho, e outra sessão (sessão 2) com uma opção "Adicionar campo de variável" que, ao ser apertado pelo ator, adiciona à sessão 2 mais um campo de definição de variáveis, onde o ator deve definir o nome dessa variável e seu identificador (identificador esse que será adicionado à estrutura do cabeçalho, na sessão 1, pelo ator); todo campo de definição de variáveis, na sessão 2, deve conter um botão "Excluir" para que o ator possa excluir a definição de variável. Ao fim do formulário tem um botão "Salvar Modelo de Ata".
# 4. O ator aperta no botão "Adicionar campo de variável"
# 5. O sistema adiciona à sessão 2 do formulário um novo campo de definição de variável, contendo input para definir o nome da variável, acompanhado de um label "Nome da variável"; e um outro input para definir a identificação dessa variável, acompanhado de um label "Identificador da variável"
# 6. O ator insere o nome da variável e o identificador dela
# 7. O ator escreve a estrutura do cabeçalho do modelo de ata, na sessão 1, e dentro desse cabeçalho que ele escreveu, ele escreve também as definições das variáveis que ele definiu na sessão 2, seperadas do resto do texto por espaços.
# 8. O ator aperta no botão "Salvar Modelo de Ata"
# 9. O sistema realiza as verificações determinadas no [RN1] e, caso os dados do formulário estejam preenchidos corretamente, ele salva o novo modelo no banco, já com o status "Ativo".
# 10. Após salvar, o sistema exibe o novo modelo de ata criado na página de listagem de modelos de atas (conforme o filtro definido pelo usuário)


# -------------------------------------------------------------------------
#      🟡 [FA2] - Campos Obrigatórios Não Preenchidos
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de modelos de atas
# 2. O ator aperta o botão "Criar novo Modelo de Ata"
# 3. O sistema abre um popup e exibe um formulário com uma sessão (sessão 1) que contém um campo para o ator definir a estrutura do cabeçalho do modelo de atas e onde cada variável vai ficar nesse cabeçalho, e outra sessão (sessão 2) com uma opção "Adicionar campo de variável" que, ao ser apertado pelo ator, adiciona à sessão 2 mais um campo de definição de variáveis, onde o ator deve definir o nome dessa variável e seu identificador (identificador esse que será adicionado à estrutura do cabeçalho, na sessão 1, pelo ator); todo campo de definição de variáveis, na sessão 2, deve conter um botão "Excluir" para que o ator possa excluir a definição de variável. Ao fim do formulário tem um botão "Salvar Modelo de Ata".
# 4. O ator preenche incorretamente ou nem preenche o campo de definição de cabeçalho, ou não define corretamente as variáveis, não atendendo aos critérios estabelecidos no [RN1]
# 5. O sistema realiza as verificações determinadas no [RN1] e, caso não atendam aos critérios de aceitação, o sistema deve barrar a solicitação de salvar o modelo de ata, emitita pelo ator, e exibir uma mensagem na tela informando qual campo não está preenchido corretamente.


# -------------------------------------------------------------------------
#      🟡 [FA3] - Alterar Status de Modelo de Ata (Exclusão Lógica)
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de modelos de atas
# 2. O ator seleciona um modelo de ata específico
# 3. O sistema exibe a opção de "Alterar status"
# 4. O usuário aperta na opção "Alterar Status"
# 5. O sistema exibe dois inputs estilo radio (bolinhas de seleção única) que contém as opções "Ativar" e "Desativar"
# 6. O usuário seleciona a opção "Desativar"
# 7. O sistema então atualiza o status do modelo de ata selecionado para "Desativado" e o remove da exibição padrão da página de listagem de modelos de atas (a depender do filtro estabelecido pelo ator)


# -------------------------------------------------------------------------
#      🟣 [RN1] - Campos Obrigatórios no Cadastro
# -------------------------------------------------------------------------

# 1. O cadastro de novos modelos de documentos deve contar com os seguintes campos obrigatórios:
#   - Estrutura do cabeçalho (texto)
#   - Variáveis (caso definidas pelo ator)
# 2. O campo cabeçalho é obrigatório seu preenchimento
# 3. As variáveis apenas são obrigatórias a sua definição e associação no cabeçalho caso o usuário crie um campo de definição de variável (e essa nova variável definida deve ter seu identificador dentro do campo cabeçalho, separado de qualquer outro texto por espaços)