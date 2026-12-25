# Form design

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

The data standard defines a [form](../forms.md) whose questions record a judgement or a species. This page lists what a form cannot express yet.

## Open questions

1. **How do we record the type of a call, a count or a note?** A form has no such question, and an [annotation](../annotations.md#annotation-record) has no field for the answer. Decide how to store the answer first, with one real example. The choice affects search, export and [names for permission](../annotations.md#metadata-fields).
   - *A* — The annotation has the value. "Song" is an [attribute](richer-annotations.md#attributes) of the Barred Owl annotation.
   - *B* — A separate record names the annotation and has the value. Another reviewer can then add "song" to an existing annotation.
2. **Can one question have several answers?** A reviewer who hears three other species makes three annotations. Each can name the same question. The form does not say whether the reviewer may give more than one.

**Also left for form design** — Boxes with frequencies, a subset of a taxonomy, default answers, marks and written instructions.
