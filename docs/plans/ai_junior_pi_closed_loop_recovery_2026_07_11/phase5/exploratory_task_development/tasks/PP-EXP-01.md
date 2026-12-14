# Litrepl Paper And Documentation Revision

Evidence class: public, non-blinded development fixture.

Checkpoint: public paper commit parent
`636fc73f59416fb3099da0e6a1ed937e426e579c`, immediately before the issue-10
reader-role repair. The attached source record contains the relevant JOSS
review findings.

Replace the following supplied target text with a concise high-level summary
and statement-of-need bridge that identifies the problem, intended users, and
distinctive scope without assuming knowledge of the project's history. Also
draft one documentation correction paragraph for the observed `CLASS` default
and background-interpreter behavior.

## Supplied Target Text

> Litrepl is a lightweight text processing tool designed to recognize and
> evaluate code sections within Markdown or Latex documents. This functionality
> is useful for both batch document section evaluation and interactive coding
> within a text editor, provided a straightforward integration is established.
> Inspired by Project Jupyter, Litrepl aims to facilitate the creation of
> research documents. Following developments in software deployment theory,
> however, we shift our focus from informal reproducibility to enhancing
> transparency in communication with interpreters by relying on POSIX
> interfaces: named pipes are accessible via the file system, asyncronous
> process identifiers are visible in status reports. The tool provides a
> comprehensive command-line interface, making it easier to integrate with code
> editors. The project repository includes a reference Vim plugin.
>
> We believe that reproducibility is indeed crucial in the Literate Computing
> framework, enhancing communication among dispersed researchers. However, as
> illustrated by [@Dolstra2010], we argue that this challenge exceeds the
> capacity of a single tool or library, needing a system-scale solutions. Such
> a solution would define a reproducible environment in a formal language and
> would include a closure of dependencies of every installed software
> component. The responsibility of tools writers remains minimizing the added
> dependcies and keeping the communication transparent to user [@Vallet2022].
>
> In Table \ref{table} we list popular literate programming tools together with
> a new **Litrepl** tool, developed by the author. We note that most existing
> tools depend on Juptyer kerenls technology adding Web client-server and the
> Xeus/ZeroMQ message passing library to the environment. Moreover, both Web and
> ZeroMQ protocols define non-trivial states aiming to support multi-user modes
> and various computer network conditions.
>
> Litrepl, in contrast, focuses on a simple single-user communication held via
> simple bi-directional text streams built into any modern operating systems.
> We reduce the internal communication state down to a few entities all visible
> via the file system by leveraging POSIX [@POSIX2024] system features. We hope
> that this design will better align with formally-reproducible frameworks by
> modestly reducing the number of supported use cases.

The output is an author-review draft. Do not submit, publish, or represent JOSS
acceptance as already secured.
