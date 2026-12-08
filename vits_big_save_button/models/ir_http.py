import re

from odoo import models

HEX_RE = re.compile(r'^#[0-9a-fA-F]{6}$')

DEFAULTS = {
    'save_bg': '#6fcf8a',
    'save_text': '#ffffff',
    'discard_bg': '#ff6b6b',
    'discard_text': '#ffffff',
}


class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    def session_info(self):
        result = super().session_info()
        if self.env.user._is_internal():
            ICP = self.env['ir.config_parameter'].sudo()
            colors = {}
            for key, default in DEFAULTS.items():
                value = ICP.get_param('vits_big_save_button.%s' % key) or default
                colors[key] = value if HEX_RE.match(value) else default
            result['vits_big_save_colors'] = colors
        return result
