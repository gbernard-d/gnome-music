from gi.repository import Adw, Gtk, Gio, GLib, GObject
import os


@Gtk.Template(resource_path='/org/gnome/Music/ui/MusicFolderRow.ui')
class MusicFolderRow(Adw.ActionRow):
    """Music folder action row for Library Settings widget
    """
    __gtype_name__ = "MusicFolderRow"
    __gsignals__ = {
        "remove-clicked": (GObject.SignalFlags.RUN_FIRST, None, ())
    }

    _open_music_folder = Gtk.Template.Child()
    _remove_music_folder = Gtk.Template.Child()

    def __init__(self, folder_path: str) -> None:
        super().__init__()

        self.folder_path = folder_path
        self.set_title(GLib.markup_escape_text(os.path.basename(folder_path)))

        self._open_music_folder.connect("clicked", self._on_open_clicked)
        self._remove_music_folder.connect("clicked", self._on_remove_clicked)

    def _on_open_clicked(self, button: Gtk.Button) -> None:
        file = Gio.File.new_for_path(self.folder_path)
        Gio.AppInfo.launch_default_for_uri(
            file.get_uri(), None
        )

    def _on_remove_clicked(self, button: Gtk.Button) -> None:
        self.emit("remove-clicked")
