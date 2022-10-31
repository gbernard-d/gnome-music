import gi
from gi.repository import GLib
from gettext import gettext as _
import typing
from typing import Any, List

def gen_opt_entry(long_name : str,
        short_name: int,
        flags: int,
        description: str,
        arg: GLib.OptionArg,
        arg_data: Any,
        arg_description: str) -> GLib.OptionEntry:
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
