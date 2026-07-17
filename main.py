"""Ponto de entrada principal do orquestrador de relatórios."""

import pandas as pd
import mailer
import database
from config import BACKUP_DIR
import metrics


def exportar_arquivos_backup(dicionario_lojas, dias_vendas):
    """Gera e salva as planilhas de backup segmentadas por loja e dia.

    Cria subpastas para cada loja dentro do diretório de backup padrão e exporta
    os dados filtrados de vendas de cada dia em arquivos Excel individuais.

    Args:
        dicionario_lojas (dict): Dicionário contendo {nome_loja: DataFrame_vendas}
            com os dados brutos de cada estabelecimento.
        dias_vendas (numpy.ndarray): Array contendo os dias únicos em que houve
            registro de transações no sistema.
    """
    for loja, df_vendas_loja in dicionario_lojas.items():
        pasta_loja = BACKUP_DIR / loja
        pasta_loja.mkdir(exist_ok=True)

        for dt_venda in dias_vendas:
            df_dia = df_vendas_loja.loc[
                df_vendas_loja['Data'].dt.date == dt_venda, :
            ]

            if not df_dia.empty:
                nome_arquivo = (
                    f'{dt_venda.year}_{dt_venda.month}_{dt_venda.day}'
                    f'_{loja}.xlsx'
                )
                local_arquivo = pasta_loja / nome_arquivo
                df_dia.to_excel(local_arquivo, index=False)


def processar_e_enviar_relatorios(dicionario_lojas, emails_df, dias_vendas):
    """Processa as métricas comerciais e dispara os relatórios por e-mail.

    Para cada loja e data de venda, calcula os indicadores acumulados anuais e
    diários, consolida as informações do gerente responsável, anexa a planilha
    de auditoria correspondente e efetua o envio seguro do e-mail Onepage.

    Args:
        dicionario_lojas (dict): Dicionário contendo {nome_loja: DataFrame_vendas}
            com o histórico de vendas de cada loja.
        emails_df (pd.DataFrame): DataFrame com o mapeamento de gerentes e seus
            respectivos endereços de e-mail por loja.
        dias_vendas (numpy.ndarray): Coleção de datas de vendas encontradas
            no banco de dados histórico.
    """
    for loja, df_vendas_loja in dicionario_lojas.items():
        # 1. Extração anual
        dados_anuais = metrics.extrair_metricas_loja_ano(df_vendas_loja)

        for dia_venda in dias_vendas:
            data_venda_ts = pd.to_datetime(dia_venda)
            df_vendas_loja_dia = df_vendas_loja.loc[
                df_vendas_loja['Data'] == data_venda_ts, :
            ]

            if df_vendas_loja_dia.empty:
                print(
                    f"Não houve vendas na Loja {loja} em "
                    f"{dia_venda.day}/{dia_venda.month}/{dia_venda.year}"
                )
                continue

            # 2. Extração diária
            dados_diarios = metrics.extrair_metricas_loja_dia(df_vendas_loja_dia)

            # 3. Consolidação do Dicionário de envio
            dados_envio = {
                'nome_loja': loja,
                'data_venda': data_venda_ts,
                **dados_anuais,
                **dados_diarios,
            }

            # 4. Busca de dados cadastrais do gerente
            df_gerente = emails_df.loc[emails_df['Loja'] == loja]
            if df_gerente.empty:
                print(f"Gerente não localizado para a loja {loja}.")
                continue

            dados_envio['nome_gerente'] = df_gerente['Gerente'].values[0]
            destinatario = (
                df_gerente['E-mail'].values[0].strip().casefold()
            )

            # 5. Definição do anexo do dia
            nome_arquivo = (
                f'{dia_venda.year}_{dia_venda.month}_{dia_venda.day}'
                f'_{loja}.xlsx'
            )
            caminho_anexo = BACKUP_DIR / loja / nome_arquivo

            # 6. Geração do HTML e Disparo do E-mail
            corpo_html = mailer.gerar_corpo_html(dados_envio)
            data_str = f'{dia_venda.day}/{dia_venda.month}/{dia_venda.year}'
            assunto = f'OnePage Dia {data_str} - Loja {loja}'

            mailer.enviar_email_onepage(
                destinatario, assunto, corpo_html, caminho_anexo
            )
            print(f"Relatório enviado com sucesso para Loja {loja}")


def main():
    """Inicia e gerencia o fluxo de execução (pipeline) do sistema de relatórios.

    Orquestra as etapas de carregamento dos dados das planilhas de origem,
    estruturação histórica de backups locais das vendas por estabelecimento e,
    por fim, os cálculos matemáticos que dão origem aos e-mails estatísticos.
    """
    # Passo 1: Leitura das bases
    emails_df, lojas_df, vendas_df = database.carregar_dados_base()

    # Passo 2: Transformações de dados iniciais
    dias_vendas = vendas_df['Data'].dt.date.unique()
    dicionario_lojas = database.agrupar_vendas_por_loja(lojas_df, vendas_df)

    # Passo 3: Geração dos arquivos de excel históricos
    # exportar_arquivos_backup(dicionario_lojas, dias_vendas)

    # Passo 4: Processamento estatístico e envio automático de e-mails
    processar_e_enviar_relatorios(dicionario_lojas, emails_df, dias_vendas)


if __name__ == '__main__':
    main()
