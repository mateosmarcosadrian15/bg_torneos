# -*- coding: utf-8 -*-

from odoo import models, fields, api, exceptions
from datetime import date
from dateutil.relativedelta import *


# --------------------
#   MODELO: TORNEO 
# --------------------

class Torneo(models.Model):
    _name = 'bg_torneos.torneo'
    _description = 'Define los atributos del torneo'
    _rec_name = 'nombre_torneo'

    # Atributos
    nombre_torneo = fields.Char(string='Nombre del Torneo', required=True)
    fecha_inicio = fields.Date(string='Fecha de Inicio', required=True)
    fecha_fin = fields.Date(string='Fecha de Fin', required=True)
    reglas = fields.Text(string='Reglas', default='No usar hacks, usar controles predefinidos')
    
    estado = fields.Selection([
        ('P', 'Próximamente'),
        ('E', 'En curso'),
        ('F', 'Finalizado')
    ], required=True, default='P', help='Estado del torneo')
    
    premio = fields.Char(string='Premio', default='1000€ en descuentos')

    # Relaciones con otro módulo
    juego_id = fields.Many2one('bg_juegos.juego', string='Juego', required=True)

    # Relaciones internas
    inscripcion_ids = fields.One2many('bg_torneos.inscripcion', 'torneo_id', string='Inscripciones')
    partida_ids = fields.One2many('bg_torneos.partida', 'torneo_id', string='Partidas del Torneo')

    # Validaciones   
    @api.constrains('fecha_inicio')
    def _check_fecha_inicio(self):
        hoy = date.today()
        for torneo in self:
            if (torneo.fecha_inicio <= hoy):
                raise exceptions.ValidationError("La fecha de inicio debe ser posterior a la fecha actual.")

    @api.constrains('fecha_inicio', 'fecha_fin')
    def _check_fechas_torneo(self):
        for torneo in self:
            if (torneo.fecha_fin < torneo.fecha_inicio):
                raise exceptions.ValidationError("La fecha de fin del torneo debe ser posterior a la fecha de inicio.")


# ---------------------------------------------------------
#  MODELO: INSCRIPCION (Tabla N:M entre Usuario y Torneo)
# ---------------------------------------------------------

class Inscripcion(models.Model):
    _name = 'bg_torneos.inscripcion'
    _description = 'Define los atributos de la inscripción de un usuario a un torneo'
    
    # Atributos
    fecha_inscripcion = fields.Date(string='Fecha de inscripción', required=True, default=fields.Date.today)
    
    estado_participacion = fields.Selection([
        ('I', 'Inscrito'),
        ('E', 'En espera'),
        ('R', 'Rechazado')
    ], required=True, default='I', help='Estado de la participación del usuario en el torneo')


    # Relaciones con otro módulo
    usuario_id = fields.Many2one('bg_resenas.usuario', string='Usuario', required=True)

    # Relaciones internas
    torneo_id = fields.Many2one('bg_torneos.torneo', string='Torneo', required=True)
    
    
    # Validaciones   
    @api.constrains('fecha_inscripcion')
    def _check_fecha_inscripcion(self):
        hoy = date.today()
        for inscripcion in self:
            if inscripcion.fecha_inscripcion != hoy:
                raise exceptions.ValidationError("La fecha de inscripción debe ser igual a la fecha actual del sistema.")



# ------------------
#  MODELO: PARTIDA 
# ------------------

class Partida(models.Model):
    _name = 'bg_torneos.partida'
    _description = 'Define los atributos de una partida individual dentro de un torneo'
    
    # Atributos
    ronda = fields.Char(string='Ronda', required=True, help='Ej. "Ronda 1"')
    fecha_partida = fields.Datetime(string='Fecha y Hora Programada')
    resultado = fields.Char(string='Resultado', help='Ej. "4-2", "1-0"')


    # Relaciones internas
    torneo_id = fields.Many2one('bg_torneos.torneo', string='Torneo', required=True)
    
    # Relaciones con otro módulo
    participante1_id = fields.Many2one('bg_resenas.usuario', string='Participante 1', required=True)
    participante2_id = fields.Many2one('bg_resenas.usuario', string='Participante 2', required=True)
    ganador_id = fields.Many2one('bg_resenas.usuario', string='Ganador')


    # Validaciones
    @api.constrains('participante1_id', 'participante2_id')
    def _check_participantes_diferentes(self):
        for partida in self:
            if partida.participante1_id == partida.participante2_id:
                raise exceptions.ValidationError("Los participantes de una partida no pueden ser el mismo usuario.")
    
    @api.constrains('ganador_id')
    def _check_ganador_valido(self):
        for partida in self:
            if partida.ganador_id and partida.ganador_id not in [partida.participante1_id, partida.participante2_id]:
                raise exceptions.ValidationError("El ganador debe ser uno de los participantes de la partida.")


# class bg_torneos(models.Model):
#     _name = 'bg_torneos.bg_torneos'
#     _description = 'bg_torneos.bg_torneos'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

