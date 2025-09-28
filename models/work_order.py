import time
from datetime import datetime, timedelta
from odoo import api, fields, models, exceptions, _
from odoo.osv import osv
from dateutil.relativedelta import relativedelta


class workOrder(models.Model):
    _name = 'work.order'
    _description = 'Work Order'
    _rec_name = "wo_number"

    wo_number = fields.Char(
        string='WO Number', 
        required=True, 
        readonly=True, 
        copy=False, 
        default=lambda self: _('New'))
    bo_reference = fields.Many2one('sale.order', readonly=True)
    sale_order_id = fields.Many2one('sale.order', string="Sale Order")
    order_number = fields.Char(related='sale_order_id.name', string="Order Number", store=True)
    customer_id = fields.Many2one(related='sale_order_id.partner_id', string="Customer", store=True)
    team = fields.Many2one('service.team', required=True)
    team_leader = fields.Many2one('res.users', string='Team Leader', required=True)
    team_members = fields.Many2many('res.users', string='Team Members')
    planned_start = fields.Datetime(string="Planned Start", required=True)
    planned_end = fields.Datetime(string='Planned End', required=True)
    date_start = fields.Datetime(string='Date Start', readonly=True)
    date_end = fields.Datetime(string='Date End', readonly=True)
    notes = fields.Text('Notes')
    state = fields.Selection(
        [('pending', 'Pending'), 
        ('in_progress', 'In Progress'), 
        ('done', 'Done'), 
        ('cancelled', 'Cancelled')],
        string='State', 
        default='pending', 
        track_visibility='onchange')
    note = fields.Text(string='Note')
    
    @api.onchange('team')
    def _onchange_team(self):
        if self.team:
            return {
                'value':{
                    'team_leader': self.team.team_leader.id,
                    'team_members': [(6,0, [m.id for m in self.team.team_members])]
                }
            }
            
    @api.model
    def create(self, vals):
        if vals.get('Name', 'New' == 'New'):
            vals['Name'] = self.env['ir.sequence'].next_by_code('work.order') or '/'
        return super(workOrder, self).create(vals)

    @api.multi
    def start_work(self):
        return self.write({'state': 'in_progress', 'date_start': str(datetime.now())})

    @api.multi
    def end_work(self):
        return self.write({'state': 'done', 'date_end': str(datetime.now())})

    @api.multi
    def reset(self):
        return self.write({'state': 'pending', 'date_start': ''})

    @api.multi
    def cancel(self):
        return self.write({'state': 'cancelled'})