# Source
- Repo: https://github.com/21st-dev/magic-mcp (commit 6b5299e). Licence: ISC. Magic MCP is now the "21st MCP" (https://21st.dev/api/mcp).
- Installed as a Claude Code plugin: `claude plugin marketplace add 21st-dev/magic-mcp && claude plugin install 21st@21st-dev`.
- The MCP needs a free API key from https://21st.dev/mcp in the API_KEY_21ST variable. Getting it means signing in to 21st.dev, so Zayn does that and sets the key himself. We never type keys.
- Free tier: catalog search plus 2 component installs a day. Paid components and hosted AI generation stay off (free tools only).
- Without a key, community components still install with `npx shadcn@latest add "https://21st.dev/r/author/component"`.
