from decimal import Decimal

from behave import given, then, when
from django.urls import reverse

from tienda.models import Categoria, Marca, Producto


@given('existe un producto llamado "{nombre}" con stock {stock:d}')
def crear_producto(context, nombre, stock):
    categoria = Categoria.objects.create(nombre='Frenos')
    marca = Marca.objects.create(nombre='Bosch', descripcion='Autopartes')
    producto = Producto.objects.create(
        nombre=nombre, precio=15000, precio_mayorista=12000,
        descripcion='Producto de prueba', stock=stock, categoria=categoria,
        peso=Decimal('1.50'), largo=10, ancho=10, alto=5,
    )
    producto.marca.add(marca)


@given('soy un visitante')
def visitante(context):
    pass


@when('consulto la lista de productos')
def consultar_productos(context):
    context.response = context.test.client.get(reverse('lista-productos-api'))


@when('abro la pagina de inicio de sesion')
def abrir_login(context):
    context.response = context.test.client.get(reverse('login'))


@then('la respuesta es exitosa')
def respuesta_exitosa(context):
    assert context.response.status_code == 200, context.response.status_code


@then('la respuesta incluye "{texto}"')
def respuesta_incluye(context, texto):
    assert texto in context.response.content.decode(), texto
