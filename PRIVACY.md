# Privacy

Rewuu Feedback Forms is a plugin for [Dify](https://dify.ai) that connects a Dify app to the Rewuu Feedback Forms public REST API at `https://rewuu.com/api/rest/v1`.

## What the plugin sends

When a tool runs, the plugin sends only what that tool needs to the fixed Rewuu endpoint over HTTPS, together with your Rewuu API key:

- **Create feedback form**: the form name, purpose, and any optional language, tone and response limit you set.
- **List forms**, **Get form**, **List conversations**, **Get conversation**: the form or conversation id, and any list filters such as limit, cursor, form id or since date.

The plugin has no arbitrary URL, host or path input, so it cannot be pointed at a server other than `https://rewuu.com`.

## What the plugin stores and logs

The plugin stores nothing and writes no logs. The API key is held by Dify as a provider credential and is sent only in the `Authorization` header of the request to Rewuu. Error messages returned to Dify contain Rewuu's own error text and never include the key.

## What Rewuu does with the data

Rewuu receives the request as the business that owns the API key and processes it under the [Rewuu privacy policy](https://rewuu.com/privacy). Forms, conversations and the data in them belong to that business and are kept in Rewuu according to that policy.

## What Dify stores

Dify stores the API key you enter and, depending on your app, the inputs and outputs of the tools in your workflow runs. That storage is governed by your Dify deployment and its own privacy policy.

## Contact

Questions about this plugin: madashti23@gmail.com
