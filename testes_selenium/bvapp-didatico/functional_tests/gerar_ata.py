'''
GAA002: Criação de Atas

Objetivo: Permitir que o usuário possa cadastrar novas atas a partir de modelos de ata cadastrados.

Requisitos: 
    - RF25293

Atores:
    - Usuário do sistema

Permissões:
    - P1 Cadastrar nova Ata

Responsável: Artur
'''


# -------------------------------------------------------------------------
#      🟢 [FP] - Fluxo Principal
# -------------------------------------------------------------------------

# 1. O ator acessa a página de atas escritas
# 2. O ator seleciona um modelo de ata com status "ativo" para redigir uma ata apartir dele
# 3. O sistema libera um formulário para o ator redigir a ata, com campos para variáveis e conteúdo da ata
# 4. O ator redige a ata e preenche variáveis e demais campos obrigatórios da ata
# 5. O ator envia a nova ata para ser cadastrada no sistema
# 6. O sistema recebe a nova ata corretamente preenchida e salva essa ata.


# -------------------------------------------------------------------------
#      🟡 [FA1] - Campos Obrigatórios Não Preenchidos
# -------------------------------------------------------------------------

# 1. O ator não preenche todos os campos obrigatórios definidos pelo modelo de ata utilizado
# 2. O ator envia essa ata para ser salva pelo sistema
# 3. O sistema deve barrar o cadastro da ata e informar ao ator quais campos de variáveis obrigatórias estão vazios.


# -------------------------------------------------------------------------
#      🟣 [RN1] - Utilização de Modelos "Inativos"
# -------------------------------------------------------------------------

# 1. Modelos inativos não podem ser usados para gerar novas atas


# -------------------------------------------------------------------------
#      🟣 [RN2] - Exibição de formulário de redação de ata
# -------------------------------------------------------------------------

# 1. O sistema deve gerar dinamicamente um formulário na tela contendo campos de preenchimento correspondentes às tags/variáveis e conteúdo definidas no modelo selecionado


# -------------------------------------------------------------------------
#      🟣 [RN3] - Variáveis obrigatórias para o cadastro
# -------------------------------------------------------------------------

# 1. O sistema só deve salvar a ata gerada caso todas as variáveis obrigatórias tenham sido preenchidas pelo usuário