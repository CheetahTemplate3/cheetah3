Hello!

I'm pleased to announce version 3.5.0a2, the 2nd alpha
of release 3.5.0 of branch 3.5 of CheetahTemplate3.


Many thanks to these contributors:

Seif Hesham (1):
      Security(Compiler): Prevent code injection via `templateMetaclass`

Manuel (10):
      Feat(Compiler): Add setting titleCaseClassNames
      Docs: Document titleCaseClassNames
      Fix(Parser): Three crashes in transformToken and _eatSingleLineDef
      Fix(Compiler): Report two errors instead of crashing
      Fix(SourceReader): ungetc could not succeed
      Fix(SettingsManager): IndexError on a blank setting value
      Fix(CacheStore, CacheRegion): Broken cache semantics and keys
      Fix(Template): Close the traceback cache file
      Fix(_namemapper): Keep the NotFound message on Python 3.12+
      Docs: Add a chapter on security

Nikhil Dabas (1):
      CI(GHActions): Add Windows ARM64 builds

Steve Kowalik (1):
      Stop using load_module() in compat

riseproject-upstreaming[bot] (2):
      Build(release): Support riscv64 in ghactions-release
      CI(GHActions): Build and publish wheels on Linux/riscv64


What's new in CheetahTemplate3
==============================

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

What is CheetahTemplate3
========================

Cheetah3 is a free and open source (MIT) Python template engine.
It's a fork of the original CheetahTemplate library.

Python 2.7 or 3.6+ is required.


Where is CheetahTemplate3
=========================

Site:
https://cheetahtemplate.org/

Download:
https://pypi.org/project/CT3/3.5.0a2

News and changes:
https://cheetahtemplate.org/news.html

StackOverflow:
https://stackoverflow.com/questions/tagged/cheetah

Mailing lists:
https://sourceforge.net/p/cheetahtemplate/mailman/

Development:
https://github.com/CheetahTemplate3

Developer Guide:
https://cheetahtemplate.org/dev_guide/


Example
=======

Install::

    $ pip install CT3 # (or even "ct3")

Below is a simple example of some Cheetah code, as you can see it's practically
Python. You can import, inherit and define methods just like in a regular Python
module, since that's what your Cheetah templates are compiled to :) ::

    #from Cheetah.Template import Template
    #extends Template

    #set $people = [{'name' : 'Tom', 'mood' : 'Happy'}, {'name' : 'Dick',
                            'mood' : 'Sad'}, {'name' : 'Harry', 'mood' : 'Hairy'}]

    <strong>How are you feeling?</strong>
    <ul>
        #for $person in $people
            <li>
                $person['name'] is $person['mood']
            </li>
        #end for
    </ul>
