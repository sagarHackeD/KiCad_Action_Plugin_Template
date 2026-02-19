"A KiCAD action plugin to move all footprints to match the schematic positions"

import os

import wx
import pcbnew

class Template(pcbnew.ActionPlugin):
    "main class of action plugin"

    def defaults(self):
        """Set the name, category and description of the plugin"""
        self.name = "Template"
        self.category = "Example"
        self.description = "Template for KiCAD action plugin"
        self.show_toolbar_button = True
        self.icon_file_name = os.path.join(os.path.dirname(__file__), "icon.png")

    def Run(self):
        board = pcbnew.GetBoard()

        print("Hello World! This is a KiCAD action plugin template.")

        wx.MessageBox("Hello World! This is a KiCAD action plugin template.", "Template", wx.OK | wx.ICON_INFORMATION)