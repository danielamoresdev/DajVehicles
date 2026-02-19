# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError # type: ignore

class DajVehiclesAssignment(models.Model):
    _name = 'daj_vehicles.assignment'
    _description = 'Asignación de Vehículo a Empleado'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for rec in self:
            if rec.start_date and rec.end_date and rec.start_date > rec.end_date:
                raise ValidationError("La fecha de asignación no puede ser posterior a la fecha de devolución.")
    
    @api.constrains('vehicle_id', 'start_date', 'end_date')
    def _check_vehicle_date_overlap(self):
        for rec in self:
            if not rec.vehicle_id or not rec.start_date or not rec.end_date:
                continue

            domain = [
                ('id', '!=', rec.id),
                ('vehicle_id', '=', rec.vehicle_id.id),
                ('start_date', '<=', rec.end_date),
                ('end_date', '>=', rec.start_date),
            ]

            overlapping = self.search_count(domain)
            if overlapping:
                raise ValidationError("Este vehículo ya tiene una asignación en ese periodo de tiempo.")

    @api.depends('vehicle_id', 'employee_id', 'start_date', 'end_date')
    def _compute_name(self):
        for rec in self:
            if rec.vehicle_id and rec.employee_id:
                rec.name = (
                    f"{rec.vehicle_id.display_name} -> "
                    f"{rec.employee_id.name} "
                    f"({rec.start_date} - {rec.end_date})"
                )
            else:
                rec.name = "Asignación"

    name = fields.Char(string='Asignación', compute='_compute_name', store=True, tracking=True)
    vehicle_id = fields.Many2one('daj_vehicles.vehicle', string='Vehículo', required=True, help='Vehículo a asignado.', tracking=True)
    employee_id = fields.Many2one('hr.employee', string='Empleado', required=True, help='Empleado al que se le asigna el vehículo.', tracking=True)
    start_date = fields.Date(string='Fecha de Asignación', default=fields.Date.context_today, required=True, help='Fecha en la que se asigna el vehículo.', tracking=True)
    end_date = fields.Date(string='Fecha de Devolución', required=True, help='Fecha en la que se devuelve el vehículo.', tracking=True)
    notes = fields.Text(string='Notas', help='Notas adicionales sobre la asignación del vehículo.', tracking=True)
    