"""Módulo de formatação e disparo de e-mails via SMTP."""

import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import METAS, REMETENTE_EMAIL, REMETENTE_SENHA, SMTP_PORTA, SMTP_SERVIDOR
from metrics import calcular_cores_indicadores


def gerar_corpo_html(dados_loja):
    """Gera o HTML Onepage para envio de e-mail ao gerente.

    Mescla os indicadores calculados com um template HTML rígido, aplicando as
    cores de status corretas de acordo com a meta definida em config.py.

    Args:
        dados_loja (dict): Dicionário contendo todos os dados calculados de faturamento,
            quantidade, ticket médio, nome do gerente, nome da loja e data da venda.

    Returns:
        str: String contendo o HTML formatado pronto para envio.
    """
    cores = calcular_cores_indicadores(dados_loja)
    dia = dados_loja['data_venda']
    data_formatada = f'{dia.day}/{dia.month}/{dia.year}'

    return f'''
    <p>Bom dia, {dados_loja['nome_gerente']}.</p>
    <p>O resultado de ontem, <strong>({data_formatada})</strong>, da <strong>
    Loja {dados_loja['nome_loja']}</strong> foi:</p>
    
    <table>
        <tr>
            <th>Indicador</th>
            <th>Valor Dia</th>
            <th>Meta Dia</th>
            <th>Cenário Dia</th>
        </tr>
        <tr>
            <td>Faturamento</td>
            <td style="text-align: center">R${dados_loja['faturamento_dia']:.2f}</td>
            <td style="text-align: center">R${METAS['meta_faturamento_dia']:.2f}</td>
            <td style="text-align: center; color: {cores['cor_fat_dia']}">◙</td>
        </tr>
        <tr>    
            <td>Diversidade de Produtos</td>
            <td style="text-align: center">{dados_loja['qtde_produtos_dia']}</td>
            <td style="text-align: center">{METAS['meta_qtdeprodutos_dia']}</td>
            <td style="text-align: center; color: {cores['cor_qtde_dia']}">◙</td>
        </tr>
        <tr>
            <td>Ticket Médio</td>
            <td style="text-align: center">R${dados_loja['ticket_medio_dia']:.2f}</td>
            <td style="text-align: center">R${METAS['meta_ticketmedio_dia']:.2f}</td>
            <td style="text-align: center; color: {cores['cor_ticket_dia']}">◙</td>
        </tr>
    </table>
    <br>
    <table>
        <tr>
            <th>Indicador</th>
            <th>Valor Ano</th>
            <th>Meta Ano</th>
            <th>Cenário Ano</th>
        </tr>
        <tr>
            <td>Faturamento</td>
            <td style="text-align: center">R${dados_loja['faturamento_ano']:.2f}</td>
            <td style="text-align: center">R${METAS['meta_faturamento_ano']:.2f}</td>
            <td style="text-align: center; color: {cores['cor_fat_ano']}">◙</td>
        </tr>
        <tr>
            <td>Diversidade de Produtos</td>
            <td style="text-align: center">{dados_loja['qtde_produtos_ano']}</td>
            <td style="text-align: center">{METAS['meta_qtdeprodutos_ano']}</td>
            <td style="text-align: center; color: {cores['cor_qtde_ano']}">◙</td>
        </tr>
        <tr>
            <td>Ticket Médio</td>
            <td style="text-align: center">R${dados_loja['ticket_medio_ano']:.2f}</td>
            <td style="text-align: center">R${METAS['meta_ticketmedio_ano']:.2f}</td>
            <td style="text-align: center; color: {cores['cor_ticket_ano']}">◙</td>
        </tr>
    </table>
    <p>Segue em anexo a planilha com todos os dados para mais detalhes.</p>
    <p>Qualquer dúvida estou à disposição.</p>
    <p>Att., Leonardo Carvalho</p>
    '''


def enviar_email_onepage(destinatario, assunto, corpo_html, caminho_anexo=None):
    """Monta a mensagem multipart e faz o envio seguro pelo servidor SMTP.

    Args:
        destinatario (str): E-mail do gerente da loja que receberá o relatório.
        assunto (str): Título do e-mail (geralmente contendo o nome da loja e a data).
        corpo_html (str): String com o HTML estruturado contendo a tabela de resultados.
        caminho_anexo (pathlib.Path, optional): O caminho no sistema de arquivos para o 
            arquivo do Excel gerado que deve ser enviado como anexo. Padrão é None.
    """
    msg = MIMEMultipart()
    msg['From'] = REMETENTE_EMAIL
    msg['To'] = destinatario
    msg['Subject'] = assunto

    msg.attach(MIMEText(corpo_html, 'html'))

    # Tratamento de Anexo
    if caminho_anexo and caminho_anexo.exists():
        with open(caminho_anexo, 'rb') as f:
            parte_anexo = MIMEApplication(f.read(), Name=caminho_anexo.name)
            parte_anexo[
                'Content-Disposition'
            ] = f'attachment; filename="{caminho_anexo.name}"'
            msg.attach(parte_anexo)

    server = None
    try:
        server = smtplib.SMTP(SMTP_SERVIDOR, SMTP_PORTA)
        server.starttls()
        server.login(REMETENTE_EMAIL, REMETENTE_SENHA)
        server.sendmail(REMETENTE_EMAIL, destinatario, msg.as_string())
    except smtplib.SMTPException as e:
        print(f"Erro SMTP ao tentar enviar para {destinatario}: {e}")
    except OSError as e:
        print(f"Erro de conexão com o servidor SMTP: {e}")
    finally:
        if server:
            server.quit()
