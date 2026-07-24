# tendermint-watchlists

Validator + sentry peer lists per chain, consumed by the alerting rules in
[node-health-monitor](../node-health-monitor). Keeps known-good peers, seed
nodes and RPC endpoints in one reviewed place instead of scattered in configs.

## Files

| file | purpose |
|---|---|
| `chains/gaia.yaml` | cosmos hub persistent peers, seeds, rpc |
| `chains/cometbft.yaml` | cometbft test harness peers |
| `chains/copperline.yaml` | our own devnet topology |
| `labels.yaml` | prometheus relabel rules |

Every entry carries a `last_seen` stamp; `scripts/stale.py` flags anything
older than 14 days so dead peers get pruned before they page anyone at 3am.

## Usage

```
python3 scripts/stale.py chains/
```

Output feeds `sentry-topology` generation for the current epoch.
