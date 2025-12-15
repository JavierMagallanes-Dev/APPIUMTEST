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


"""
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


def go_to_social_media(driver):
    time.sleep(2)
    activity = driver.current_activity
    print(f"📱 Activity actual: {activity}")

    if "LoginActivity" in activity:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etEmail") \
            .send_keys(LOGIN_EMAIL)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etPassword") \
            .send_keys(LOGIN_PASSWORD)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSignIn").click()
        time.sleep(4)
        activity = driver.current_activity

    if "HomeActivity" in activity:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/layoutSocialMedia").click()
        time.sleep(2)


def create_video_if_needed(driver):
    """Crea un video si no hay ninguno"""
    try:
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnMenu")
        print("ℹ️ Ya existe al menos un video")
    except:
        print("➕ No hay videos, creando uno...")
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/fabAddLink").click()
        time.sleep(1)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/chipSelectYouTube").click()
        time.sleep(1)
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/etUrl") \
            .send_keys("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnSave").click()
        time.sleep(4)
        print("✅ Video creado")


# ============================================
# TEST ELIMINAR VIDEO
# ============================================

def test_delete_video():
    """ELIMINAR VIDEO GUARDADO"""
    print("\n🧪 TEST: ELIMINAR VIDEO")

    driver = webdriver.Remote(
        appium_server_url,
        options=UiAutomator2Options().load_capabilities(capabilities)
    )

    try:
        go_to_social_media(driver)
        create_video_if_needed(driver)

        print("🗑️ Abriendo menú del video...")
        menu_button = driver.find_element(AppiumBy.ID, "com.example.myapplicationmyday:id/btnMenu")
        menu_button.click()
        time.sleep(1)

        print("🗑️ Seleccionando Eliminar...")
        driver.find_element(
            AppiumBy.XPATH,
            "//android.widget.TextView[@text='Eliminar']"
        ).click()
        time.sleep(1)

        print("✅ Confirmando eliminación...")
        driver.find_element(
            AppiumBy.XPATH,
            "//android.widget.Button[@text='Eliminar']"
        ).click()
        time.sleep(3)

        take_screenshot(driver, "video_deleted")
        print("🎉 TEST EXITOSO: Video eliminado correctamente")

    finally:
        driver.quit()


# ============================================
# MAIN
# ============================================

if __name__ == "__main__":
    test_delete_video()
