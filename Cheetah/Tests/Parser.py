import unittest

from Cheetah import Parser
from Cheetah.Template import Template


class ArgListTest(unittest.TestCase):
    def setUp(self):
        super(ArgListTest, self).setUp()
        self.al = Parser.ArgList()

    def test_merge1(self):
        """
        Testing the ArgList case results from
        Template.Preprocessors.test_complexUsage
        """
        self.al.add_argument('arg')
        expect = [('arg', None)]

        self.assertEqual(expect, self.al.merge())

    def test_merge2(self):
        """
        Testing the ArgList case results from
        SyntaxAndOutput.BlockDirective.test4
        """
        self.al.add_argument('a')
        self.al.add_default('999')
        self.al.next()
        self.al.add_argument('b')
        self.al.add_default('444')

        expect = [(u'a', u'999'), (u'b', u'444')]

        self.assertEqual(expect, self.al.merge())

    def test_merge3(self):
        """
        Testing the ArgList case results from
        SyntaxAndOutput.BlockDirective.test13
        """
        self.al.add_argument('arg')
        self.al.add_default("'This is my block'")
        expect = [('arg', "'This is my block'")]

        self.assertEqual(expect, self.al.merge())


class IncompleteTemplateTest(unittest.TestCase):
    def verify(self, src, msg=''):
        try:
            Template.compile(source=src)
        except Parser.ParseError as e:
            self.assertIn(msg, str(e))
        else:
            self.fail('ParseError not raised for %r' % src)

    def test_end_of_template(self):
        for src in ('#if', '#for', '#def foo', '#block foo', '#filter X',
                    '#call f', '#cache', '#raw', '#include source',
                    '#defmacro m', '${a'):
            self.verify(src, 'Unexpected end of the template')
            self.verify('text\n' + src, 'Line 2, column %d' % len(src))

    def test_missing_expression(self):
        self.verify('#silent', 'Expected an expression after #silent')
        self.verify('#echo\n', 'Expected an expression after #echo')
        self.verify('#call\n#end call', 'Expected a name after #call')
        self.verify('#import', 'Expected an expression after #import')
        self.verify('#from\n', 'Expected an expression after #from')

    def test_cache_argument_without_value(self):
        self.verify('#cache foo\n#end cache',
                    "The #cache argument foo needs a value")

    def test_arg_outside_of_call(self):
        self.verify('#arg x', '#arg found outside of #call')
        self.verify('#call f\n#def g\n#arg x\n#end def\n#end call',
                    '#arg found outside of #call')

    def test_arg_in_single_line_call(self):
        klass = Template.compile(source='#call $f: #arg a: A')
        result = str(klass(namespaces={'f': lambda a: '<%s>' % a.strip()}))
        self.assertEqual(result, '<A>')

    def test_empty_psp(self):
        self.assertEqual(str(Template.compile(source='a<% %>b')()), 'ab')

    def test_error_at_crlf(self):
        self.verify('#if 1\r\ntext\r\n', 'Line 2, column 6')
