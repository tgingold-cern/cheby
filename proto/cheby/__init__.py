# Version is generated automatically from the git tag by setuptools-scm
# If the _version.py file doesn't exist (i.e. during local development)
# then use a "dev" version string
try:
    from ._version import version as __version__
except ImportError:
    __version__ = "dev"
