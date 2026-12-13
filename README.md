# Rewuu Feedback Forms for Dify

A Dify tool plugin for [Rewuu Feedback Forms](https://rewuu.com), AI customer feedback software. It lets a Dify workflow or agent create a feedback form, read its link, and read the customer conversations it collects.

## Tools

| Tool | What it does | Rewuu endpoint |
| --- | --- | --- |
| Create feedback form | Creates and publishes a form and returns its link | `POST /forms` |
| List forms | Lists the business's forms, newest first | `GET /forms` |
| Get form | Reads one form with its link, status and settings | `GET /forms/{id}` |
| List conversations | Lists customer conversations, newest first | `GET /conversations` |
| Get conversation | Reads one conversation with every question and answer | `GET /conversations/{id}` |

## Setup

1. In Rewuu, open **Settings › Integrations › API keys** and create a key.
   - **Read only** covers the list and get tools.
   - **Full access** is needed for **Create feedback form**.
2. In Dify, install the plugin and open **Tools › Rewuu Feedback Forms › Authorize**.
3. Paste the key (`rwu_...`). The plugin checks it against `GET /me` and shows the business the key belongs to.

The key is shown once in Rewuu. Store it as you would a password.

## Usage

Add any Rewuu tool to a workflow or agent node. For example:

- **Create feedback form** with a name such as `Café visits` and a purpose such as `How guests found their visit`. The tool returns the form's id, status and shareable link.
- **List forms** to pick a form, then **List conversations** with that form's id to read what customers said.
- **Get conversation** to read one conversation's full exchange of questions and answers.

All tools accept an optional cursor and return `next_cursor` so a workflow can page through results.

## Requirements

- A Rewuu business with an API key.
- Outbound HTTPS access to `https://rewuu.com`.

The plugin only calls fixed endpoints under `https://rewuu.com/api/rest/v1`. It does not accept URLs, does not upload files, and stores nothing.

## Links

- Rewuu: https://rewuu.com
- API documentation: https://rewuu.com/docs/api
- MCP connector: https://rewuu.com/integrations/mcp
- Privacy: https://rewuu.com/privacy
- Source repository: https://github.com/madashti23/dify-plugin-rewuu
- Contact: madashti23@gmail.com

## License

MIT
