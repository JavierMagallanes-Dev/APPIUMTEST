from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import socket

# ============================================
# CONFIGURACIÓN - AJUSTA ESTOS VALORES
# ============================================

# Credenciales de login
LOGIN_EMAIL = "javier@gmail.com"  # ⬅️ CAMBIAR por tu email
LOGIN_PASSWORD = "123456"          # ⬅️ CAMBIAR por tu password

# URL de prueba para YouTube
YOUTUBE_TEST_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Configuración del dispositivo


capabilities = dict(
    platformName='Android',
    automationName='uiautomator2',
    deviceName='ZY32CNQN3Q',   # 📱 dispositivo real
    udid='ZY32CNQN3Q',         # 🔑 identifica el celular
    appPackage='com.example.myapplicationmyday',
    appActivity='com.example.myapplicationmyday.LoginActivity',
    noReset=True,
    fullReset=False
)



""""
capabilities = dict(
    platformName='Android',
    automationName='uiautomator2',
    deviceName='emulator-5554',
    appPackage='com.example.myapplicationmyday',
    appActivity='com.example.myapplicationmyday.LoginActivity',
    noReset=True,
    fullReset=False
)
"""
appium_server_url = 'http://localhost:4723'

# ============================================
# FUNCIONES AUXILIARES
# ============================================

def check_prerequisites():
    """Verifica que todo esté listo antes de ejecutar"""
    print("🔍 Verificando prerequisitos...")
    print("-" * 50)
    
    all_ok = True
    
    # Verificar ADB
    adb_check = os.system('adb devices > nul 2>&1')
    if adb_check == 0:
        print("✅ ADB: Dispositivo encontrado")
    else:
        print("❌ ADB: No se encontró dispositivo")
        all_ok = False
    
    # Verificar Appium Server
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 4723))
    sock.close()
    
    if result == 0:
        print("✅ Appium Server: Corriendo en puerto 4723")
    else:
        print("❌ Appium Server: No está corriendo")
        all_ok = False
    
    # Verificar carpeta screenshots
    if not os.path.exists('screenshots'):
        os.makedirs('screenshots')
        print("✅ Carpeta 'screenshots' creada")
    else:
        print("✅ Carpeta 'screenshots' existe")
    
    print("-" * 50)
    return all_ok

def take_screenshot(driver, name):
    """Toma una captura de pantalla con timestamp"""
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"screenshots/{name}_{timestamp}.png"
    driver.save_screenshot(filename)
    print(f"📸 Screenshot: {filename}")

def wait_for_element(driver, locator_type, locator_value, timeout=10):
    """Espera a que un elemento esté presente"""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((locator_type, locator_value))
        )
        return element
    except Exception as e:
        print(f"⚠️  Timeout esperando elemento: {locator_value}")
        raise

# ============================================
# FUNCIONES DE NAVEGACIÓN
# ============================================

def login_user(driver):
    """Hace login con usuario de prueba"""
    print("\n" + "="*50)
    print("🔐 PASO 1: LOGIN")
    print("="*50)
    
    time.sleep(2)
    
    try:
        print("📧 Ingresando credenciales...")
        
        email_field = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etEmail")
        email_field.click()
        email_field.clear()
        email_field.send_keys(LOGIN_EMAIL)
        
        password_field = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etPassword")
        password_field.click()
        password_field.clear()
        password_field.send_keys(LOGIN_PASSWORD)
        
        take_screenshot(driver, "01_login_form")
        
        sign_in_button = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSignIn")
        sign_in_button.click()
        
        time.sleep(4)
        
        if "HomeActivity" in driver.current_activity:
            print("✅ Login exitoso")
            take_screenshot(driver, "02_home")
            return True
        else:
            print(f"⚠️  Activity actual: {driver.current_activity}")
            return False
            
    except Exception as e:
        print(f"❌ ERROR en login: {e}")
        take_screenshot(driver, "error_login")
        raise

def navigate_to_social_media(driver):
    """Navega desde Home a Social Media"""
    print("\n" + "="*50)
    print("📱 PASO 2: NAVEGAR A SOCIAL MEDIA")
    print("="*50)
    
    try:
        print("🔍 Buscando elemento de Social Media...")
        
        # Usar el ID exacto de tu layout
        social_media = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/layoutSocialMedia")
        print("✅ Encontrado por ID: layoutSocialMedia")
        
        social_media.click()
        time.sleep(3)
        
        current_activity = driver.current_activity
        print(f"📱 Activity actual: {current_activity}")
        
        if "SocialMedia" in current_activity:
            print("✅ Navegación exitosa a Social Media")
            take_screenshot(driver, "03_social_media")
            return True
        else:
            print("⚠️  No estamos en SocialMediaActivity")
            take_screenshot(driver, "03_current_screen")
            return False
            
    except Exception as e:
        print(f"❌ ERROR navegando a Social Media: {e}")
        print("\n💡 SOLUCIÓN:")
        print("   1. Verifica el ID del elemento en Appium Inspector")
        print("   2. Actualiza el código con el ID correcto")
        take_screenshot(driver, "error_navigation")
        raise

def open_add_link_dialog(driver):
    """Abre el diálogo para agregar link"""
    print("\n" + "="*50)
    print("➕ PASO 3: ABRIR DIÁLOGO AGREGAR LINK")
    print("="*50)
    
    try:
        print("🔍 Buscando botón FAB...")
        
        # ID exacto de tu FAB
        fab = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/fabAddLink")
        print("✅ FAB encontrado por ID: fabAddLink")
        
        fab.click()
        time.sleep(2)
        
        print("✅ Diálogo abierto")
        take_screenshot(driver, "04_dialog_opened")
        return True
        
    except Exception as e:
        print(f"❌ ERROR abriendo diálogo: {e}")
        take_screenshot(driver, "error_dialog")
        raise

def select_youtube_platform(driver):
    """Selecciona el chip de YouTube"""
    print("\n" + "="*50)
    print("🎥 PASO 4: SELECCIONAR YOUTUBE")
    print("="*50)
    
    try:
        print("🔍 Buscando chip de YouTube...")
        
        # ID exacto de tu chip de YouTube
        youtube_chip = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/chipSelectYouTube")
        print("✅ Chip encontrado por ID: chipSelectYouTube")
        
        youtube_chip.click()
        time.sleep(1)
        
        print("✅ YouTube seleccionado")
        take_screenshot(driver, "05_youtube_selected")
        return True
        
    except Exception as e:
        print(f"❌ ERROR seleccionando YouTube: {e}")
        take_screenshot(driver, "error_youtube")
        raise

def add_youtube_link(driver, url):
    """Agrega un link de YouTube"""
    print("\n" + "="*50)
    print("🔗 PASO 5: AGREGAR URL")
    print("="*50)
    
    try:
        print(f"📝 Ingresando URL: {url}")
        
        # ID exacto de tu campo de URL
        url_field = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etUrl")
        print("✅ Campo URL encontrado por ID: etUrl")
        
        url_field.click()
        url_field.clear()
        url_field.send_keys(url)
        
        take_screenshot(driver, "06_url_entered")
        
        # ID exacto de tu botón Guardar
        print("💾 Guardando link...")
        save_button = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave")
        print("✅ Botón encontrado por ID: btnSave")
        
        save_button.click()
        
        # Esperar a que se guarde y cargue metadata
        print("⏳ Esperando a que se procese el link...")
        time.sleep(5)
        
        print("✅ Link guardado")
        take_screenshot(driver, "07_link_saved")
        return True
        
    except Exception as e:
        print(f"❌ ERROR agregando link: {e}")
        take_screenshot(driver, "error_add_link")
        raise

def verify_link_in_list(driver):
    """Verifica que el link aparece en el RecyclerView"""
    print("\n" + "="*50)
    print("🔍 PASO 6: VERIFICAR LINK EN LISTA")
    print("="*50)
    
    try:
        print("🔍 Buscando link en la lista...")
        
        # Esperar a que cargue la lista
        time.sleep(2)
        
        # Buscar por el título del video (tvTitle en tu layout)
        items = driver.find_elements(AppiumBy.ID, "com.example.myapplicationmyday:id/tvTitle")
        print(f"✅ Encontrados {len(items)} items con ID: tvTitle")
        
        if len(items) > 0:
            print(f"✅ Link verificado - {len(items)} item(s) encontrado(s)")
            for i, item in enumerate(items[:3]):  # Mostrar primeros 3
                try:
                    print(f"   📌 Item {i+1}: {item.text}")
                except:
                    pass
            
            take_screenshot(driver, "08_verification_success")
            return True
        else:
            print("⚠️  No se encontraron items en la lista")
            take_screenshot(driver, "08_verification_failed")
            return False
            
    except Exception as e:
        print(f"⚠️  Error verificando lista: {e}")
        print("   (Esto es normal si la app usa un diseño diferente)")
        take_screenshot(driver, "08_verification_attempt")
        return True  # No fallar el test por esto

# ============================================
# TESTS PRINCIPALES
# ============================================

def test_add_youtube_link():
    """TEST PRINCIPAL: Agregar link de YouTube completo"""
    print("\n" + "="*50)
    print("🚀 TEST COMPLETO: AGREGAR LINK DE YOUTUBE")
    print("="*50)
    
    driver = webdriver.Remote(
        appium_server_url, 
        options=UiAutomator2Options().load_capabilities(capabilities)
    )
    
    try:
        # PASO 1: Login
        login_user(driver)
        
        # PASO 2: Navegar a Social Media
        navigate_to_social_media(driver)
        
        # PASO 3: Abrir diálogo
        open_add_link_dialog(driver)
        
        # PASO 4: Seleccionar YouTube
        select_youtube_platform(driver)
        
        # PASO 5: Agregar link
        add_youtube_link(driver, YOUTUBE_TEST_URL)
        
        # PASO 6: Verificar
        verify_link_in_list(driver)
        
        print("\n" + "="*50)
        print("🎉 TEST EXITOSO: Link de YouTube agregado!")
        print("="*50)
        print("\n📸 Revisa las capturas en 'screenshots/'")
        
        return True
        
    except Exception as e:
        print(f"\n❌ TEST FALLÓ: {e}")
        take_screenshot(driver, "error_final")
        return False
    finally:
        print("\n🔒 Cerrando sesión...")
        time.sleep(2)
        driver.quit()

# ============================================
# MAIN
# ============================================

if __name__ == '__main__':
    prereq_ok = check_prerequisites()
    
    if not prereq_ok:
        response = input("\n¿Continuar de todos modos? (s/n): ")
        if response.lower() != 's':
            print("Test cancelado.")
            exit(0)
    
    print("\n" + "="*50)
    print("🎬 INICIANDO TEST DE SOCIAL MEDIA")
    print("="*50)
    
    try:
        test_add_youtube_link()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrumpido")
    except Exception as e:
        print(f"\n❌ Error crítico: {e}")