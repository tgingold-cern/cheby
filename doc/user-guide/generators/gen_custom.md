# Custom pass

If you need a very specific feature, you can implement your own pass, and invoke it
using the `gen-custom` command:

```shell
cheby gen-custom [-o OUTPUT] [--custom FILE.py] -i INPUT.cheby
```

The Cheby tool will read the `gen_custom.py` file (or the file given with
`--custom`) in the current directory and call the `generate_custom` function.

For a generator that you want to reuse or distribute, writing a plug-in (see
[Writing a plug-in](../plugins.md)) is a better solution.
