"""Print a simple example memory map: example."""
from cheby.plugin import Command, open_output

EXAMPLE = """memory-map:
  bus: wb-32-be
  name: example
  description: An example of a cheby memory map
  children:
    - reg:
        name: regA
        description: The first register (with some fields)
        width: 32
        access: rw
        children:
          - field:
              name: field0
              description: 1-bit field
              range: 1
"""


class Example(Command):
    name = 'example'
    help = 'print a simple example (for a starting point)'
    needs_input = False

    def run(self, args, root):
        with open_output(args.output) as f:
            f.write(EXAMPLE)


COMMANDS = [Example]
