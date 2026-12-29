from playwright.sync_api import Page, expect

#Para economizar código, y que los casos queden más concisos, vamos a pasar a declarar los pasos del login como una función, ya que son pasos que se repiten en todos los casos.
def login(page: Page, usuario="standard_user", clave="secret_sauce"):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", usuario)
    page.fill("#password", clave)
    page.click("#login-button")

#TEST-001 - Login OK usuario valido
def test_login_ok(page: Page):
    login(page)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

#TEST-002 - Login NO OK usuario bloqueado
def test_login_usuario_bloqueado(page: Page):
    login(page, "locked_out_user") #en este test particular, como estamos usando un usuario distinto al "standard", pasamos el usuario bloqueado en los parámetros.
    expect(page.locator("[data-test='error']")).to_contain_text("locked out")