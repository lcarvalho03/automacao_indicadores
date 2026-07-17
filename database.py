"""Módulo de carregamento e processamento inicial de dados (Pandas)."""

import pandas as pd
from config import BASE_DIR


def carregar_dados_base():
    """Carrega as planilhas e o CSV de bases de dados.

    Realiza a leitura dos arquivos de e-mails, lojas e vendas, aplicando
    a mesclagem (merge) necessária para consolidar os dados de vendas.

    Returns:
        tuple: Uma tupla contendo três DataFrames do Pandas:
            - emails (pd.DataFrame): Cadastro de gerentes e seus e-mails.
            - lojas (pd.DataFrame): Mapeamento de IDs e nomes de lojas.
            - vendas (pd.DataFrame): Histórico de vendas com nome da loja incluso.
    """
    path_emails = BASE_DIR / 'Bases de Dados' / 'Emails.xlsx'
    path_lojas = BASE_DIR / 'Bases de Dados' / 'Lojas.csv'
    path_vendas = BASE_DIR / 'Bases de Dados' / 'Vendas.xlsx'

    emails = pd.read_excel(path_emails)
    lojas = pd.read_csv(path_lojas, encoding='latin1', sep=';')
    vendas = pd.read_excel(path_vendas)

    # Une vendas e lojas para obter o nome correspondente
    vendas = vendas.merge(lojas, on='ID Loja')

    return emails, lojas, vendas


def agrupar_vendas_por_loja(lojas_df, vendas_df):
    """Cria um dicionário indexado por loja contendo suas respectivas vendas.

    Args:
        lojas_df (pd.DataFrame): DataFrame com a listagem de lojas.
        vendas_df (pd.DataFrame): DataFrame completo de vendas.

    Returns:
        dict: Dicionário onde a chave é o nome da loja (str) e o valor é um
            DataFrame (pd.DataFrame) contendo apenas as vendas daquela loja.
    """
    return {
        loja: vendas_df.loc[vendas_df['Loja'] == loja, :]
        for loja in lojas_df['Loja']
    }
