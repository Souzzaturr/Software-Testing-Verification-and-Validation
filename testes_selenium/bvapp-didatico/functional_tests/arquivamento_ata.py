'''
GAA005: Arquivamento de Atas

Objetivo: Realizar o arquivamento de atas.

Requisitos: 
    - RF25296

Atores:
    - Diretor
    - Administrador

Permissões:
    - P1 Arquivar atas

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de visualização de atas e seleciona uma ata específica
# 2. O sistema exibe para o ator a opção de arquivar a ata selcionada
# 3. O ator seleciona a opção de arquivar a ata
# 4. O sistema recebe a solicitação do ator e muda o status da ata selecionada para "Arquivada", e a remove da visualização padrão da página de atas


# -------------------------------------------------------------------------
#      🟡 [FA1] - Usuário sem permissão de arquivar ata
# -------------------------------------------------------------------------

# 1. Um usuário sem o perfil de ator e sem a permissão P1 acessa a pagina de visualização de atas e seleciona uma ata específica
# 2. O sistema deve esconder a opção de arquivar ata, impedindo que o usuário tenha acesso à opção de arquivar ata.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Ocultação de atas marcadas como "Arquivadas"
# -------------------------------------------------------------------------

# 1. Após uma ata ter seu status atualizado para "Arquivada", o sistema deve ocultar ela na listagem padrão de atas da página de visualização de atas; mantendo-a disponível apenas via filtros de busca.