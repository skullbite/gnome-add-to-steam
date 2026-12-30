import gettext
import subprocess
from os import path, access, X_OK

from gi.repository import GObject, Nautilus
from urllib.parse import unquote, quote

_locale_dir = path.join(path.dirname(path.realpath(__file__)), "locale")
_ = gettext.translation(
    "gnome-shell-extension-add-to-steam",
    localedir=_locale_dir,
    fallback=True,
).gettext


SUPPORTED_MIMES = (
    "application/x-desktop",
    "application/x-executable",
    "application/vnd.appimage",
    "application/x-shellscript",
    "text/x-shellscript",
    "application/x-ms-dos-executable",
    "application/x-msdownload",
    "application/vnd.microsoft.portable-executable"
)

SUPPORTED_NON_EXEC = (
    SUPPORTED_MIMES[0],
    SUPPORTED_MIMES[5],
    SUPPORTED_MIMES[6],
    SUPPORTED_MIMES[7]
)

class AddToSteam(GObject.GObject, Nautilus.MenuProvider):     
    def get_file_items(self, *args):
        files = args[-1]
        
        if len(files) != 1:
            return []

        mime = files[0].get_mime_type()

        if not mime in SUPPORTED_MIMES:
            # print(mime)
            return []
        elif not mime in SUPPORTED_NON_EXEC and not access(unquote(files[0].get_uri()).replace("file://", ""), X_OK):
            return []

        item = Nautilus.MenuItem(
            name="AddToSteam::Add",
            label=_("Add to Steam"),
        )
        
        item.connect("activate", self.run_add_to_steam, files)
        return [item]
        
    def run_add_to_steam(self, menus, files):
        file_path = unquote(files[0].get_uri().replace("file://", ""))
        open("/tmp/addnonsteamgamefile", "w").close()
        subprocess.Popen(["steam", "steam://addnonsteamgame/" + quote(file_path, safe="")])
