import re

from odoo import _, api, models, fields
from odoo.exceptions import ValidationError

HEX_RE = re.compile(r'^#[0-9a-fA-F]{6}$')


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    big_save_bg_color = fields.Char(
        string='Save button color',
        config_parameter='vits_big_save_button.save_bg',
        default='#6fcf8a',
    )
    big_save_text_color = fields.Char(
        string='Save button text color',
        config_parameter='vits_big_save_button.save_text',
        default='#ffffff',
    )
    big_discard_bg_color = fields.Char(
        string='Discard button color',
        config_parameter='vits_big_save_button.discard_bg',
        default='#ff6b6b',
    )
    big_discard_text_color = fields.Char(
        string='Discard button text color',
        config_parameter='vits_big_save_button.discard_text',
        default='#ffffff',
    )

    @api.constrains(
        'big_save_bg_color', 'big_save_text_color',
        'big_discard_bg_color', 'big_discard_text_color',
    )
    def _check_big_save_colors(self):
        for rec in self:
            for fname in ('big_save_bg_color', 'big_save_text_color',
                          'big_discard_bg_color', 'big_discard_text_color'):
                value = rec[fname]
                if value and not HEX_RE.match(value):
                    raise ValidationError(_("Please choose a valid color (e.g. #6fcf8a)."))

    def action_big_save_reset_colors(self):
        """Restore the default colors."""
        ICP = self.env['ir.config_parameter'].sudo()
        for key in ('save_bg', 'save_text', 'discard_bg', 'discard_text'):
            ICP.search([('key', '=', 'vits_big_save_button.%s' % key)]).unlink()
        return {'type': 'ir.actions.client', 'tag': 'reload'}
