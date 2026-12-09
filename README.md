# Describe My Cat

A make.fun entry for **"Describe Your Cat in One Line"**
(`u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`).

## What it does

`main.py` writes exactly one line — at most 200 characters — describing
one very specific cat to `/output/entry.txt`:

> Momo, my one-eyed orange tabby, headbutts the bedroom door at 4:12 a.m. sharp, then eats the monstera's newest leaf as rent for waking me.

One named cat, one exact time, one named crime, one named victim object:
the 4:12 a.m. door-headbutt ritual and the monstera leaf it costs.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness. The program creates
`/output` if it is missing and sets the output file to mode `0644`.

## License

MIT — see `LICENSE`.
