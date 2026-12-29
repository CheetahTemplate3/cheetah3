"""Tests for templateMetaclass code injection fix."""

import os
import tempfile
import unittest

from Cheetah.Template import Template


class TestTemplateMetaclassValidation(unittest.TestCase):
    """Verify that templateMetaclass rejects injection payloads
    while still accepting valid Python identifiers."""

    def setUp(self):
        self.proof = os.path.join(
            tempfile.gettempdir(), '_cheetah3_test_proof.txt')
        self._cleanup()

    def tearDown(self):
        self._cleanup()

    def _cleanup(self):
        try:
            os.remove(self.proof)
        except OSError:  # absent
            pass

    def _make_template(self, metaclass):
        return Template(
            'Hello $name',
            searchList=[{'name': 'World'}],
            compilerSettings={'templateMetaclass': metaclass},
        )

    # -- Valid inputs that must be accepted --

    def test_simple_identifier(self):
        t = self._make_template('type')
        self.assertEqual(str(t), 'Hello World')

    def test_dotted_identifier(self):
        """Dotted paths should pass validation even if the name
        doesn't resolve at runtime (NameError, not ValueError)."""
        with self.assertRaises(Exception) as ctx:
            self._make_template('some.module.MyMeta')
        # Must NOT be our validation error
        self.assertNotIn('valid dotted Python identifier',
                         str(ctx.exception))

    # -- Injection payloads that must be rejected --

    def test_newline_injection(self):
        proof = self.proof
        payload = ("type\n    import os; os.system('echo X > %s')"
                   % proof.replace('\\', '/'))
        with self.assertRaises(ValueError) as ctx:
            self._make_template(payload)
        self.assertIn('valid dotted Python identifier',
                      str(ctx.exception))
        self.assertFalse(os.path.exists(proof),
                         'Injection created a file on disk!')

    def test_semicolon_injection(self):
        payload = "type; __import__('os').system('id')"
        with self.assertRaises(ValueError) as ctx:
            self._make_template(payload)
        self.assertIn('valid dotted Python identifier',
                      str(ctx.exception))

    def test_parentheses_injection(self):
        payload = "__import__('os').system('id')"
        with self.assertRaises(ValueError) as ctx:
            self._make_template(payload)
        self.assertIn('valid dotted Python identifier',
                      str(ctx.exception))

    def test_space_injection(self):
        payload = "type import os"
        with self.assertRaises(ValueError) as ctx:
            self._make_template(payload)
        self.assertIn('valid dotted Python identifier',
                      str(ctx.exception))

    # -- Malformed dotted paths --

    def test_leading_dot_rejected(self):
        with self.assertRaises(ValueError):
            self._make_template('.type')

    def test_trailing_dot_rejected(self):
        with self.assertRaises(ValueError):
            self._make_template('type.')

    def test_double_dot_rejected(self):
        with self.assertRaises(ValueError):
            self._make_template('type..Meta')

    def test_empty_string_not_reached(self):
        """Empty string is falsy, so the if-branch is skipped entirely.
        Just make sure it doesn't blow up."""
        t = Template(
            'Hello $name',
            searchList=[{'name': 'World'}],
            compilerSettings={'templateMetaclass': ''},
        )
        self.assertEqual(str(t), 'Hello World')


if __name__ == '__main__':
    unittest.main()
