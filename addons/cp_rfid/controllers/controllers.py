from odoo import http
from odoo.http import request

class controller_rfid(http.Controller):

    @http.route('/cp_rfid/hello', auth='public', type='http', methods=['GET'])
    def hello(self, **kwargs):
        return f"Olá! Parâmetros recebidos: {kwargs}"
