"""Configurações globais e carregamento de variáveis de ambiente."""

import pathlib
from dotenv import dotenv_values

# 1. Definição de Caminhos (Paths)
BASE_DIR = pathlib.Path(__file__).parent
ENV_PATH = BASE_DIR / '.env'
BACKUP_DIR = BASE_DIR / 'Backup Arquivos Lojas'

# Garante que a pasta de backup exista na inicialização do módulo
BACKUP_DIR.mkdir(parents=True, exist_ok=True)

# 2. Carregamento de credenciais SMTP
_env_config = dotenv_values(dotenv_path=ENV_PATH)

REMETENTE_EMAIL = _env_config.get('REMETENTE_EMAIL', '')
REMETENTE_SENHA = _env_config.get('REMETENTE_SENHA', '')
SMTP_SERVIDOR = _env_config.get('SMTP_SERVIDOR', '')
SMTP_PORTA = int(_env_config.get('SMTP_PORTA', 587))

# 3. Metas Estáticas (Regra de Negócio)
METAS = {
    'meta_faturamento_dia': 1000.0,
    'meta_faturamento_ano': 1650000.0,
    'meta_qtdeprodutos_dia': 4,
    'meta_qtdeprodutos_ano': 120,
    'meta_ticketmedio_dia': 500.0,
    'meta_ticketmedio_ano': 500.0,
}
