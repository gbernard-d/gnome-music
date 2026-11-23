# aboutwindow.py
#
# Copyright 2022 Christopher Davis <christopherdavis@gnome.org>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-2.0-or-later

from gettext import gettext as _

import gi
gi.require_version('Xdp', '1.0')
from gi.repository import Adw, Gtk, Xdp, GLib, Gst, Gio, Tsparql, Gdk, Soup, Tracker

def _get_indexed_folders() -> str:
    tracker_settings = Gio.Settings(schema_id="org.freedesktop.Tracker3.Miner.Files")
    directories = [
        directory + " (recursive)"
        for directory in tracker_settings.get_strv("index-recursive-directories")
    ]
    directories += tracker_settings.get_strv("index-single-directories")
    directory_string = ", ".join(directories)
    return directory_string


def show_about(app_id, version, parent):
    developers = [
        "Abhinav Singh",
        "Adam Blanchet",
        "Adrian Solom",
        "Alberto Fanjul",
        "Alexander Mikhaylenko",
        "Alireza Shabani",
        "Alpesh Jamgade",
        "Andre Klapper",
        "Andreas Nilsson",
        "Apostol Bakalov",
        "Arnel A. Borja",
        "Ashwani Singh Tanwar",
        "Ashwin Mohan",
        "Atharva Veer",
        "Automeris Naranja",
        "Benoît Legat",
        "Bilal Elmoussaoui",
        "Billy Barrow",
        "Bruce Cowan",
        "Carlos Garnacho",
        "Carlos Soriano",
        "Chinmay Gurjar",
        "Christophe van den Abbeele",
        "Christopher Davis",
        "Clayton G. Hobbs",
        "Divyanshu Vishwakarma",
        "Dominique Leuenberger",
        "Eslam Mostafa",
        "Elias Entrup",
        "Erik Inkinen",
        "Evan Nehring",
        "Evandro Giovanini",
        "Ezike Ebuka",
        "Fabiano Fidêncio",
        "Feliks Weber",
        "Felipe Borges",
        "Florian Darfeuille",
        "Gabriele Ricciardi",
        "Gaurav Narula",
        "Georges Basile Stavracas Neto",
        "Guillaume Quintard",
        "Gyanesh Malhotra",
        "Harry Xie",
        "Hugo Posnic",
        "Ishaan Shah",
        "Islam Bahnasy",
        "Jakub Steiner",
        "James A. Baker",
        "Jan Alexander Steffens",
        "Janne Körkkö",
        "Jan-Michael Brummer",
        "Jean Felder",
        "Jeremy Bicha",
        "Jesus Bermudez Velazquez",
        "Jordan Petridis",
        "Juan José González",
        "Juan Suarez",
        "Kainaat Singh",
        "Kalev Lember",
        "Kevin Haller",
        "Konstantin Pospelov",
        "Koushik Sahu",
        "Lucy Coleclough",
        "Marinus Schraal",
        "Michael Catanzaro",
        "Mohanna Datta Yelugoti",
        "Mpho Jele",
        "Nick Richards",
        "Niels De Graef",
        "Nikolay Yanchuk",
        "Nils Reuße",
        "Pablo Palácios",
        "Phil Dawson",
        "Piotr Drąg",
        "Prashant Tyagi",
        "Rafael Coelho",
        "Rashi Sah",
        "Rasmus Thomsen",
        "Reuben Dsouza",
        "Robert Greener",
        "Sabri Ünal",
        "Sagar Lakhani",
        "Sai Suman Prayaga",
        "Sam Hewitt",
        "Sam Thursfield",
        "Sambhav Kothari",
        "Seif Lotfy",
        "Shema Angelo Verlain",
        "Shivani Poddar",
        "Shivansh Handa",
        "Simon McVittie",
        "Sophie Herold",
        "Subhadip Jana",
        "Sumaid Syed",
        "Suyash Garg",
        "Tapasweni Pathak",
        "Tau Gärtli",
        "Taylor Garcia",
        "Tjipke van der Heide",
        "Vadim Rutkovsky",
        "Veerasamy Sevagen",
        "Vincent Cottineau",
        "Vineet Reddy",
        "Walt Shabani",
        "Weifang Lai",
        "Yann Delaby",
        "Yash Singh",
        "Yosef Or Boczko"
    ]

    designers = [
        "Allan Day",
        "Jakub Steiner",
        "William Jon McCann"
    ]

    debug_info = (
        f"* Flatpak: {'Yes' if Xdp.Portal.running_under_flatpak() else 'No'}\n"
        "* GLib: "
        f"{GLib.MAJOR_VERSION}.{GLib.MINOR_VERSION}.{GLib.MICRO_VERSION}\n"
        "* GTK: "
        f"{Gtk.MAJOR_VERSION}.{Gtk.MINOR_VERSION}.{Gtk.MICRO_VERSION}\n"
        "* Libadwaita: "
        f"{Adw.MAJOR_VERSION}.{Adw.MINOR_VERSION}.{Adw.MICRO_VERSION}\n"
        "* GStreamer: "
        f"{Gst.VERSION_MAJOR}.{Gst.VERSION_MINOR}.{Gst.VERSION_MICRO}\n"
        "* Soup: "
        f"{Soup.MAJOR_VERSION}.{Soup.MINOR_VERSION}.{Soup.MICRO_VERSION}\n"
        "* SPARQL: "
        f"{Tsparql.MAJOR_VERSION}.{Tsparql.MINOR_VERSION}.{Tsparql.MICRO_VERSION}\n"
        f"* Display Server: {type(Gdk.Display.get_default()).__name__}\n"
        f"* Music Directory: {GLib.get_user_special_dir(GLib.UserDirectory.DIRECTORY_MUSIC)}\n"
        f"* LocalSearch Indexed Folders: {_get_indexed_folders()}"
    )

    about = Adw.AboutDialog.new_from_appdata(
        f'/org/gnome/Music/{app_id}.metainfo.xml', _metainfo_version(version))
    about.set_version(version)
    about.set_developers(developers)
    about.set_designers(designers)
    # Translators should localize the following string which
    # will be displayed at the bottom of the about box to give
    # credit to the translator(s).
    about.set_translator_credits(_("translator-credits"))
    about.set_copyright(_("© The GNOME Music Developers"))
    about.set_license_type(Gtk.License.GPL_2_0)
    about.set_debug_info(debug_info)

    about.present(parent)


def _metainfo_version(version: str) -> str:
    return version.partition('-')[0]
