import collections
import collections.abc

if not hasattr(collections, "Sequence"):
    collections.Sequence = collections.abc.Sequence
