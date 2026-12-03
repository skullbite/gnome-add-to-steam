_default:
    @just --list

run-nested-shell:
    dbus-run-session -- gnome-shell --devkit

compile-schemas:
    glib-compile-schemas ./schemas

compile-translations:
    for po in po/*.po; do \
        [ -e "$po" ] || continue; \
        lang=$(basename "$po" .po); \
        mkdir -p "locale/$lang/LC_MESSAGES"; \
        msgfmt -o "locale/$lang/LC_MESSAGES/gnome-shell-extension-add-to-steam.mo" "$po"; \
    done

zip-extension: compile-translations
    zip -r gnome-add-to-steam@pupper.space.zip \
    schemas/org.gnome.shell.extensions.add-to-steam.gschema.xml \
    add-to-steam.py \
    *.js \
    metadata.json \
    locale

    zip -sf gnome-add-to-steam@pupper.space.zip