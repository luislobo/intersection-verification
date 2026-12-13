# Offline lab guide

Open [the crossing](index.html) or [the cinema](cinema.html) from a local
checkout in a modern browser. On GitHub, download the repository and
extract it first. The labs use local JavaScript and need no server.
Changing a policy resets its scenario. Follow the linked lessons to
run the independent formal checks.

Keep the sibling `workshops` directory with `labs`. Both labs load their
illustrations and [renderer](../workshops/scenes.js) from it.

| Lab | Try first | Then |
| --- | --- | --- |
| [Crossing](index.html) | Grant south and clear twice. Repeat with alternating turns. | [Service](../lessons/05-service.md) |
| [Lean walkthrough](index.html#proof) | Split the goal into cases. Break the south grant. | [Write your proof](../lessons/01-one-way.md) |
| [Cinema](cinema.html) | Let both buyers read before either claims. | [The last seat](../lessons/07-last-seat.md) |

## Optional browser regression

From the repository root with Node.js 22, npm and a local Chrome or
Chromium executable, run the following. Substitute your browser path.
The test installs no dependencies in the course tree.

```sh
tools=$(mktemp -d)
npm install --prefix "$tools" --no-audit --no-fund --ignore-scripts playwright-core@1
NODE_PATH="$tools/node_modules" CHROME_BIN=/usr/bin/google-chrome node tests/browser.cjs
```

This separate check covers both viewport sizes, the four signal policies,
the two proof outcomes and six booking orders with each claim rule.
The Python formal checker runs independently of the browser.

[References and further resources](../REFERENCES.md)
