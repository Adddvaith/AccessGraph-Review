# AccessGraph Review

Recommend access reviews by learning typical permission patterns from peers.

A binary user-permission matrix is projected onto latent roles using truncated SVD. Each account is held out while learning the role basis. Granted permissions with high reconstruction error go to a human reviewer. Scores measure mismatch, not malicious intent. Small teams and legitimate specialists can look unusual. No permission changes are made.

## Run locally

Use Python 3.12 in a virtual environment. The default run uses the included synthetic fixture.

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

Copy [sample.json](sample.json) to `private-input.json`, edit the values and run `python main.py private-input.json`. Keep sensitive records out of version control.

## Example result

~~~json
{
  "review": [
    {
      "user": "buyer7",
      "grant": "payments",
      "gap": 0.666666666666667,
      "peer_count": 7
    },
    {
      "user": "finance0",
      "grant": "invoices",
      "gap": 0.016872971940723458,
      "peer_count": 6
    },
    {
      "user": "finance1",
      "grant": "invoices",
      "gap": 0.016872971940723458,
      "peer_count": 6
    },
    {
      "user": "finance2",
      "grant": "invoices",
      "gap": 0.016872971940723458,
      "peer_count": 6
    },
    {
      "user": "finance3",
      "grant": "invoices",
      "gap": 0.016872971940723458,
      "peer_count": 6
    }
  ]
}
~~~

