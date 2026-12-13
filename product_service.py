from http.server import ThreadingHTTPServer
from common import JsonHandler

PRODUCTS = {
    101: {'id': 101, 'name': 'Monitor', 'price': 899.99},
    102: {'id': 102, 'name': 'Klawiatura', 'price': 249.99},
    103: {'id': 103, 'name': 'Sluchawki', 'price': 399.99},
}


class ProductService(JsonHandler):
    def do_GET(self):
        product_id = self.get_id('products')
        if product_id is None:
            return self.respond(404, {'error': 'Nieznany endpoint'})

        self.log_message('PRODUKTY: odebrano zapytanie o produkt %s', product_id)
        product = PRODUCTS.get(product_id)
        if product is None:
            self.log_message('PRODUKTY: nie znaleziono produktu %s -> 404', product_id)
            return self.respond(404, {'error': 'Produkt nie istnieje', 'id': product_id})

        self.log_message('PRODUKTY: znaleziono %s -> 200', product['name'])
        self.respond(200, product)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8001), ProductService) as server:
        print('Serwis Produktow nasluchuje na http://127.0.0.1:8001', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('Zatrzymano Serwis Produktow.')
