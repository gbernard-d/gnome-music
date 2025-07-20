from __future__ import annotations
import typing

from gi.repository import GObject, Gio, Grl, Gtk, Adw

from gnomemusic.coresong import CoreSong

if typing.TYPE_CHECKING:
    from gnomemusic.application import Application


@Gtk.Template(resource_path='/org/gnome/Music/ui/SongInfoDialog.ui')
class SongInfoDialog(Adw.Dialog):
    """Song info dialog
    """

    __gtype_name__ = "SongInfoDialog"

    _location = Gtk.Template.Child()
    _bitrate = Gtk.Template.Child()

    def __init__(self, song: CoreSong) -> None:
        """Initialize the song info dialog.

        :param CoreSong song: CoreSong object
        """
        super().__init__()
        self._song = song
        self._populate_fields()

    def _populate_fields(self) -> None:
        filepath = Gio.File.new_for_uri(self._song.props.url).get_path()
        self._location.props.subtitle = filepath

        bitrate = round(self._song.props.media.get_bitrate() / 1000)
        if bitrate > 0:
            self._bitrate.props.subtitle = f"{bitrate} kbps"
        else:
            self._bitrate.props.subtitle = "Unknown"
