#!/bin/bash

rm -rf ~/.local/share/gnome-shell/extensions/hello-world@example.com

mkdir -p ~/.local/share/gnome-shell/extensions/hello-world@example.com

cp metadata.json extension.js ~/.local/share/gnome-shell/extensions/hello-world@example.com