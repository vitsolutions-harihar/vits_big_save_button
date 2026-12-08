/** @odoo-module **/

import { registry } from "@web/core/registry";
import { session } from "@web/session";

const HEX_RE = /^#[0-9a-fA-F]{6}$/;

const VARS = {
    save_bg: "--vits-save-bg",
    save_text: "--vits-save-text",
    discard_bg: "--vits-discard-bg",
    discard_text: "--vits-discard-text",
};

export const vitsButtonColorsService = {
    start() {
        const colors = session.vits_big_save_colors || {};
        const root = document.documentElement;
        for (const [key, cssVar] of Object.entries(VARS)) {
            const value = colors[key];
            if (value && HEX_RE.test(value)) {
                root.style.setProperty(cssVar, value);
            }
        }
    },
};

registry.category("services").add("vits_button_colors", vitsButtonColorsService);
