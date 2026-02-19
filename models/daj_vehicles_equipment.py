# -*- coding: utf-8 -*-

from odoo import models, fields

class DajVehiclesEquipment(models.Model):
    _name = 'daj_vehicles.equipment'
    _description = 'Equipamiento del Vehículo'
    
    name = fields.Char(string='Nombre', help='Nombre del equipamiento del vehículo.')
    description = fields.Text(string='Descripción', help='Descripción detallada del equipamiento del vehículo.')
    vehicle_ids = fields.Many2many(
        'daj_vehicles.vehicle', relation='daj_rel_veh_equip', string='Vehículos', help='Vehículos a los que pertenece este equipamiento.')