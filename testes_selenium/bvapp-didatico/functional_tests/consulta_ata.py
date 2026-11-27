'''
GAA003: Consulta e Listagem de Atas

Objetivo: Permitir que o usuário possa visualizar atas cadastradas no sistema

Requisitos: 
    - RF25294

Atores:
    - Usuário do sistema

Permissões:
    - P1 Visualizar Atas
    - P2 Realizar download de atas

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas
# 2. O sistema deve exibir todas as atas cadastradas que não estejam marcadas como "arquivadas", apresentando em cada visualizaçao de ata, seus respectivos título, data de criaçao, tipo de assembleia e status.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Filtragem
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas e acessa o filtro de exibição de atas.
# 2. O ator seleciona os filtros que ele quer que sejam aplicados na exibição das atas.
# 3. O sistema deve atualizar a lista e exibir apenas as atas que atendam aos filtros estabelecidos pelo usuário.


# -------------------------------------------------------------------------
#      🟡 [FA2] - Download de Ata em PDF
# -------------------------------------------------------------------------

# 1. O ator acessa a página de listagem de atas e seleciona uma ata específica
# 2. O sistema exibe uma opção de exportar essa ata no formato PDF para o ator
# 3. O ator seleciona a opção de exportar a ata no formato PDF
# 4. O sistema começa a realizar o download da ata em PDF para o navegador do ator.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Exibição de Atas na Página de Visualização de Atas
# -------------------------------------------------------------------------

# 1. O sistema deve exibir o título, data de criaçao, tipo de assembleia e status de cada ata na página de visualização de atas.


# -------------------------------------------------------------------------
#      🟣 [RN2] - Opções de Filtro
# -------------------------------------------------------------------------

# 1. O sistema deve disponibilizar opções de filtro para intervalo de datas e por tipo (Ordinária ou Extraordinária).