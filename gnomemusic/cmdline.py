import gi
gi.require_version('Grl', '0.3')
from gi.repository import GLib, Gio, Gtk, Grl, Adw

from asyncio import Future
from functools import partial
from gettext import gettext as _
from typing import Any, List, Optional

from gnomemusic.coresong import CoreSong
from gnomemusic.grilowrappers.grlsearchwrapper import GrlSearchWrapper


def gen_opt_entry(long_name: str,
                  short_name: bytes,
                  flags: int,
                  description: str,
                  arg: GLib.OptionArg,
                  arg_data: Any,
                  arg_description: Optional[str]) -> GLib.OptionEntry:
    """Generates a GLib.OptionEntry according to the arguments

    :param long_name str: How option should be called eg. --version
    :param short_name int: One-letter short option eg. -v
    :param flags int: A bitwise disjunction of Glib.OptionFlags
    :param description str: The long description as shown in --help
    :param arg Glib.OptionArg: The type of argument expected
    :param arg_data object: location to store the value
    :param arg_description str: long description for argument
    """
    ret: GLib.OptionEntry = GLib.OptionEntry()
    ret.long_name = long_name
    ret.short_name = short_name
    ret.flags = flags
    ret.description = description
    ret.arg = arg
    ret.arg_data = arg_data
    ret.arg_description = arg_description
    return ret


cmd_opts: List[GLib.OptionEntry] = [
    gen_opt_entry(
        "version",
        b"v",
        GLib.OptionFlags.NONE,
        _("Display version and exit"),
        GLib.OptionArg.NONE,
        None,
        None
    )
]


def validate_file(source: Grl.Source, file: Gio.File) -> bool:
    """Validates that a Gio.File is appropriate to open with Music

    This function uses source to validate the following:
    - That the user's music directory is set
    - That the filename is in this directory
    - That the filename refers to an audio file
    if any of those criteria are not fulfilled, an error message
    is shown
    :param source Grl.Source: A grilo source, intended to be tracker3
    :param file Gio.File: the file to be verified
    :return: Whether all of the above hold
    """
    file_uri: str = file.get_uri()
    music_dir: str = GLib.get_user_special_dir(
        GLib.UserDirectory.DIRECTORY_MUSIC)
    if music_dir is None:
        return False
    mdir_uri: str = GLib.filename_to_uri(music_dir)
    if not file_uri.startswith(mdir_uri) \
            or not source.test_media_from_uri(file_uri):
        return False
    options: Grl.OperationOptions = Grl.OperationOptions.new()
    options.set_count(1)
    options.set_resolution_flags(Grl.ResolutionFlags.FAST_ONLY
                                 | Grl.ResolutionFlags.IDLE_RELAY)
    m: Grl.Media = source.get_media_from_uri_sync(
        file_uri, GrlSearchWrapper.METADATA_KEYS, options)
    return m.get_media_type() == Grl.MediaType.AUDIO


def play_cb(fname: str, handler_id: Future, songs: Gtk.SortListModel,
            pos: int, removed: int, added: int) -> None:
    """Callback to play a song when added to model

    :param fname str: uri of the file to open. Provided via partial
    :param handler_id Future[int]: handler id for the callback to disconnect
        itself. Provided via partial
    :param songs Gtk.SortListModel: model of songs
    :param pos int: first position changed
    :param removed int: no of songs removed
    :param added int: no of songs added
    """
    n_items: int = songs.get_n_items()
    if added == 0 or n_items == 0:
        return
    found: Optional[CoreSong] = None
    for i in range(pos, n_items):
        current: CoreSong = songs.get_item(i)
        if fname == current.props.url:
            found = current
            break
    if found is None:
        return
    found._application.props.coremodel  \
        .set_property("active_core_object", found)
    found._application.props.player.play(found)
    found._application.props.coremodel  \
        .props.songs.disconnect(handler_id.result())


def open_files_cb(app: Adw.Application, files: List[Gio.File],
                  handler_id: Future, registry: Grl.Registry,
                  source: Grl.Source) -> None:
    """Callback to open files via command line

    Waits until the tracker3 source is initialized and uses it to
    validate the provided file(name) according to the criteria of
    validate_file above.

    :param app Adw.Application: current application instance. Provided via
        partial application
    :param files List[Gio.File]: list of files to open. Currently supports
        a single file. Provided via partial
    :param handler_id Future[int]: the handler id for the function to
        disconnect itself. Provided via partial
    :param registry Grl.Registry: registry of sources
    :param source Grl.Source: the source that has been added
    """
    src_name: str = "grl-tracker3-source"
    file: Gio.File = files[0]
    if not source.get_id() == src_name:
        return
    elif not validate_file(source, file):
        # TODO: Print a notification that file can not be opened?
        registry.disconnect(handler_id.result())
        return
    playhandler_id: Future = Future()
    playhandler_id.set_result(app.props.coremodel.props.songs.connect(
        "items-changed",
        partial(play_cb, file.get_uri(), playhandler_id)))
    registry.disconnect(handler_id.result())
