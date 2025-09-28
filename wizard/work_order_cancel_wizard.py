from odoo import models, fields, api

class workOrderCancelWizard(models.TransientModel):
    _name = "work.order.cancel.wizard"
    _description = "Cancel Work Order Wizard"
    
    reason = fields.Text('Reason for Cancellation', required=True)
    
    @api.multi
    def action_confirm_cancel(self):
        self.ensure_one()
        work_order = self.env['work.order'].browse(self._context.get('active_id'))
        if work_order:
            note_text = work_order.notes or ''
            note_text += "\nCancelled: %s" % self.reason
            work_order.write({
                'notes': note_text,
                'state': 'cancelled'
            })
        return {'type': 'ir.actions.act_window_close'}