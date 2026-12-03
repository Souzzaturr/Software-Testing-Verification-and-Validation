'''
RT001 - Manter Atas

Objetivo: Permitir o ciclo de consulta, geração, arquivamento e exclusão de atas

Requisitos:
    - #25293 - Criação de Atas
    - #25294 - Consulta e Listagem de Atas
    - #25295 - Arquivamento/Exclusão de Atas

Ator:
    - Diretor
    - Administrador
    - Redator de Atas

Responsável:
    Artur da Silva Souza
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O sistema deve exibir todas as atas cadastradas que não estejam marcadas como "arquivadas", apresentando em cada visualizaçao de ata, seus campos: título, data de criaçao, tipo de assembleia e arquivada (caso o ator defina no filtro que queira visualizar também atas arquivadas. Caso isso nao aconteca o status não precisa ser exibido).

# 3. O ator seleciona os filtros que ele quer que sejam aplicados na exibição das atas (título, data mínima de criação, data máxima de criação, tipo de assembleia (Ordinária ou Extraordinária), assinada (sim/não) e status ("Ativa"/"Arquivada"))
# 4. O sistema deve atualizar a lista e exibir apenas as atas que atendam aos filtros estabelecidos pelo ator.

# 5. O ator seleciona uma ata específica
# 6. O sistema exibe um botão de "Exportara ata no formato PDF" para o ator
# 7. O ator aperta no botão "Exportar a ata no formato PDF"
# 8. O sistema começa a realizar o download da ata em PDF para a máquina do ator.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Gerar Ata
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O ator aperta o botão "Redigir Ata"
# 3. O sistema abre um popup e exibe todos os modelos de ata com status "ativo"
# 4. O ator seleciona um modelo de ata para redigir uma ata apartir dele
# 5. O sistema libera um formulário para o ator redigir a ata, com campos para variáveis e corpo da Ata
# 6. O ator redige a ata preenchendo as variáveis e o corpo da Ata
# 7. O ator aperta no botão "Registrar Ata"
# 8. O sistema recebe a nova ata e salva.


# -------------------------------------------------------------------------
#      🟡 [FA2] - Gerar Ata com Campos Inválidos
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O ator aperta o botão "Redigir Ata"
# 3. O sistema abre um popup e exibe todos os modelos de ata com status "ativo"
# 4. O ator seleciona um modelo de ata para redigir uma ata apartir dele
# 5. O sistema libera um formulário para o ator redigir a ata, com campos para variáveis e corpo da Ata
# 6. O ator não preenche o corpo da Ata ou as variáveis definidas no modelo de ata em uso
# 7. O ator aperta no botão "Registrar Ata"
# 8. O sistema barra o cadastro da ata e informar ao ator que são necessários todos os campos (corpo e variáveis) preenchidos para poder registrar a Ata


# -------------------------------------------------------------------------
#      🟡 [FA3] - Arquivamento de Ata
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O ator seleciona uma ata específica
# 3. O sistema exibe a opção de "Alterar status"
# 4. O usuário aperta na opção "Alterar Status"
# 5. O sistema exibe dois inputs estilo radio (bolinhas de seleção única) que contém as opções "Ativar" e "Arquivar"
# 6. O usuário seleciona a opção "Arquivar"
# 7. O sistema então atualiza o status da ata selecionada para "Arquivada" e o remove da exibição padrão da página de listagem de atas (a depender do filtro estabelecido pelo ator)


# -------------------------------------------------------------------------
#      🟡 [FA4] - Exclusão de Ata com campo "Assinado" = Não
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O ator seleciona uma ata específica que contém o campo "Assinado" marcado como "Não"
# 3. O sistema exibe um botão de "Excluir Ata" para o ator
# 4. O ator aperta no botão "Excluir Ata"
# 5. O sistema realiza uma exclusão lógica da ata no banco.


# -------------------------------------------------------------------------
#      🟡 [FA5] - Exclusão de Ata com campo "Assinado" = Sim
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O ator seleciona uma ata específica que contém o campo "Assinado" marcado como "Sim"
# 3. O sistema não exibe o botão de "Excluir Ata" para o ator


# -------------------------------------------------------------------------
#      🟣 [RN1] - Exibição de Atas na Página de Visualização de Atas
# -------------------------------------------------------------------------

# 1. O sistema deve exibir o título, data de criaçao, tipo de assembleia e arquivada (caso o ator defina no filtro que queira visualizar também atas arquivadas) de cada ata na página de visualização de atas.


# -------------------------------------------------------------------------
#      🟣 [RN2] - Opções de Filtro
# -------------------------------------------------------------------------

# 1. O sistema deve disponibilizar opções de filtro para título, data mínima de criação, data máxima de criação, tipo de assembleia (Ordinária ou Extraordinária), assinada (sim/não) e arquivada (sim/não).


# -------------------------------------------------------------------------
#      🟣 [RN3] - Utilização de Modelos com status = "Desativado"
# -------------------------------------------------------------------------

# 1. Modelos de Ata com status = "Desativado" não podem ser usados para gerar novas atas


# -------------------------------------------------------------------------
#      🟣 [RN4] - Exibição de formulário de redação de ata
# -------------------------------------------------------------------------

# 1. O sistema deve gerar dinamicamente um popup (com um formulário) na tela contendo campos de preenchimento correspondentes às variáveis e corpo da Ata definidas no modelo selecionado


# -------------------------------------------------------------------------
#      🟣 [RN5] - Variáveis obrigatórias para a geração
# -------------------------------------------------------------------------

# 1. O sistema só deve salvar a ata gerada caso todas as variáveis obrigatórias tenham sido preenchidas pelo usuário


# -------------------------------------------------------------------------
#      🟣 [RN6] - Ocultação de atas marcadas como "Arquivadas"
# -------------------------------------------------------------------------

# 1. Após uma ata ter seu status atualizado para "Arquivada", o sistema deve ocultar ela na listagem padrão de atas da página de visualização de atas; mantendo-a disponível apenas via filtros de busca.


# -------------------------------------------------------------------------
#      🟣 [RN7] - Impossibilidade de Exclusão de Ata Assinada
# -------------------------------------------------------------------------

# 1. O sistema não pode permitir que o ator faça qualquer tipo de alteração (Exclusão) em uma ata depois de ela já ter sido assinada por todos os integrantes da reunião (campo assinada marcado com "Não").