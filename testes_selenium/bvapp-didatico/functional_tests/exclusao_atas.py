'''
GAA006: Exclusão de Atas

Objetivo: Realizar a Exclusão de Atas não assinadas.

Requisitos: 
    - RF25296

Atores:
    - Diretor
    - Administrador

Permissões:
    - P1 Excluir atas

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de visualização de atas, e seleciona uma ata específica que ainda não foi assinada
# 2. O sistema exibe a opção de Excluir a ata selecionada para o ator
# 3. O ator seleciona a opçã ode Excluir a ata selecionada
# 4. O sistema recebe a solicitação de exclusão da ata, realiza uma exlusão lógica apenas marcando ela como "excluída" e ocultando ela de todas as listagens de atas


# -------------------------------------------------------------------------
#      🟡 [FA1] - Tentativa de Exclusão de ata Assinada
# -------------------------------------------------------------------------

# 1. O ator seleciona uma ata específica que já foi assinada
# 2. O sistema oculta a opção de Excluir ata, para evitar que o ator exclua uma ata que já foi assinada.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Impossibilidade de Exclusão de Ata Assinada
# -------------------------------------------------------------------------

# 1. O sistema não pode permitir que o ator faça qualquer tipo de alteração em uma ata depois de ela já ter sido assinada por todos os integrantes da reunião.