'''
GAA001: Criação de Modelos de Ata

Objetivo: Permitir que o usuário possa cadastrar novos Modelos de Ata.

Requisitos: 
    - RF25292

Atores:
    - Usuário do sistema

Permissões:
    - P1 Criar Modelo de Ata
    - P2 Alterar Status de Modelo de Ata

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de modelos de atas cadastradas
# 2. O ator acessa o documento de criação de modelos atas
# 3. O ator preenche o documento com o novo modelo de ata, com espaço para todos os campos obrigatórios devidamente definidos
# 4. O ator envia o modelo de ata para ser cadastrado
# 5. O sistema salva o novo modelo de ata


# -------------------------------------------------------------------------
#      🟡 [FA1] - Campos Obrigatórios Não Preenchidos
# -------------------------------------------------------------------------

# 1. O ator acessa o documento de criação de modelos de atas
# 2. O ator não preenche todos os campos obrigatórios do novo modelo de ata
# 3. O sistema barra o cadastro desse novo modelo de ata e informa ao usuário quais campos estão faltando.


# -------------------------------------------------------------------------
#      🟡 [FA2] - Alterar Status de Modelo de Ata
# -------------------------------------------------------------------------

# 1. O ator acessa a página de modelos de atas cadastradas
# 2. O ator seleciona um modelo de ata específico, e solicita a alteração de seu status
# 3. O sistema deve realizar essa alteração e salvar.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Campos Obrigatórios no Cadastro
# -------------------------------------------------------------------------

# 1. O cadastro de novos modelos de documentos deve contar com os seguintes campos obrigatórios:
#   título do modelo
#   corpo do texto com suporte a tags/variáveis