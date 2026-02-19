# -*- coding: utf-8 -*-
from odoo import models, fields

class DajVehiclesVehicleType(models.Model):
    _name = 'daj_vehicles.vehicle_type'
    _description = 'Tipo de Vehículo'

    name = fields.Char(string='Nombre del Tipo', required=True, help="Nombre descriptivo del tipo de vehículo.")
    code = fields.Char(string='Código', required=True, help="Código interno del tipo de vehículo.")
    description = fields.Text(string='Descripción', help="Descripción detallada del tipo de vehículo.")
    image = fields.Binary(string='Imagen del Tipo', attachment=True, help="Imagen representativa del tipo de vehículo.")

    vehicle_ids = fields.One2many('daj_vehicles.vehicle', 'vehicle_type_id', string='Vehículos', help="Vehículos que pertenecen a este tipo.")
