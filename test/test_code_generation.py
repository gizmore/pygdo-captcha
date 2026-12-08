import unittest
from unittest.mock import patch

from gdo.base.Application import Application
from gdo.base.Render import Mode
from gdo.base.Util import Random
from gdo.captcha.method.render import render


class CodeGenerationTest(unittest.TestCase):
    def setUp(self):
        mode = patch.object(Application, 'get_mode', return_value=Mode.render_cli)
        mode.start()
        self.addCleanup(mode.stop)

    def test_new_captcha_uses_readable_code(self):
        with patch.object(Application, 'get_session', return_value={}):
            code = render().get_captcha_text()
        self.assertEqual(5, len(code))
        self.assertLessEqual(set(code), set(Random.READABLE_CODE_ALPHABET))

    def test_already_solved_captcha_is_preserved(self):
        with patch.object(Application, 'get_session', return_value={'captcha_solved': 'OLIBS'}):
            self.assertEqual('OLIBS', render().get_captcha_text())
