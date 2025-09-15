# Copyright 2025 The GNOME Music developers
#
# SPDX-License-Identifier: GPL-2.0-or-later WITH GStreamer-exception-2008

from __future__ import annotations

from gettext import gettext as _

from gi.repository import Gio, GLib, Gtk, Adw

from gnomemusic.coresong import CoreSong


@Gtk.Template(resource_path='/org/gnome/Music/ui/SongInfoDialog.ui')
class SongInfoDialog(Adw.Dialog):
    """Dialog showing per song information
    """

    __gtype_name__ = "SongInfoDialog"

    _bitrate = Gtk.Template.Child()
    _format = Gtk.Template.Child()
    _location = Gtk.Template.Child()

    def __init__(self, song: CoreSong) -> None:
        """Initialize the song info dialog.

        :param CoreSong song: CoreSong object
        """
        super().__init__()
        self._song = song
        self._populate_fields()

    def _populate_fields(self) -> None:
        filepath = Gio.File.new_for_uri(self._song.props.url).get_path()
        self._location.props.subtitle = GLib.markup_escape_text(filepath)

        bitrate = round(self._song.props.bitrate / 1000)
        if bitrate > 0:
            # TRANSLATORS: kbps stands for kilobits per second.
            # Do NOT translate the content between '{' and '}',
            # this is a variable name.
            self._bitrate.props.subtitle = _("{bitrate} kbps").format(
                bitrate=bitrate)

        audio_format = self._from_mime_to_format()
        if audio_format:
            self._format.props.subtitle = audio_format

    def _from_mime_to_format(self) -> str | None:
        mime_to_format = {

            #  AAC / M4A
            "audio/aac": "AAC",
            "audio/mp4": "M4A (AAC)",
            "audio/x-m4a": "M4A (AAC)",

            #  FLAC
            "audio/flac": "FLAC",
            "audio/x-flac": "FLAC",

            #  MP3
            "audio/mpeg": "MP3",
            "audio/mp3": "MP3",

            #  Ogg Vorbis
            "audio/ogg": "Ogg Vorbis",
            "audio/vorbis": "Ogg Vorbis",
            "audio/x-vorbis+ogg": "Ogg Vorbis",

            #  Opus
            "audio/opus": "Opus",
            "audio/x-opus+ogg": "Opus",

            #  WAV / PCM
            "audio/wav": "WAV",
            "audio/x-wav": "WAV",
            "audio/L16": "PCM (WAV)"
        }

        return mime_to_format.get(self._song.props.mime_type, None)
