# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class CategoriaTarea(models.Model):
    _name = 'biblioteca.categoria_tarea'
    _description = 'Categorías de Tareas'
    name = fields.Char(string="Nombre de Categoría", required=True)

class Socio(models.Model):
    _name = 'biblioteca.socio'
    _description = 'Socios de la Biblioteca'
    name = fields.Char(string="Nombre", required=True)
    cognom = fields.Char(string="Apellido", required=True)
    identificador = fields.Char(string="ID Socio", required=True)

class Comic(models.Model):
    _name = 'biblioteca.comic'
    _description = 'Información del Cómic'
    name = fields.Char(string="Título del Cómic", required=True)
    autor = fields.Char(string="Autor")

class EjemplarPrestamo(models.Model):
    _name = 'biblioteca.ejemplar'
    _description = 'Ejemplares para Préstamo'

    comic_id = fields.Many2one('biblioteca.comic', string="Cómic", required=True)
    socio_id = fields.Many2one('biblioteca.socio', string="Prestado a")
    data_inici = fields.Date(string="Fecha Inicio", default=fields.Date.today)
    data_retorn_prevista = fields.Date(string="Fecha Prevista Vuelta")

    @api.constrains('data_inici')
    def _check_data_inici(self):
        for rec in self:
            if rec.data_inici and rec.data_inici > fields.Date.today():
                raise ValidationError("La data de préstec no pot ser posterior al dia de hui.")

    @api.constrains('data_retorn_prevista')
    def _check_data_retorn(self):
        for rec in self:
            if rec.data_retorn_prevista and rec.data_retorn_prevista < fields.Date.today():
                raise ValidationError("La data prevista de tornada no pot ser anterior al dia de hui.")

class TareaComic(models.Model):
    _name = 'biblioteca.tarea'
    _description = 'Tareas de la Biblioteca'

    name = fields.Char(string="Descripción", required=True)
    realizada = fields.Boolean(string="Realizada")
    data_limit = fields.Date(string="Fecha Límite")
    vencida = fields.Boolean(string="¿Vencida?", compute="_compute_vencida")
    usuari_assignat = fields.Many2one('res.users', string="Usuario Asignado")
    categoria_id = fields.Many2one('biblioteca.categoria_tarea', string="Categoría")

    @api.depends('data_limit', 'realizada')
    def _compute_vencida(self):
        for rec in self:
            if rec.data_limit and rec.data_limit < fields.Date.today() and not rec.realizada:
                rec.vencida = True
            else:
                rec.vencida = False