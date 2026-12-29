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

#TEST-004 - Ordenar productos por precio de menor a mayor.
def test_ordenar_por_precio(page: Page):
    login(page)
    page.select_option(".product_sort_container", "lohi")
    primer_precio = page.locator(".inventory_item_price").first.inner_text()
    assert primer_precio == "$7.99"

#TEST-005 - Quitar productos del carrito.
def test_quitar_del_carrito(page: Page):
    login(page)
    page.click("#add-to-cart-sauce-labs-backpack")
    page.click(".shopping_cart_link")
    page.click("#remove-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_count(0)