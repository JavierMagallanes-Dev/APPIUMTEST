from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time
import os

# ============================================
# CONFIGURACIÓN
# ============================================

LOGIN_EMAIL = "javier@gmail.com"
LOGIN_PASSWORD = "123456"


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

def take_screenshot(driver, name):
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    driver.save_screenshot(f"screenshots/{name}_{timestamp}.png")


def go_to_add_youtube(driver):
    """
    Navega de forma segura hasta el diálogo 'Agregar link YouTube'
    manejando correctamente noReset=True
    """
    time.sleep(2)
    activity = driver.current_activity
    print(f"📱 Activity actual: {activity}")

    # 1️⃣ Login solo si estamos en LoginActivity
    if "LoginActivity" in activity:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etEmail") \
            .send_keys(LOGIN_EMAIL)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etPassword") \
            .send_keys(LOGIN_PASSWORD)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSignIn").click()
        time.sleep(4)
        activity = driver.current_activity

    # 2️⃣ Ir a Social Media solo si estamos en Home
    if "HomeActivity" in activity:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/layoutSocialMedia").click()
        time.sleep(2)
        activity = driver.current_activity

    # 3️⃣ Abrir diálogo Agregar Link si no está abierto
    if "SocialMediaActivity" in activity:
        try:
            driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/fabAddLink").click()
            time.sleep(1)
        except:
            print("ℹ️ Diálogo ya abierto")

    # 4️⃣ Seleccionar YouTube si no está seleccionado
    try:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/chipSelectYouTube").click()
        time.sleep(1)
    except:
        print("ℹ️ YouTube ya seleccionado")


# ============================================
# TESTS DE URL INVÁLIDA
# ============================================

def test_invalid_url_empty():
    """URL VACÍA"""
    print("\n🧪 TEST: URL VACÍA")

    driver = webdriver.Remote(appium_server_url, options=UiAutomator2Options().load_capabilities(capabilities))
    try:
        go_to_add_youtube(driver)

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave").click()
        time.sleep(2)

        assert "SocialMediaActivity" in driver.current_activity
        take_screenshot(driver, "invalid_url_empty")
        print("✅ Validación correcta: URL vacía rechazada")

    finally:
        driver.quit()


def test_invalid_url_text():
    """TEXTO NO URL"""
    print("\n🧪 TEST: TEXTO NO URL")

    driver = webdriver.Remote(appium_server_url, options=UiAutomator2Options().load_capabilities(capabilities))
    try:
        go_to_add_youtube(driver)

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etUrl") \
            .send_keys("esto no es una url")

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave").click()
        time.sleep(2)

        assert "SocialMediaActivity" in driver.current_activity
        take_screenshot(driver, "invalid_url_text")
        print("✅ Validación correcta: Texto inválido rechazado")

    finally:
        driver.quit()


def test_invalid_url_no_protocol():
    """URL SIN HTTP/HTTPS"""
    print("\n🧪 TEST: URL SIN PROTOCOLO")

    driver = webdriver.Remote(appium_server_url, options=UiAutomator2Options().load_capabilities(capabilities))
    try:
        go_to_add_youtube(driver)

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etUrl") \
            .send_keys("www.youtube.com/watch?v=123")

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave").click()
        time.sleep(2)

        assert "SocialMediaActivity" in driver.current_activity
        take_screenshot(driver, "invalid_url_no_protocol")
        print("✅ Validación correcta: Protocolo requerido")

    finally:
        driver.quit()


def test_invalid_url_other_platform():
    """URL DE OTRA PLATAFORMA"""
    print("\n🧪 TEST: URL DE OTRA PLATAFORMA")

    driver = webdriver.Remote(appium_server_url, options=UiAutomator2Options().load_capabilities(capabilities))
    try:
        go_to_add_youtube(driver)

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etUrl") \
            .send_keys("https://www.facebook.com/test")

        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave").click()
        time.sleep(2)

        assert "SocialMediaActivity" in driver.current_activity
        take_screenshot(driver, "invalid_url_other_platform")
        print("✅ Validación correcta: Plataforma incorrecta")

    finally:
        driver.quit()


# ============================================
# MAIN
# ============================================

if __name__ == "__main__":
    test_invalid_url_empty()
    test_invalid_url_text()
    test_invalid_url_no_protocol()
    test_invalid_url_other_platform()
