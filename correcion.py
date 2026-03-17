from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver import ActionChains
import logging
import time

# Configuración de logging
logging.basicConfig(
    filename='log_q10.log',
    format='%(asctime)s %(levelname)s %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)
logger = logging.getLogger()

# Credenciales de inicio de sesion.
url_login = "https://site2.q10.com/login?ReturnUrl=%2F&aplentId=5f0cac06-a506-459a-a7b8-364b50574728"
user = "a.wilson@isi.edu.pa"
password = "-bK8E_NJ-9Mf-T&"

# Diccionario de selectores
xpaths = {
    'TXTBOX_USERNAME': '#NombreUsuario',
    'TXTBOX_PASSWORD': '#Contrasena',
    'BUTTON_SUBMIT': '#submit-btn',
    'BUTTON_ADMINISTRATIVOS': '#roles > div > div > div.modal-body > div > div > div > a:nth-child(2)',
    'MENU_ACADEMICO': 'body > nav > div.collapse.navbar-collapse.navbar-ex1-collapse > ul:nth-child(2) > li:nth-child(2) > a',
    'MENU_EDUCACION_VIRTUAL': 'body > nav > div.collapse.navbar-collapse.navbar-ex1-collapse > ul:nth-child(2) > li.dropdown.open > div > ul > li',
    'MENU_AULAS_VIRTUALES': 'body > nav > div.collapse.navbar-collapse.navbar-ex1-collapse > ul:nth-child(2) > li.dropdown.open > div > ul > li > div > ul > li > a',
    'BUTTON_CLASES_FINALIZADAS': '#resultsDiv > div > div.text-right > a',
    'FECHA_CLASES': '#rangoFechas > a > div.datedisplay',
    'BUTTON_PERZONALIZED_RANGE': '/html/body/div[8]/div[3]/ul/li[8]',
    'SELECT_DESDE_MONTH_FIND_DATES': '/html/body/div[8]/div[2]/div/table/thead/tr[1]/th[2]/select[1]',
    'SELECT_DESDE_YEAR_FIND_DATES': '/html/body/div[8]/div[2]/div/table/thead/tr[1]/th[2]/select[2]',
    'FIRST_DAY_RANGE': '/html/body/div[8]/div[2]/div/table/tbody/tr[1]/td[1]',
    'SELECT_HASTA_YEAR_FIND_DATES': '/html/body/div[8]/div[1]/div/table/thead/tr[1]/th[2]/select[2]',
    'SELECT_HASTA_MONTH_FIND_DATES': '/html/body/div[8]/div[1]/div/table/thead/tr[1]/th[2]/select[1]',
    'LAST_DAY_RANGE': '/html/body/div[8]/div[1]/div/table/tbody/tr[5]/td[7]',
    'BUTTON_ACEPT_DATES': '/html/body/div[8]/div[3]/div/button[1]',
    'RECORD_TABLE': '/html/body/div[3]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/div[1]/table/tbody',
    'BUTTON_DELETE_COMPLETE': '/html/body/div[5]/div/div/form/div[3]/input',
    'BUTTON_NEXT_PAGE_1': '/html/body/div[3]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/div[2]/ul/li[6]/a',
    'BUTTON_NEXT_PAGE_2': '/html/body/div[3]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/div[2]/ul/li[7]/a',
}


# Tamaño de Pantalla
driver = webdriver.Chrome()
driver.maximize_window()

# Utilidades
def click_element_by_xpath(xpath, timeout=4):
    WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.XPATH, xpath)))
    driver.find_element(By.XPATH, xpath).click()

def click_element_by_css(css_selector, timeout=4):
    WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.CSS_SELECTOR, css_selector)))
    driver.find_element(By.CSS_SELECTOR, css_selector).click()

def select_option_by_xpath(xpath, option_value):
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    element = driver.find_element(By.XPATH, xpath)
    Select(element).select_by_value(option_value)
    
from selenium.webdriver.common.by import By

print(dir(By))

# Funciones principales
def open_page():
    driver.get(url_login)

def login():
    WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CSS_SELECTOR, xpaths['TXTBOX_USERNAME'])))
    driver.find_element(By.CSS_SELECTOR, xpaths['TXTBOX_USERNAME']).send_keys(user)
    driver.find_element(By.CSS_SELECTOR, xpaths['TXTBOX_PASSWORD']).send_keys(password)
    click_element_by_css(xpaths['BUTTON_SUBMIT'])

    try:
        click_element_by_css(xpaths['BUTTON_ADMINISTRATIVOS'], 3)
    except Exception:
        logger.info('No se encontró mensaje de administrativos')

    logger.info('Login exitoso')

def go_to_virtual_aulas():
    try:
        click_element_by_css(xpaths['MENU_ACADEMICO'])
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR, xpaths['MENU_EDUCACION_VIRTUAL'])))
        menu = driver.find_element(By.CSS_SELECTOR, xpaths['MENU_EDUCACION_VIRTUAL'])
        ActionChains(driver).move_to_element(menu).perform()
        click_element_by_css(xpaths['MENU_AULAS_VIRTUALES'])
        click_element_by_css(xpaths['BUTTON_CLASES_FINALIZADAS'])
        time.sleep(2)
    except Exception as e:
        logger.error(f"Error en go_to_virtual_aulas: {e}")

def select_dates():
    click_element_by_css(xpaths['FECHA_CLASES'])
    click_element_by_xpath(xpaths['BUTTON_PERZONALIZED_RANGE'])
    select_option_by_xpath(xpaths['SELECT_DESDE_MONTH_FIND_DATES'], '11')
    select_option_by_xpath(xpaths['SELECT_DESDE_YEAR_FIND_DATES'], '2024')
    click_element_by_xpath(xpaths['FIRST_DAY_RANGE'])
    select_option_by_xpath(xpaths['SELECT_HASTA_YEAR_FIND_DATES'], '2024')
    select_option_by_xpath(xpaths['SELECT_HASTA_MONTH_FIND_DATES'], '11')
    click_element_by_xpath(xpaths['LAST_DAY_RANGE'])
    click_element_by_xpath(xpaths['BUTTON_ACEPT_DATES'])
    time.sleep(2)

def delete_records():
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpaths['RECORD_TABLE'])))
    for j in range(18):
        try:
            if j == 1:
                click_element_by_xpath(xpaths['BUTTON_NEXT_PAGE_1'])
            elif j > 1:
                click_element_by_xpath(xpaths['BUTTON_NEXT_PAGE_2'])
        except Exception:
            print(f'Error cambiando de página en iteración {j}')

        for k in range(5):
            try:
                if k > 0:
                    click_element_by_xpath(f'/html/body/div[3]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/div[2]/ul/li[{k+1}]/a')
                for i in range(13):
                    try:
                        time.sleep(2)
                        delete_xpath = f'/html/body/div[3]/div/div[1]/div[2]/div[2]/div/div[1]/div[2]/div/div[1]/table/tbody/tr[{i}]/td[5]/div/div[2]/a[3]/i'
                        WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.XPATH, delete_xpath)))
                        driver.find_element(By.XPATH, delete_xpath).click()
                        click_element_by_xpath(xpaths['BUTTON_DELETE_COMPLETE'])
                        print(f'Registro eliminado: {delete_xpath}')
                    except Exception:
                        print(f'Registro no encontrado: {i}')
            except Exception:
                print(f'Error en subpaginación: {k}')

# Ejecución
if __name__ == '__main__':
    open_page()
    login()
    time.sleep(5)
    go_to_virtual_aulas()
    select_dates()
    delete_records()
