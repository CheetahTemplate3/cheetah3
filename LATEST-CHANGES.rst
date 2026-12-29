Security:

  - Prevent code injection via ``templateMetaClass``.

Major features:

  - Dropped support for Python 3.4 and 3.5.

  - Added compiler setting ``titleCaseClassNames``: derive the class
    name of a compiled template from its module name in title case,
    so ``my_template.tmpl`` defines the class ``MyTemplate``. The
    implicit import of ``#extends`` follows the setting.

Bug fixes:

  - Fixed ``_namemapper.c``: ``NotFound`` lost the "while searching
    for" part of its message on Python 3.12+, where the interpreter
    keeps the exception normalized and the wrapper called ``.find`` on
    the exception instead of on its text. The exception value was
    leaked on every wrap, too.

  - Fixed ``Template.compile``: the module file written for
    ``cacheModuleFilesForTracebacks`` was never closed.

  - Fixed ``MemoryCacheStore.replace``: it was a copy of ``add`` and
    raised when the key was present instead of when it was missing.

  - Fixed ``MemcachedCacheStore``: ``servers`` was a string instead of
    a tuple, ``add`` and ``replace`` wrote to a ``_data`` attribute
    that only exists in ``MemoryCacheStore``, and ``replace`` reported
    the wrong condition.

  - Fixed ``CacheRegion.getCacheItem``: it encoded the ``varyBy`` value
    as ASCII, so any non-ASCII cache key raised ``UnicodeEncodeError``.
    The key also no longer asks ``md5`` for a security primitive, which
    it never was, so it keeps working on FIPS-enabled builds.

  - Fixed ``SettingsManager.stringIsNumber``: it indexed the string
    without checking for an empty one, so a config file or a
    ``#compiler-settings`` block with a blank value raised
    ``IndexError``.

  - Fixed ``SourceReader.ungetc``: the guard was inverted, so it raised
    in the normal case, and writing the character back did an item
    assignment on a string.

  - Fixed two error paths in ``Compiler`` that passed a compiler where
    ``ParseError`` expects a stream. ``#unicode`` together with
    ``#encoding`` raised ``RecursionError`` and an ``#attr`` directive
    holding a placeholder raised ``AttributeError``, both instead of
    the intended message.

  - Fixed the ``#attr`` check: it looked for ``VFN(`` and ``VFFSL(``
    but not for ``VFSL(``, the form generated when ``useStackFrames``
    is off.

  - Fixed ``Parser.transformToken``: it uppercased the whole string
    literal before evaluating it, which broke every ``c'...'`` string
    containing a backslash escape, and it returned ``None`` for an
    empty string, which crashed the caller.

  - Fixed ``Parser._eatSingleLineDef``: a single-line ``#block`` nested
    in a ``#def`` raised ``UnboundLocalError``.

Tests:

  - Tested with Python 3.15.

Docs:

  - Added a chapter on security to the User's Guide. Templates
    are code; rendering a template built from user input is remote
    code execution, and no compiler setting prevents it.
