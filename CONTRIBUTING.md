# Help improve the list

## Report a mistake

Fill in the [wrong command](../../issues/new?template=wrong-command.yml) form. It asks for:

- the model and firmware
- the command you sent
- what the instrument answered

Leave out serial numbers and network addresses.

## Say you tried a model

This helps most, and needs no code. Run `scpi-commands check --out results.csv` on your
instrument, then fill in the [tested model](../../issues/new?template=tested-model.yml) form.
Reports where everything passed count too.

## Add an instrument

1. Copy `_templates/instrument` to `instruments/<maker>/<series>`.
2. Fill in the top of `README.md` and the rows of `commands.csv`.
3. Give the model, firmware and date you tried it on.

Write what a command does in your own words, not the manual's.

## Columns in commands.csv

| Column | What goes in it |
|---|---|
| group | the heading it goes under, such as Channels |
| command | the form that changes a setting |
| query | the form that reads it back |
| what it does | a few plain words |
| manual page | the page number printed in the manual |
| pdf page | the page number in the PDF |
| auto check | `yes` if the query is safe to send without asking |
| needs | the option it needs, as `*OPT?` spells it, or blank |
| note | how it was confirmed, if it is not in the manual |

## Folders

```
instruments/<maker>/<series>/
  README.md      the page people read
  commands.csv   the same list, read by the script
_templates/      copy this to add an instrument
scpi_check.py    the script
pyproject.toml   how it is packaged for pip
```
