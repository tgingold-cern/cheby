# Generating Devicetree

A device tree describing the memory map can be generated with
the `gen-devicetree` command:

```shell
cheby gen-devicetree -o OUTPUT.dtsi -i INPUT.cheby
```

Each submap carrying an `x-devicetree` extension is emitted as a node.
The `x-interrupts` extension describes the interrupt wiring between
these nodes.  See [x-devicetree](../reference/extensions.md#x-devicetree) and
[x-interrupts](../reference/extensions.md#x-interrupts) in the extensions chapter.

## Generating install script

The `gen-install-script` command generates the address ranges of the devices
of a memory map, as shell-style variable assignments that an install script
can source or parse:

```shell
cheby gen-install-script -o OUTPUT -i INPUT.cheby
```
