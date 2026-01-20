# -*- coding: utf-8 -*-
from odoo import models, fields

class CicleFormatiu(models.Model):
    _name = 'instituto.cicle'
    _description = 'Cicle Formatiu'

    name = fields.Char(string='Nom del Cicle', required=True)
    modulo_ids = fields.One2many('instituto.modulo', 'cicle_id', string='Mòduls')

class Modulo(models.Model):
    _name = 'instituto.modulo'
    _description = 'Mòdul Formatiu'

    name = fields.Char(string='Nom del Mòdul', required=True)
    cicle_id = fields.Many2one('instituto.cicle', string='Cicle Formatiu')
    professor_id = fields.Many2one('instituto.professor', string='Professor')
    alumne_ids = fields.Many2many('instituto.alumne', string='Alumnes Matriculats')

class Alumne(models.Model):
    _name = 'instituto.alumne'
    _description = 'Alumne'

    name = fields.Char(string='Nom de l’Alumne', required=True)
    modulo_ids = fields.Many2many('instituto.modulo', string='Mòduls')

class Professor(models.Model):
    _name = 'instituto.professor'
    _description = 'Professor'

    name = fields.Char(string='Nom del Professor', required=True)
    modulo_ids = fields.One2many('instituto.modulo', 'professor_id', string='Mòduls que imparteix')