from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

URL = ""
LOGIN = ""
PASSWORD = ""

def try_until_success(task, max_retries=5):
    global driver
    retries = 0

    while retries < max_retries:
        try:
            task()
            print("Tarefa completada com sucesso!")
            return
        except Exception as e:
            retries += 1
            print(f"Erro: {e}\n. Tentando novamente...")
            driver.quit()  # Feche o navegador
            time.sleep(random.uniform(10, 30))  # Aguarde por um tempo antes de tentar novamente

            # Reabra o navegador
            driver = webdriver.Chrome(options=chrome_options)
            driver.get(URL)

            # Adicione qualquer outra lógica para retornar ao estado anterior aqui...

    print("Falhou após várias tentativas. Verifique manualmente.")

# Início do código Selenium
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--disable-blink-features")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
driver = webdriver.Chrome(options=chrome_options)
driver.get(URL)

def move_and_click(element):
    action = ActionChains(driver)
    action.move_to_element(element).click().perform()

def login_task():
    time.sleep(random.uniform(2, 4))
    login_field = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "Login"))
    )
    login_field.send_keys(LOGIN)
    time.sleep(random.uniform(1, 3))
    next_button = driver.find_element(By.CLASS_NAME, "login__botao-pronto")
    move_and_click(next_button)
    time.sleep(random.uniform(1, 3))
    password_field = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "Senha"))
    )
    password_field.send_keys(PASSWORD)
    time.sleep(random.uniform(1, 3))
    login_button = driver.find_element(By.CLASS_NAME, "login__botao-pronto")
    move_and_click(login_button)
    time.sleep(random.uniform(2, 4))
    print('logou')

try_until_success(login_task)

def navigate_menus_task():
    menu_icon = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "btnSidebar"))
    )
    move_and_click(menu_icon)
    time.sleep(random.uniform(1, 3))
    frequencia_menu_item = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//span[text()='Frequência']"))
    )
    move_and_click(frequencia_menu_item)
    time.sleep(random.uniform(1, 3))
    marcacao_ponto_menu_item = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//span[text()='Marcação do Ponto']"))
    )
    move_and_click(marcacao_ponto_menu_item)
    time.sleep(random.uniform(1, 3))
    print('entrou no menu')

try_until_success(navigate_menus_task)

def check_markings_task():
    time.sleep(random.uniform(1, 3))

    # Localize o ícone de olho e verifique sua classe
    eye_icon = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h5[text()='Realizadas']/i"))
    )

    if 'fa-eye-slash' in eye_icon.get_attribute('class'):
        # Isso significa que a div de marcações está aberta
        marcacoes = driver.find_elements(By.XPATH, "//div[@class='marcacoes-do-dia']/following-sibling::h3")

        if not marcacoes:
            print('Apto para marcar ponto')
            # Adicione qualquer ação adicional aqui se necessário
        else:
            print('Não apto para marcar ponto')
            # Adicione qualquer ação adicional aqui se necessário
    elif 'fa-eye' in eye_icon.get_attribute('class'):
        # Isso significa que a div de marcações está fechada
        # Se necessário, você pode adicionar lógica aqui para abrir a div e verificar as marcações
        print('Div de marcações está fechada')
    else:
        # Isto é para casos inesperados
        print('Ícone não reconhecido')
    time.sleep(random.uniform(1, 3))

try_until_success(check_markings_task)

# Continue seu código aqui se necessário...
