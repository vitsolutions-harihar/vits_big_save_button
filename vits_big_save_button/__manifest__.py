{
    "name": "Save & Discard Button Color - Big Save Button",
    "version": "19.0.1.0.0",
    "category": "Extra Tools",
    "summary": "Change Save and Discard button color in Odoo 18 forms. Bigger, clearer form buttons with a colour picker in Settings.",
    "description": """
Save & Discard Button Color - Big Save Button
=============================================
Change the color of the Save and Discard buttons on every Odoo 18 backend
form view, and make them bigger and easier to see.

Pick the button background and text color with a colour picker from
Settings > Big Save Button. No code or CSS knowledge needed.

Useful for
----------
* Users who miss the small Save icon and lose their changes.
* Companies that want form buttons to match their brand colors.
* Better usability and a clearer user interface for data entry teams.
* Red / green style buttons so Save and Discard are recognised at a glance.

Features
--------
* Bigger Save and Discard buttons with text labels
* Custom button color and text color (colour picker)
* One click reset to default colors
* Works on all backend form views (sales, purchase, contacts, products, etc.)
* Free, OPL-1 license, by Virupaksha IT Solutions
    """,
    "author": "Virupaksha IT Solutions",
    "maintainer": "Virupaksha IT Solutions",
    "website": "support@virupakshaitsolutions.in",
    "depends": ["web"],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "vits_big_save_button/static/src/xml/form_status_indicator_patch.xml",
            "vits_big_save_button/static/src/scss/form_status_indicator.scss",
            "vits_big_save_button/static/src/js/button_colors_service.js",
        ],
    },
    "images": ["static/description/banner.gif"],
    "installable": True,
    "application": False,
    "auto_install": False,
    "license": "OPL-1",
    "price": 0.0,
    "currency": "EUR",
}
