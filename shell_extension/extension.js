import { Extension } from
    'resource:///org/gnome/shell/extensions/extension.js';

import * as Main from
    'resource:///org/gnome/shell/ui/main.js';

import * as PanelMenu from
    'resource:///org/gnome/shell/ui/panelMenu.js';

import * as St from
    'gi://St';

export default class HelloWorldExtension extends Extension {
    enable() {
        this.button = new PanelMenu.Button(0.0, 'Hello World');

        this.label = new St.Label({
            text: 'Hello, world!',
            y_align: 2
        });

        this.button.add_child(this.label);

        Main.panel.addToStatusArea(
            this.uuid,
            this.button
        );
    }

    disable() {
        this.button?.destroy();
        this.button = null;
    }
}