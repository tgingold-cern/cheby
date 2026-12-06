"""Silecs generation: gen-silecs."""
from cheby.plugin import Command, open_output
from . import gen_silecs


class GenSilecs(Command):
    name = 'gen-silecs'
    help = 'generate Silecs file'

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_silecs.generate_silecs(f, root)


COMMANDS = [GenSilecs]
