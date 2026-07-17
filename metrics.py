"""Cálculo de métricas comerciais e indicadores de desempenho."""

from config import METAS


def obter_cor(valor_atual, valor_meta):
    """Retorna a cor verde se a meta foi atingida ou vermelha caso contrário.

    Args:
        valor_atual (float | int): O valor real alcançado pela loja.
        valor_meta (float | int): O valor estipulado como meta de sucesso.

    Returns:
        str: Retorna 'green' se valor_atual >= valor_meta, senão 'red'.
    """
    return 'green' if valor_atual >= valor_meta else 'red'


def calcular_cores_indicadores(indicadores_loja):
    """Gera um dicionário de mapeamento de cores com base nas metas atingidas.

    Args:
        indicadores_loja (dict): Dicionário contendo as métricas consolidadas
            de faturamento, quantidade e ticket médio (tanto do dia quanto do ano).

    Returns:
        dict: Chaves de cores ('cor_fat_dia', 'cor_fat_ano', etc.) mapeadas
            para os valores de string de cores ('green' ou 'red').
    """
    return {
        'cor_fat_dia': obter_cor(
            indicadores_loja['faturamento_dia'], METAS['meta_faturamento_dia']
        ),
        'cor_fat_ano': obter_cor(
            indicadores_loja['faturamento_ano'], METAS['meta_faturamento_ano']
        ),
        'cor_qtde_dia': obter_cor(
            indicadores_loja['qtde_produtos_dia'], METAS['meta_qtdeprodutos_dia']
        ),
        'cor_qtde_ano': obter_cor(
            indicadores_loja['qtde_produtos_ano'], METAS['meta_qtdeprodutos_ano']
        ),
        'cor_ticket_dia': obter_cor(
            indicadores_loja['ticket_medio_dia'], METAS['meta_ticketmedio_dia']
        ),
        'cor_ticket_ano': obter_cor(
            indicadores_loja['ticket_medio_ano'], METAS['meta_ticketmedio_ano']
        ),
    }


def extrair_metricas_loja_ano(dados_da_loja):
    """Calcula faturamento, variedade de produtos e ticket médio anual.

    Args:
        dados_da_loja (pd.DataFrame): DataFrame contendo o histórico de vendas
            anual de uma loja específica.

    Returns:
        dict: Um dicionário contendo os seguintes indicadores consolidados:
            - 'faturamento_ano' (float): A soma do valor final de todas as vendas.
            - 'qtde_produtos_ano' (int): Quantidade de produtos únicos vendidos.
            - 'ticket_medio_ano' (float): Valor médio das vendas agrupadas por código.
    """
    faturamento_ano = dados_da_loja['Valor Final'].sum()
    qtde_produtos_ano = len(dados_da_loja['Produto'].unique())

    vendas_agrupadas = dados_da_loja.groupby('Código Venda').sum(
        numeric_only=True
    )
    ticket_medio_ano = vendas_agrupadas['Valor Final'].mean()

    return {
        'faturamento_ano': faturamento_ano,
        'qtde_produtos_ano': qtde_produtos_ano,
        'ticket_medio_ano': ticket_medio_ano,
    }


def extrair_metricas_loja_dia(vendas_loja_dia):
    """Calcula faturamento, variedade de produtos e ticket médio diário.

    Args:
        vendas_loja_dia (pd.DataFrame): DataFrame contendo apenas as vendas de uma
            loja específica em um único dia selecionado.

    Returns:
        dict: Um dicionário contendo os seguintes indicadores diários:
            - 'faturamento_dia' (float): Faturamento total do dia.
            - 'qtde_produtos_dia' (int): Quantidade de produtos únicos no dia.
            - 'ticket_medio_dia' (float): Média das vendas agrupadas por código no dia.
    """
    faturamento_dia = vendas_loja_dia['Valor Final'].sum()
    qtde_produtos_dia = len(vendas_loja_dia['Produto'].unique())

    vendas_agrupadas_dia = vendas_loja_dia.groupby('Código Venda').sum(
        numeric_only=True
    )
    ticket_medio_dia = vendas_agrupadas_dia['Valor Final'].mean()

    return {
        'faturamento_dia': faturamento_dia,
        'qtde_produtos_dia': qtde_produtos_dia,
        'ticket_medio_dia': ticket_medio_dia,
    }
