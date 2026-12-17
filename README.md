# AIX client libraries

Client libraries for the [Agentic Intent Exchange (AIX)](https://www.brambles.ai/agentic-intent-exchange), the exchange Brambles.ai operates. AIX carries a shopper's brief from a sending agent to the one receiving agent the shopper is going to, as a signed receipt.

| Package | Language | Install | Directory |
| --- | --- | --- | --- |
| `@brambles-ai/aix` | TypeScript and JavaScript, Node 18 or later | `npm install @brambles-ai/aix` | [`packages/aix-js`](packages/aix-js) |
| `brambles-aix` | Python 3.10 or later | `pip install brambles-aix` | [`packages/aix-python`](packages/aix-python) |

## Installing 0.2.0

The registry commands above install the current npm and PyPI releases. **For the new agent arrival methods**, use the archives on [GitHub Releases](https://github.com/brambles-ai/aix-sdks/releases/tag/v0.2.0). Verify the downloaded files against `verification.json`, then run the command for your language in the download directory.

```sh
npm install ./brambles-ai-aix-0.2.0.tgz
python -m pip install ./brambles_aix-0.2.0-py3-none-any.whl
```

## What they do

Both libraries call the AIX HTTPS API at `https://aix.brambles.ai/api/aix` from your server.

- **Sending agents:** send the shopper's current task, report the store you send them to, and get the store URL to put inside your own link.
- **Receiving agents:** verify a webhook delivery and its signed receipt, acknowledge it, load the brief, redeem a handoff id from a landing or a completed order, and report a sale.
- **Framework adapters:** the two sender tools for the Vercel AI SDK, the OpenAI Agents SDK and LangChain.

### A shopper’s agent arrives before a purchase

With the shopper’s explicit permission for a named store, the sender can relay a private arrival token to the store’s backend. Starting an eligible campaign authorizes automatic delivery. When the store confirms a qualifying agent session, AIX issues the brief, charges the campaign within its monthly cap and credits the sender once. No checkout or second approval is required. Keep tokens out of model tools, links and logs. A report alone earns nothing.

See the [TypeScript example](packages/aix-js/README.md#agent-arrival) or [Python example](packages/aix-python/README.md#agent-arrival). The order redemption method remains available for completed orders.

### What a store can check

A store can independently verify the original webhook receipt against AIX’s public verification keys. Protect the receipt itself. The disclosed fields are readable. `verified` and `applied` are separate authenticated reports by the store. Compare those records to the actual agent or ranking operation. See the [verification guide](https://www.brambles.ai/agentic-intent-exchange/docs/receipt-format#verification).

## You need a key

The libraries do nothing without a key from the AIX console.

- Sign up to [send intent](https://www.brambles.ai/agentic-intent-exchange/connect?role=sender) or to [receive intent](https://www.brambles.ai/agentic-intent-exchange/connect?role=receiver).
- Sandbox keys are free. Use synthetic data. Test requests never earn or spend. A paired store can receive your test brief through its sandbox or test webhook.
- Keys are server secrets. Never put one in browser code, a model prompt, a log or a commit.

## More

- Docs: https://www.brambles.ai/agentic-intent-exchange/docs
- API description, format files, skills and the white paper: https://github.com/brambles-ai/agentic-intent-exchange
- A coding agent can set up an integration for you without these libraries: `npx skills add https://aix.brambles.ai`

## Rights

These libraries may be used only to connect to AIX, under the AIX terms. See [LICENSE](LICENSE). AIX is the subject of a US provisional patent application. © Brambles.ai.

## Verify a connection or prepare a release

The [changelog](CHANGELOG.md) covers 0.2.0 and the earlier 0.1.1 release.
See [connection and release verification](docs/verification.md) for the public probe,
package tests and artifact checks. Publication is a separate step.
