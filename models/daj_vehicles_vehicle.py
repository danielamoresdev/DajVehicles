# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import date

class DajVehiclesVehicle(models.Model):
    _name = 'daj_vehicles.vehicle'
    _description = 'Vehículo'

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            brand = vals.get('brand', '')
            model = vals.get('model', '')
            license_plate = vals.get('license_plate', '')
            if brand or model or license_plate:
                vals['name'] = f"{brand} {model} ({license_plate})"
        return super().create(vals_list)

    def write(self, vals):
        for rec in self:
            brand = vals.get('brand', rec.brand)
            model = vals.get('model', rec.model)
            license_plate = vals.get('license_plate', rec.license_plate)
            if any(k in vals for k in ['brand', 'model', 'license_plate']):
                rec.name = f"{brand} {model} ({license_plate})"
        return super().write(vals)

    def name_get(self):
        return [(rec.id, f"{rec.brand} {rec.model} ({rec.license_plate})") for rec in self]

    @api.depends('assignment_ids.start_date', 'assignment_ids.end_date')
    def _compute_employee_assignment(self):
        today = date.today()
        for vehicle in self:
            ongoing_assignments = vehicle.assignment_ids.filtered(
                lambda a: not a.end_date or a.end_date >= today
            )
            if ongoing_assignments:
                last_assignment = ongoing_assignments.sorted(
                    key=lambda a: a.start_date, reverse=True
                )[0]
                vehicle.employee_id = last_assignment.employee_id
            else:
                vehicle.employee_id = False

    @api.depends('assignment_ids.start_date', 'assignment_ids.end_date')
    def _compute_state_from_assignment(self):
        today = date.today()
        for vehicle in self:
            ongoing_assignments = vehicle.assignment_ids.filtered(
                lambda a: not a.end_date or a.end_date >= today
            )
            if ongoing_assignments:
                vehicle.state = 'in_use'
            elif vehicle.state not in ['maintenance', 'out_of_service']:
                vehicle.state = 'available'

    name = fields.Char(string='Nombre del Vehículo', readonly=True, help="Se genera automáticamente a partir de la marca, modelo y matrícula.")
    image = fields.Binary(string='Foto del Vehículo', attachment=True, help='Imagen del vehículo para identificarlo visualmente.')
    license_plate = fields.Char(string='Matrícula', required=True, help="Número de matrícula del vehículo.")
    brand = fields.Char(string='Marca', required=True, help="Marca del vehículo.")
    model = fields.Char(string='Modelo', required=True, help="Modelo del vehículo.")
    year = fields.Integer(string='Año', help="Año de fabricación del vehículo.")
    vin = fields.Char(string='Número de Bastidor', required=True, help="Número de identificación del vehículo (VIN).")
    fuel_type = fields.Selection([
        ('gasoline', 'Gasolina'),
        ('diesel', 'Diésel'),
        ('electric', 'Eléctrico'),
        ('hybrid', 'Híbrido')
    ], string='Tipo de Combustible', default="gasoline", help="Tipo de combustible que utiliza el vehículo.")
    state = fields.Selection([
        ('available', 'Disponible'),
        ('in_use', 'En uso'),
        ('maintenance', 'Mantenimiento'),
        ('out_of_service', 'Fuera de servicio')
    ], string='Estado', compute='_compute_state_from_assignment', store=True, help="Estado actual del vehículo.")
    vehicle_type_id = fields.Many2one('daj_vehicles.vehicle_type', string='Tipo de Vehículo', help="Tipo o categoría del vehículo.")
    employee_id = fields.Many2one(
        'hr.employee',
        string='Empleado Asignado',
        compute='_compute_employee_assignment',
        store=True,
        help="Empleado al que está asignado actualmente el vehículo."
    )
    mileage = fields.Integer(string='Kilometraje', help="Kilometraje actual del vehículo.")
    purchase_date = fields.Date(string='Fecha de Compra', help="Fecha en que se compró el vehículo.")
    active = fields.Boolean('Activo', default=True, help="Indica si el vehículo está activo en el sistema.")
    assignment_ids = fields.One2many(
        'daj_vehicles.assignment', 'vehicle_id',
        string='Asignaciones', help="Historial de asignaciones del vehículo a empleados."
    )
    equipment_ids = fields.Many2many(
        'daj_vehicles.equipment', relation='daj_rel_veh_equip', string='Equipamiento', help="Equipamiento adicional asociado al vehículo."
    )

    _sql_constraints = [
        ('license_plate_unique', 'unique(license_plate)', 'La matrícula debe ser única.'),
        ('vin_unique', 'unique(vin)', 'El número de bastidor (VIN) debe ser único.')
    ]