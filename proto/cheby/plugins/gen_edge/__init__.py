"""EDGE generation: gen-edge."""
from cheby.plugin import Command, open_output
from . import gen_edge


class GenEdge(Command):
    name = 'gen-edge'
    help = 'generate EDGE file'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_edge.generate_edge(f, root)


COMMANDS = [GenEdge]
