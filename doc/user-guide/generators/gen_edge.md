# Generating EDGE file

You can generate an EDGE block definition (in CSV) with the
`gen-edge` command.  Note that you need to provide the other part of
the files.

```shell
cheby gen-edge -i INPUT.cheby
```

The memory map must be divided into address spaces (see
[Address-space](../file-format.md#address-space)), one per resource (for
example one per PCI BAR).  The generation is controlled by the
[x-driver-edge](../reference/extensions.md#x-driver-edge) extension.
