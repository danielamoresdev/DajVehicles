# -*- coding: utf-8 -*-
{
    'name': "Gestión de Vehículos Internos",

    'summary': "Gestión interna de la flota de vehículos de la empresa, incluyendo asignaciones a empleados y control de estado.",

    'description': """
Gestión interna de la flota de vehículos de la empresa, incluyendo asignaciones a empleados y control de estado.
    """,

    'author': "Daniel Amores",
    'website': "https://github.com/danielamoresdev/SGE-odoo-devA-15/tree/main/odoo/addons/daj_vehicles",

    'category': 'Services',
    'version': '1.0',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'hr',
        'mail'
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/daj_vehicles_vehicle.xml',
        'views/daj_vehicles_assignment.xml',
        'views/daj_vehicles_vehicletype.xml',
        'views/daj_vehicles_equipment.xml',
        'views/menus.xml',
        'reports/vehicle_report.xml',
        'reports/vehicle_report_template.xml',
    ],
    'demo': [
        'demo/daj_vehicles_vehicle_type_demo.xml',
        'demo/daj_vehicles_equipment_demo.xml',
        'demo/daj_vehicles_vehicle_demo.xml',
        'demo/daj_vehicles_assignment_demo.xml',
    ],
    'application': True,
}
