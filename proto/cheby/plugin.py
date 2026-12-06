"""Plug-in interface for cheby commands.

Every cheby sub-command (``cheby gen-hdl ...``, ``cheby gen-c ...``) is
provided by a :class:`Command` subclass.  Commands are found in two places:

* Built-in plug-ins: every sub-package of :mod:`cheby.plugins` that defines a
  module-level ``COMMANDS`` list of :class:`Command` subclasses.

* Third-party plug-ins: Python packages that declare an entry point in the
  ``cheby.plugins`` group.  The entry point may resolve to a
  :class:`Command` subclass, an instance of one, or a list of either.  For
  example, in the plug-in's ``pyproject.toml``::

      [project.entry-points."cheby.plugins"]
      my-gen = "my_package.cheby_plugin:MyGenCommand"

A minimal command::

    from cheby.plugin import Command, open_output

    class MyGenCommand(Command):
        name = 'my-gen'
        help = 'generate my file'

        def add_arguments(self, parser):
            parser.add_argument('--flavour', default='plain')

        def run(self, args, root):
            with open_output(args.output) as f:
                f.write('-- {}\\n'.format(root.name))
"""

import sys
import importlib
import pkgutil


ENTRY_POINT_GROUP = 'cheby.plugins'


class Command:
    """Base class for a cheby sub-command."""

    # Sub-command name used on the command line (e.g. 'gen-hdl').
    name = None
    # One-line help shown in 'cheby --help'.
    help = None
    # When false, the command does not read an input file: no '-i/--input'
    # argument is added and run() is called with root=None.
    needs_input = True
    # When true, the tree passed to run() is expanded: x-hdl is decoded,
    # 'repeat' nodes are unrolled into numbered copies and the children
    # are sorted.  When false, the tree is laid out (addresses computed)
    # and named (c_name) but repeats are kept as such, e.g. for generators
    # that turn them into arrays.  Override should_expand() if it depends
    # on the arguments.
    # Whatever the value, the input is always fully checked (on a copy)
    # before run() is called.
    expand = True
    # When true, a '-o/--output' argument (default: stdout) is added.
    has_output = True

    def add_arguments(self, parser):
        """Add the command specific arguments to the argparse parser."""
        pass

    def should_expand(self, args):
        return self.expand

    def check_arguments(self, parser, args):
        """Validate argument combinations; call parser.error() on error."""
        pass

    def run(self, args, root):
        """Generate the output.  'root' is the processed tree (None if
        needs_input is false)."""
        raise NotImplementedError


class open_output(object):
    """Context manager opening FILENAME for writing; '-' means stdout
    (which is not closed on exit)."""

    def __init__(self, name):
        self.name = name
        self.fh = None

    def __enter__(self):
        if self.name == '-':
            self.fh = sys.stdout
        else:
            self.fh = open(self.name, 'w')
        return self.fh

    def __exit__(self, etype, value, traceback):
        if self.name != '-':
            self.fh.close()


def add_header_arguments(parser):
    """Add the --header/--no-header options, for commands that call
    gen_header.gen_file_header with args.header."""
    # No default: None (like 'args'/'commit'/'full') is not 'none', so the
    # cheby header is generated unless --no-header is given.
    parser.add_argument(
        '--header', choices=['none', 'args', 'commit', 'full'],
        help='define if the generated file should contain a header containing '
             'the arguments used for cheby, its version, user, and time')
    parser.add_argument('--no-header', action='store_const', const='none',
                        dest='header',
                        help='do not generate comment header')


def add_hdl_lang_argument(parser):
    parser.add_argument('--hdl', choices=['vhdl', 'verilog', 'sv'],
                        default='vhdl',
                        help='select language for hdl generation')


def _commands_from(obj, origin):
    """Normalize OBJ (a Command subclass, instance, or a list of them)
    into a list of Command instances."""
    if isinstance(obj, (list, tuple)):
        res = []
        for o in obj:
            res.extend(_commands_from(o, origin))
        return res
    if isinstance(obj, type) and issubclass(obj, Command):
        obj = obj()
    if not isinstance(obj, Command):
        raise TypeError('{}: {!r} is not a cheby Command'.format(origin, obj))
    if not obj.name:
        raise TypeError('{}: command {!r} has no name'.format(
            origin, type(obj).__name__))
    return [obj]


def _builtin_commands():
    import cheby.plugins
    res = []
    for mod in sorted(pkgutil.iter_modules(cheby.plugins.__path__),
                      key=lambda m: m.name):
        module = importlib.import_module('cheby.plugins.' + mod.name)
        cmds = getattr(module, 'COMMANDS', None)
        if cmds is not None:
            res.extend(_commands_from(cmds, module.__name__))
    return res


def _iter_entry_points():
    try:
        from importlib import metadata
    except ImportError:
        try:
            import importlib_metadata as metadata
        except ImportError:
            # Python < 3.8 without the backport: no third-party plug-ins.
            return []
    eps = metadata.entry_points()
    if hasattr(eps, 'select'):
        return list(eps.select(group=ENTRY_POINT_GROUP))
    return list(eps.get(ENTRY_POINT_GROUP, []))


def _external_commands():
    res = []
    for ep in _iter_entry_points():
        try:
            res.extend(_commands_from(ep.load(), 'entry point ' + ep.name))
        except Exception as e:
            # A broken third-party plug-in must not make cheby unusable.
            sys.stderr.write('warning: cannot load cheby plug-in {!r}: {}\n'
                             .format(ep.name, e))
    return res


def discover_commands():
    """Return the list of all available commands (built-in first).
    A third-party command cannot replace an existing one."""
    commands = []
    names = set()
    for cmd in _builtin_commands():
        if cmd.name in names:
            raise AssertionError('duplicate built-in command ' + cmd.name)
        names.add(cmd.name)
        commands.append(cmd)
    for cmd in _external_commands():
        if cmd.name in names:
            sys.stderr.write('warning: ignoring plug-in command {!r}: '
                             'name already used\n'.format(cmd.name))
            continue
        names.add(cmd.name)
        commands.append(cmd)
    return commands
