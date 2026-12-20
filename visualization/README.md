# Interactive atlas

[Repository overview](../README.md). Run commands from the repository root.

## Browse online

The [interactive atlas](https://brteja1.github.io/mathematical-abstractions/) supports subject categories, specialization hierarchies, search, relationship filters, concept details, keyboard selection, pan and zoom. Concept links open the corresponding Markdown records on GitHub. The standalone [`visualization/index.html`](../visualization/index.html) also works offline.

Choose **Subjects**, **Specializations**, or **Dependencies** in the atlas. Subjects use nested arcs; the other views place general concepts or prerequisites above their dependents. Dependency cycles share a level. See the [hierarchy guide](../docs/HIERARCHY.md) for navigation and relationship conventions.

Subject categories use `parentCategory` in `data/shared.json` for nesting. Broad subjects appear on outer arcs; subsubjects appear on inner arcs within the same angular span. Selecting a subject includes its subsubjects; this navigation hierarchy does not imply concept specialization or axiom inheritance.

The [Pages workflow](../.github/workflows/pages.yml) rebuilds, validates and publishes the viewer on pushes to `main`.

In **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source to use this workflow. It publishes the rebuilt viewer directly at the site root. For local use, run `make markdown` and open `visualization/index.html`. The root `.nojekyll` marker prevents Jekyll from interpreting mathematical Markdown when serving a prepared static tree. Branch publishing from a source-only checkout does not include the ignored generated viewer; use the Actions workflow for GitHub Pages.
