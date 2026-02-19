# Daj Vehicles - Gestión de Vehículos

## Descripción

El módulo **Daj Vehicles** permite gestionar vehículos de una empresa, su historial de asignaciones a empleados, el equipamiento adicional y el estado actual de cada vehículo.  
Incluye vistas **formulario**, **kanban**, y gestión de **informes**.

Funcionalidades principales:

- Registro de vehículos con información completa (marca, modelo, matrícula, VIN, año, tipo de combustible, tipo de vehículo).  
- Gestión del estado del vehículo: `Disponible`, `En uso`, `Mantenimiento` o `Fuera de servicio`.  
- Historial de asignaciones a empleados con fechas de inicio y fin.  
- Equipamiento asociado a cada vehículo (Many2many).  
- Imágenes de vehículos para identificación visual.  
- Validaciones automáticas:  
  - Nombre generado automáticamente a partir de marca, modelo y matrícula.  
  - Matrícula y VIN únicos.  
  - Evita que un mismo vehículo tenga dos asignaciones que se solapen en fechas.  

---

## Modelos

### `daj_vehicles.vehicle`
Representa un vehículo de la flota.

Campos principales:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `name` | Char | Nombre del vehículo (marca + modelo + matrícula, autogenerado) |
| `image` | Binary | Imagen del vehículo |
| `license_plate` | Char | Matrícula del vehículo (única) |
| `brand` | Char | Marca del vehículo |
| `model` | Char | Modelo del vehículo |
| `year` | Integer | Año de fabricación |
| `vin` | Char | Número de bastidor (único) |
| `fuel_type` | Selection | Tipo de combustible (`gasoline`, `diesel`, `electric`, `hybrid`) |
| `state` | Selection | Estado del vehículo (`available`, `in_use`, `maintenance`, `out_of_service`) |
| `vehicle_type_id` | Many2one | Tipo o categoría del vehículo |
| `employee_id` | Many2one | Empleado asignado actualmente (autocalculado) |
| `mileage` | Integer | Kilometraje actual del vehículo (para una futura actualización en la que se incluyan mantenimientos) |
| `purchase_date` | Date | Fecha de compra |
| `active` | Boolean | Indica si el vehículo está activo en el sistema |
| `assignment_ids` | One2many | Historial de asignaciones del vehículo |
| `equipment_ids` | Many2many | Equipamiento asociado al vehículo |

---

### `daj_vehicles.assignment`
Representa una asignación de un vehículo a un empleado.

Campos principales:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `vehicle_id` | Many2one | Vehículo asignado |
| `employee_id` | Many2one | Empleado asignado |
| `start_date` | Date | Fecha de inicio de la asignación |
| `end_date` | Date | Fecha de fin de la asignación |
| `notes` | Text | Notas adicionales sobre la asignación |

---

### `daj_vehicles.vehicle_type`
Representa los tipos de vehículo posibles.

Campos principales:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `name` | Char | Nombre descriptivo del tipo |
| `code` | Char | Código interno del tipo |
| `Description` | Text | Descripción detallada del tipo |
| `image` | Binary | Imagen representativa del tipo |
| `vehicle_ids` | One2many | Vehículos que pertenecen a este tipo |

---

### `daj_vehicles.equipment`
Representa equipamiento adicional que puede asociarse a un vehículo.

Campos principales:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `name` | Char | Nombre del equipamiento |
| `description` | Text | Descripción del equipamiento |
| `vehicle_ids` | Many2many | Vehículos a los que está asociado el equipamiento |

---

## Vistas

### Formulario
- Muestra toda la información del vehículo, incluyendo imagen, estado, equipamiento y historial de asignaciones.  
- Equipamiento se muestra solo en **una sección**, evitando duplicidad.  

### Kanban
- Vista de tarjetas para visualizar rápidamente el estado de los vehículos.  
- Cada tarjeta incluye:
  - Imagen del vehículo.
  - Nombre, matrícula, empleado asignado y estado.  
- Tarjetas clicables para abrir el formulario.  
- Color y diseño dinámico según el estado del vehículo.

---

## Informes
- Generación de informes en PDF de los vehículos y sus asignaciones.  
- Incluye información básica del vehículo, equipamiento y asignaciones.  

---

## Reglas de negocio

- Nombre del vehículo generado automáticamente al crear o modificar marca, modelo o matrícula.  
- Evita solapamiento de asignaciones para un mismo vehículo.  
- Estado del vehículo calculado automáticamente según asignaciones y fechas actuales.  
- Matrícula y VIN únicos en la base de datos.  

---

## Instalación

1. Copiar el módulo `daj_vehicles` dentro de la carpeta `addons` de Odoo.  
2. Actualizar la lista de módulos desde **Apps**.  
3. Instalar el módulo `Daj Vehicles`.  

---

## Dependencias

- Módulo base de **Odoo** (`base`).  
- Módulo **HR** (`hr`) para gestionar empleados y asignaciones.
- Módulo **Mail** (`mail`) para poder tener conversaciones internas en las asignaciones.

---

## Uso

1. Ir a **Flota / Vehículos**.  
2. Crear un nuevo vehículo con sus datos y asignar equipamiento si aplica.  
3. Registrar asignaciones a empleados desde la pestaña "Historial de Asignaciones".  
4. Consultar el estado del vehículo en el formulario o en la vista Kanban.  
5. Generar informes PDF desde el menú correspondiente.  

---

## Estilo y UX

- Kanban con colores y tarjetas grandes para rápida identificación del estado del vehículo.  
- Formulario dividido en secciones claras: Imagen, Información General, Equipamiento, Asignaciones.  
- Campos autocalculados para reducir errores humanos.
