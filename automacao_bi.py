import pyautogui
import schedule
import time
import logging
import smtplib
from email.message import EmailMessage
from os import system

EMAIL_ADDRES = 'suporte@transbueno.com.br'
EMAIL_PASSWORD = 'Bueno#123'
pyautogui.FAILSAFE = True
logging.basicConfig(level=logging.INFO,filename='atualizacao_bi.log')

def enviar_email(logg):
    mail = EmailMessage()
    mail['Subject'] = 'Notificação - Atualização Dashboard - Manhã'
    mensagem = f'log: {logg}'
    mail['From'] = EMAIL_ADDRES
    mail['To'] = EMAIL_ADDRES
    mail.add_header('Contenct-Type','text/hml')
    mail.set_payload(mensagem.encode('utf-8'))

    with smtplib.SMTP_SSL('smtp.kinghost.net',465) as email:
        email.login(EMAIL_ADDRES,EMAIL_PASSWORD)
        email.send_message(mail)

def log(msg):
    horario = time.strftime('%d/%m/%Y - %H:%M:%S')
    texto = f'{msg} | {horario}'
    logging.info(texto)

def clique(x,y,espera=0.5,duracao=1):
        pyautogui.click(x,y,duration=duracao)
        time.sleep(espera)

def verificar_vpn():
    ping_servidor = system('ping 144.22.253.112 ')  
    return ping_servidor # Retorna 0 se deu certo
    
def ativar_vpn():
    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write('sophos')
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(1)
    clique(1194,417)


def atualizar_bi():

    if verificar_vpn() == 0:
        log(msg='Início Atualização')
        try:
            clique(561,94,40)
            clique(23,17,8)
            clique(1099,101,15 ) 
            clique(514,449,2)
            clique(760,679,8)# selecionar
            clique(685,624,15)# substituir
            clique(824,645,3)
            
            enviar_email(logg=log(msg='Dashboard atualizado com sucesso!'))
            log('-' * 30)
        except Exception as e:
            log(f'ERRO: {e}')
    else:
        while True:
            ativar_vpn()
            time.sleep(30)
            if verificar_vpn() == 0:
                atualizar_bi()
                break
                
            else:
                ativar_vpn()
                log('VPN não conectou mesmo após tentar ativar.')
                enviar_email('VPN não conectou mesmo após tentar ativar.')


schedule.every().day.at('07:08').do(atualizar_bi)
schedule.every().day.at('08:30').do(atualizar_bi)
schedule.every().day.at('16:40').do(atualizar_bi)

while True:
    schedule.run_pending()


