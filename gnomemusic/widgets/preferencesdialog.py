# Copyright 2024 The GNOME Music developers
#
# SPDX-License-Identifier: GPL-2.0-or-later WITH GStreamer-exception-2008

from __future__ import annotations
from typing import Optional
import typing

from gettext import gettext as _
from gi.repository import GObject, Gio, GLib, Gtk, Adw

if typing.TYPE_CHECKING:
    from gnomemusic.application import Application

from gnomemusic.widgets.musicfolderrow import MusicFolderRow


@Gtk.Template(resource_path='/org/gnome/Music/ui/PreferencesDialog.ui')
class PreferencesDialog(Adw.PreferencesDialog):
    """Main menu preferences dialog
    """

    __gtype_name__ = "PreferencesDialog"

    _music_folders_list = Gtk.Template.Child()
    _inhibit_suspend_row = Gtk.Template.Child()
    _repeatmode_row = Gtk.Template.Child()
    _replay_gain_row = Gtk.Template.Child()

    def __init__(self, application: Application) -> None:
        """Initialize the application settings dialog.

        :param Application application: Application object
        """
        super().__init__()

        self._settings = application.props.settings
        self._coregrilo = application.props.coregrilo

        action = Gio.SimpleAction.new("add-music-folder", None)
        action.connect("activate", self._on_add_music_folder)
        application.add_action(action)

        self._add_music_folder_button = self._add_add_music_folder_button()
        self._load_music_folders()

        self._repeatmode_row.props.selected = self._settings.get_enum("repeat")
        self._repeatmode_row.connect(
            "notify::selected", self._update_repeate_mode)

        self._replay_gain_row.props.selected = self._settings.get_enum(
            "replaygain")
        self._replay_gain_row.connect(
            "notify::selected", self._update_replaygain)

        self._settings.bind(
            "inhibit-suspend", self._inhibit_suspend_row, "active",
            Gio.SettingsBindFlags.DEFAULT)

    def _update_repeate_mode(
            self, row: Adw.ComboRow, value: GObject.ParamSpecInt) -> None:
        self._settings.set_enum("repeat", row.props.selected)

    def _update_replaygain(
            self, row: Adw.ComboRow, value: GObject.ParamSpecInt) -> None:
        self._settings.set_enum("replaygain", row.props.selected)

    def _on_add_music_folder(
            self, action: Gio.SimpleAction,
            param: Optional[GLib.Variant] = None) -> None:
        dialog = Gtk.FileDialog()
        dialog.set_title(_("Select Folder"))
        dialog.set_accept_label(_("Add"))
        dialog.select_folder(callback=self._on_file_dialog_response)

    def _on_file_dialog_response(
            self, dialog: Gtk.FileDialog, result: Gio.AsyncResult,
            user_data: Optional[object] = None) -> None:
        file = dialog.select_folder_finish(result)
        new_folder_path = file.get_path()

        if (new_folder_path
                and new_folder_path
                not in self._settings.get_strv("extra-music-folders")):
            folders = self._settings.get_strv("extra-music-folders")
            folders.append(new_folder_path)
            self._settings.set_strv("extra-music-folders", folders)
            self._add_folder_row(new_folder_path)
            self._coregrilo.reload_tracker_wrapper()

    def _load_music_folders(self) -> None:
        # What if xdg-music is not set or set to Home? Design needed
        default_music_dir = GLib.get_user_special_dir(
            GLib.UserDirectory.DIRECTORY_MUSIC)
        if default_music_dir:
            self._add_folder_row(default_music_dir, default=True)

        for folder in self._settings.get_strv("extra-music-folders"):
            self._add_folder_row(folder)

    def _add_folder_row(self, folder_path: str, default: bool = False) -> None:
        row = MusicFolderRow(folder_path)
        if default:
            row._remove_music_folder.set_visible(False)
        else:
            row.connect("remove-clicked", self._on_remove_folder_clicked)

        # A check if button is in list would be better
        # Waiting for libadw v1.8 PreferencesGroup.get_row method
        self._music_folders_list.remove(self._add_music_folder_button)

        self._music_folders_list.add(row)
        self._music_folders_list.add(self._add_music_folder_button)

    def _on_remove_folder_clicked(self, row: MusicFolderRow) -> None:
        folder_path = row.folder_path
        folders = self._settings.get_strv("extra-music-folders")

        if folder_path in folders:
            folders.remove(folder_path)
            self._settings.set_strv("extra-music-folders", folders)
            self._coregrilo.reload_tracker_wrapper()

        self._music_folders_list.remove(row)

    def _add_add_music_folder_button(self) -> Adw.ButtonRow:
        button_row = Adw.ButtonRow.new()
        button_row.set_title(_("Add Music Folder…"))
        button_row.set_start_icon_name("list-add-symbolic")
        button_row.set_action_name("app.add-music-folder")

        return button_row
