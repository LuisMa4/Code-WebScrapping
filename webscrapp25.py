from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def obtener_coincidencias_empleo(link, empleo):
    # Usamos webdriver_manager para gestionar el chromedriver automáticamente
    service = Service(ChromeDriverManager().install())  # Selenium se encargará de instalar el chromedriver
    driver = webdriver.Chrome(service=service)  # Iniciar el navegador con el servicio configurado
    
    # Abrir la página proporcionada
    driver.get(link)
    
    # Esperar que la página cargue completamente
    time.sleep(3)  # Esperamos 3 segundos para asegurar que la página haya cargado
    
    # Inicializar el contador de coincidencias
    total_coincidencias = 0
    page = 1
    
    while True:
        # Buscar todas las ofertas de trabajo (por la clase 'post-title entry-title')
        ofertas = driver.find_elements(By.CLASS_NAME, 'post-title.entry-title')

        # Buscar coincidencias en los títulos de los trabajos
        for oferta in ofertas:
            if empleo.lower() in oferta.text.lower():
                total_coincidencias += 1

        # Intentar encontrar el ícono o botón para la siguiente página
        try:
            # Esperar explícitamente a que el botón de la siguiente página sea visible (aumentamos el tiempo a 20 segundos)
            next_button = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, '//i[contains(@class, "next") or contains(@class, "arrow")]'))
            )
            
            # Hacer clic en el botón siguiente (ícono)
            next_button.click()
            page += 1
            print(f"Pasando a la página {page}...")
            time.sleep(3)  # Esperar para cargar la siguiente página
        except:
            # Si no encontramos el botón de siguiente página, terminamos el scraping
            print("No hay más páginas o no se puede encontrar la siguiente página.")
            break
    
    # Mostrar el total de coincidencias
    print(f"Total de coincidencias para '{empleo}': {total_coincidencias}")
    
    # Cerrar el navegador al final
    driver.quit()

# Ejemplo de uso
link = input("Ingresa el enlace de la página de Portaltrabajo: ")
empleo = input("Ingresa el empleo que buscas: ")
obtener_coincidencias_empleo(link, empleo)
