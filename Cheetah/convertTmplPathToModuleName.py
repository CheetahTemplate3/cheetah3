import os.path
import string
from .compat import PY2, unicode

letters = None
try:
    letters = string.ascii_letters
except AttributeError:
    letters = string.letters

_l = ['_'] * 256
for c in string.digits + letters:
    _l[ord(c)] = c
_pathNameTransChars = ''.join(_l)
del _l, c


def _isIdentChar(c):
    if PY2:
        return ord(c) < 128
    return ('_' + c).isidentifier()


def _canStartIdent(c):
    if PY2:
        return c not in string.digits
    return c.isidentifier()


def stripLeadingUnderscores(name):
    """Strip them all, or all but one if the rest is not an identifier"""
    stripped = name.lstrip('_')
    if stripped and _canStartIdent(stripped[0]):
        return stripped
    return '_' + stripped


def convertTmplPathToModuleName(tmplPath,
                                _pathNameTransChars=_pathNameTransChars,
                                splitdrive=os.path.splitdrive,
                                ):
    path = splitdrive(tmplPath)[1]
    try:
        moduleName = path.translate(_pathNameTransChars)
    except (UnicodeError, TypeError):
        moduleName = unicode(path).translate(unicode(_pathNameTransChars))
    # translate() keeps the characters outside of the table as they are
    moduleName = ''.join([_isIdentChar(c) and c or '_' for c in moduleName])
    if moduleName and not _canStartIdent(moduleName[0]):
        moduleName = '_' + moduleName
    return moduleName
