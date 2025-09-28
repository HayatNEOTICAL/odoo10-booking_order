from odoo import api, fields, models, exceptions

class serviceTeam(models.Model):
    _name = 'service.team'
    _description = 'Service Team'
    
    name = fields.Char(String="Team Name", required=True)
    team_leader = fields.Many2one('res.users', string='Team Leader', required=True)
    team_members = fields.Many2many('res.users', string='Team Members')