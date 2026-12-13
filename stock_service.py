import json
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import urlopen
from common import JsonHandler

STOCK = {101: 12, 102: 30, 103: 7}
PRODUCT_URL = 'http://127.0.0.1:8001/products'


class StockService(JsonHandler):
    def do_GET(self):
        product_id = self.get_id('stock')
        if product_id is None:
            return self.respond(404, {'error': 'Nieznany endpoint'})

        self.log_message('MAGAZYN: odebrano zapytanie o produkt %s', product_id)
        url = f'{PRODUCT_URL}/{product_id}'
        self.log_message('MAGAZYN: wysylam GET %s', url)
        try:
            with urlopen(url, timeout=3) as response:
                product = json.load(response)
                self.log_message('MAGAZYN: odpowiedz Serwisu Produktow: %s', response.status)
        except HTTPError as error:
            self.log_message('MAGAZYN: odpowiedz Serwisu Produktow: %s', error.code)
            if error.code == 404:
                return self.respond(404, {'error': 'Produkt nie istnieje', 'id': product_id})
            return self.respond(502, {'error': 'Blad Serwisu Produktow'})
        except (URLError, TimeoutError, ValueError) as error:
            self.log_message('MAGAZYN: blad komunikacji: %s', error)
            return self.respond(503, {'error': 'Serwis Produktow niedostepny'})

        result = {**product, 'quantity': STOCK.get(product_id, 0)}
        self.log_message('MAGAZYN: zwracam dane i stan magazynowy -> 200')
        self.respond(200, result)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8002), StockService) as server:
        print('Serwis Magazynowy nasluchuje na http://127.0.0.1:8002', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('Zatrzymano Serwis Magazynowy.')
