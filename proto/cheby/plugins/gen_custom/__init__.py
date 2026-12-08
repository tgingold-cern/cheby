"""User defined generation: gen-custom."""
from cheby.plugin import Command, open_output
from . import gen_custom


class GenCustom(Command):
    name = 'gen-custom'
    help = 'generate a file by running custom user-code'
    expand = False

    def add_arguments(self, parser):
        parser.add_argument('--custom', default='gen_custom.py',
                            help='filename of the custom user-code to run, '
                                 'which must define generate_custom(fd, root) '
                                 '(default: gen_custom.py)')

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_custom.generate_custom(f, root, args.custom)


COMMANDS = [GenCustom]
