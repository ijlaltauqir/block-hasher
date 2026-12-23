# block-hasher

See how SHA-256 hashing protects a block of data. Project 1 of 10 in my beginner
blockchain series. Next: `mini-blockchain`.

Python 3.10+, standard library only.

## Try it

```bash
git clone https://github.com/ijlaltauqir/block-hasher
cd block-hasher
python3 block_hasher.py compare "Ali pays Sara 10" "Ali pays Sara 11"
```

```
first : 6d764d30cd9577a00e58d87cbe720844fad9ec7757eb5329e3290c765e5f1fb2
second: 323ce4a9ee9f8a59e5acc7a1b2d45ea97a1df0fb7d3f5ca811feb2950ca80c70
134 of 256 bits changed (52%)
```

One digit changed, and about half of the hash changed with it. This is called the
avalanche effect.

## Catch a tampered block

Record the hash of a block:

```bash
python3 block_hasher.py block --index 1 --data "Ali pays Sara 10"
```

```
9de269e069bf389460e81cf08f4daa17093120da7a3e6947dcc65df43be5ee7d
```

Now change the amount and check it against that hash:

```bash
python3 block_hasher.py verify 9de269e069bf389460e81cf08f4daa17093120da7a3e6947dcc65df43be5ee7d \
  --index 1 --data "Ali pays Sara 1000"
```

```
TAMPERED: this block does not match the recorded hash
```

`verify` exits with code 0 for a match and 1 for a mismatch, so scripts can use it.

## How it works

A block has three fields: `index`, `data` and `previous_hash`. They are written as JSON
with sorted keys, then hashed with SHA-256.

JSON matters here. If the fields were joined as plain text, block 1 with data `23` and
block 12 with data `3` would both become `123` and share a hash.

## Run the tests

```bash
python3 -m unittest -b
```

## Can you explain it?

1. Why can't you get the original text back from its hash?
2. Why does a block store the hash of the block before it?
3. If an attacker can change both the block and the recorded hash, does this tool help?

## Limits

- It hashes one block at a time. Linking blocks together comes in the next project.
- A hash shows that data changed. It does not show who changed it.
- For learning only, not for real money or real records.

Written with Claude as a coding partner.

[MIT License](LICENSE)
