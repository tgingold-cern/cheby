# Writing a plug-in

Each command of `cheby` is provided by a plug-in.  The built-in plug-ins are
the sub-packages of `cheby.plugins` (one directory per plug-in), and are
discovered automatically.

Other Python packages can add commands to `cheby` by declaring an entry
point in the `cheby.plugins` group.  The entry point refers to a subclass of
`cheby.plugin.Command` (or a list of them).  For example, in the
`pyproject.toml` of your package:

```toml
[project.entry-points."cheby.plugins"]
gen-mine = "my_package.cheby_plugin:GenMine"
```

and in `my_package/cheby_plugin.py`:

```python
from cheby.plugin import Command, open_output

class GenMine(Command):
    name = 'gen-mine'                # The command name
    help = 'generate my file'        # Shown by 'cheby --help'

    def add_arguments(self, parser):
        # 'parser' is the argparse parser of the command.  The -i/--input,
        # -o/--output and --word-endian options are already defined.
        parser.add_argument('--flavour', default='plain')

    def run(self, args, root):
        # 'root' is the processed cheby tree.
        with open_output(args.output) as f:
            f.write('{} {}\n'.format(args.flavour, root.name))
```

Once your package is installed, `cheby gen-mine -i INPUT.cheby` runs your
generator.  The tree passed to `run` is parsed, laid out (the addresses are
computed) and named (the C names are computed).  Two class attributes control
it further:

* `expand` (default `True`): the `x-hdl` extensions are decoded and repeats
  are unrolled into numbered copies (this is what the HDL generators use).
  Set it to `False` to keep repeats as such, for example to generate arrays.
  Override the `should_expand(args)` method if it depends on the options.
  Whatever the value, the input is fully checked before `run` is called.
* `needs_input` (default `True`): set it to `False` for a command that
  doesn't read an input file; `root` is then `None`.

A plug-in that fails to load is reported with a warning and ignored, as is a
command whose name is already used.  The `cheby.plugin` module also provides
the helpers `add_header_arguments` (the `--header` and `--no-header` options)
and `add_hdl_lang_argument` (the `--hdl` option).

