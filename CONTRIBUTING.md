# Contributing

Corrections and new projects are welcome. Fork the repository, make the change and open a pull request, or open an issue with a link.

1. Edit `data/catalog.csv`. Do not edit files under `catalog/`, because the script overwrites them.
2. Run `python3 scripts/build.py`. It needs Python 3 and no other packages.
3. Commit the CSV and the regenerated files together.

For a new row:

- Link to the project's own repository or home page, not a fork or mirror.
- Read the license file before filling in `license`. If there is none, write `None stated`.
- Choose a maturity level from the [README](README.md#how-to-read-the-tables) and say in the pull request what supports it, such as a tapeout or a product.
- Fill in `started` (YYYY-MM) only if the project began in January 2025 or later. Use the project's own start, not the date of a mirror or a move.
- Fill in `ai_built` with the model name only if the authors say AI agents did the design or wrote the code. Use `model not named` if they don't say which.
- Keep the description to one factual sentence.

By contributing you agree that your contribution is released under the [MIT license](LICENSE).
