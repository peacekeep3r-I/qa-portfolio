from playwright.sync_api import Page, expect

#Para economizar código, y que los casos queden más concisos, vamos a pasar a declarar los pasos del login como una función, ya que son pasos que se repiten en todos los casos.
def login(page: Page, usuario="standard_user", clave="secret_sauce"):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", usuario)
    page.fill("#password", clave)
    page.click("#login-button")


#TEST-003 - Agregar producto a carrito
def test_agregar_al_carrito(page: Page):
    login(page)
    page.click("#add-to-cart-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")