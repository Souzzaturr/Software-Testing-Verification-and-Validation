'''
GAA004: Atualizações e Versionamento de Atas

Objetivo: Controlar a alteração de dados das atas antes de assinadas.

Requisitos: 
    - RF25295

Atores:
    - Diretor
    - Administrador

Permissões:
    - P1 Alterar dados de Atas

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator seleciona uma ata específica que ainda não foi assinada
# 2. O sistema exibe a opção de editar a ata
# 3. O ator seleciona a opção de editar a ata
# 4. O sistema disponibilizar um formulário de edição da ata para o ator
# 5. O ator realiza as alterações e envia a nova versão da ata para o sistema salvar
# 6. O sistema recebe a nova versão da ata, verifica se os campos estão preenchidos corretamente, e sala a ata com uma nova versão.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Usuário sem Permissão de Editar Ata
# -------------------------------------------------------------------------

# 1. Um usuário que não tenha nenhum perfil de ator e nem a permissão #1 seleciona uma ata específica
# 2. O sistema deve esconder a opção de editar a ata, impedindo que o usuário tenha acesso à edição da ata.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Tentativa de Exclusão de ata Assinada
# -------------------------------------------------------------------------

# 1. O ator seleciona uma ata específica que já foi assinada
# 2. O sistema oculta a opção de Excluir ata, para evitar que o ator exclua uma ata que já foi assinada.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Perfis permitidos para edição
# -------------------------------------------------------------------------

# 1. O sistema deve permitir a edição de uma ata já gerada apenas por usuários com perfil de Diretor ou Administrador


# -------------------------------------------------------------------------
#      🟣 [RN2] - Exibição de versão da ata
# -------------------------------------------------------------------------

# 1. O sistema deve exibir visualmente o número da versão atual do documento (ex: v1.0, v1.1)


# -------------------------------------------------------------------------
#      🟣 [RN3] - Histórico das modificações
# -------------------------------------------------------------------------

# 1. Ao salvar alterações em uma ata, o sistema deve perservar a versão anterior e gerar uma nova versão atualizada.


# -------------------------------------------------------------------------
#      🟣 [RN4] - Impossibilidade de atualizaçao de Ata Assinada
# -------------------------------------------------------------------------

# 1. O sistema não pode permitir que o ator faça qualquer tipo de alteração em uma ata depois de ela já ter sido assinada por todos os integrantes da reunião.