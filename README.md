# Grandma's Funniest One-Liner

Entry for the make.fun competition "Grandma's Funniest One-Liner".

`main.py` (pure Python standard library) creates `/output` if needed and
writes one line — at most 120 characters, the funniest one-line text a
grandma would send — to `/output/entry.txt`.

The line treats "favorite grandchild" as a title that can be lost by not
calling often enough, delivered with grandma's typing voice: an ellipsis,
an emphatic TWICE, and signing her name on a text.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
