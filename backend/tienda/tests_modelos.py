from decimal import Decimal

from django.test import TestCase

from tienda.models import Categoria, Marca, Producto


class ProductoModelTest(TestCase):

    def setUp(self):
        self.categoria = Categoria.objects.create(nombre='Frenos')
        self.marca = Marca.objects.create(nombre='Bosch', descripcion='Autopartes')

    def crear_producto(self, **extra):
        datos = dict(
            nombre='Pastillas',
            precio=15000,
            precio_mayorista=12000,
            descripcion='Pastillas de freno',
            stock=10,
            categoria=self.categoria,
            peso=Decimal('1.50'),
            largo=10,
            ancho=10,
            alto=5,
        )
        datos.update(extra)
        producto = Producto.objects.create(**datos)
        producto.marca.add(self.marca)
        return producto

    def test_str_devuelve_el_nombre(self):
        self.assertEqual(str(self.crear_producto()), 'Pastillas')

    def test_categoria_esta_activa_por_defecto(self):
        self.assertTrue(self.categoria.activa)

    def test_producto_queda_asociado_a_categoria_y_marca(self):
        producto = self.crear_producto()
        self.assertEqual(producto.categoria, self.categoria)
        self.assertIn(self.marca, producto.marca.all())
        self.assertIn(producto, self.categoria.productos.all())

    def test_stock_y_precios_se_guardan_como_se_ingresan(self):
        producto = self.crear_producto(stock=3, precio=20000, precio_mayorista=18000)
        producto.refresh_from_db()
        self.assertEqual((producto.stock, producto.precio, producto.precio_mayorista), (3, 20000, 18000))

    def test_borrar_categoria_borra_sus_productos(self):
        self.crear_producto()
        self.categoria.delete()
        self.assertEqual(Producto.objects.count(), 0)

    def test_producto_sin_stock_conserva_cero(self):
        producto = self.crear_producto(stock=0)
        producto.refresh_from_db()
        self.assertEqual(producto.stock, 0)
