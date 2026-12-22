# Network health demo

A small, offline Python demo inspired by network operations and automation. It uses synthetic records only and does not connect to devices or represent a production deployment.

## Checks

Each tuple contains a device name, link state, BGP state, and utilization percentage. The demo flags a link that is not up, BGP that is not Established, and utilization at or above 80%. It reports multiple issues together.

## Run

Requires Python 3.6+ and no third-party packages.

`python3 network_health.py`

## Example output (illustrative)

```
leaf-1: healthy
leaf-2: link not up, BGP not established
spine-1: utilization 86%
```

## Scope

Edit SAMPLES to explore other synthetic inputs. This is an educational example, not a live monitoring or network validation tool.
