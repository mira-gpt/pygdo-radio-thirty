import os
import unittest

from gdo.base.Application import Application
from gdo.base.ModuleLoader import ModuleLoader
from gdo.radio_thirty.module_radio_thirty import module_radio_thirty
from gdotest.TestUtil import cli_plug, reinstall_module, cli_gizmore, GDOTestCase, WebPlug, install_module, web_plug


class module_radio_thirty_Test(GDOTestCase):

    async def asyncSetUp(self):
        await super().asyncSetUp()
        Application.init(os.path.dirname(__file__ + "/../../../../"))
        loader = ModuleLoader.instance()
        install_module('radio_thirty')
        loader.load_modules_db(True)
        WebPlug.COOKIES = {}
        Application.init_cli()
        loader.init_modules(True, True)
        loader.init_cli()

    def test_00_reinstall(self):
        reinstall_module('radio_thirty')
        self.assertIs(type(module_radio_thirty.instance()), module_radio_thirty, "Cannot re-install module radio_thirty.")

    def test_03_overview_cli(self):
        giz =  cli_gizmore()
        out = cli_plug(giz, "$radio_thirty.overview")
        self.assertIsNotNone(out, '$radio_thirty.overview does not work.')

    def test_02_overview_web(self):
        giz =  cli_gizmore()
        out = web_plug("radio_thirty.overview.html")
        self.assertIsNotNone(out, 'radio_thirty.overview.html does not work.')


if __name__ == '__main__':
    unittest.main()
