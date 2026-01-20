# -*- coding: utf-8 -*-
from odoo import models, fields


class ListaTareas(models.Model):
    _name = 'lista_tareas.lista'
    _description = 'Llista de tasques'

    tarea = fields.Char(string="Tarea", required=True)
    prioridad = fields.Integer(string="Prioridad")
    urgente = fields.Boolean(string="Urgente")
    realizada = fields.Boolean(string="Realizada")

    fecha_asignada = fields.Date(string="Fecha Asignada", default=fields.Date.today)
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('proceso', 'En Proceso'),
        ('finalizado', 'Finalizado'),
    ], string="Estado", default='borrador')
    color = fields.Integer()