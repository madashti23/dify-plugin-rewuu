from collections.abc import Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from rewuu_api import request


def _summary(conversation: dict) -> dict:
    form = conversation.get("form") or {}
    return {
        "id": conversation.get("id"),
        "form_id": form.get("id"),
        "form_name": form.get("name"),
        "status": conversation.get("status"),
        "submitted_at": conversation.get("submitted_at"),
    }


class ListConversationsTool(Tool):
    def _invoke(self, tool_parameters: dict) -> Generator[ToolInvokeMessage, None, None]:
        params: dict = {}

        form_id = tool_parameters.get("form_id")
        if form_id:
            params["form_id"] = form_id

        since = tool_parameters.get("since")
        if since:
            params["since"] = since

        limit = tool_parameters.get("limit")
        if limit is not None:
            params["limit"] = int(limit)

        cursor = tool_parameters.get("cursor")
        if cursor:
            params["cursor"] = cursor

        page = request(
            "GET",
            "/conversations",
            self.runtime.credentials["api_key"],
            params=params,
        )

        items = page.get("data") or []
        conversations = [
            _summary(item)
            for item in items
            if not item.get("product") or item.get("product") == "feedback"
        ]
        next_cursor = page.get("next_cursor") or ""

        yield self.create_variable_message("conversations", conversations)
        yield self.create_variable_message("next_cursor", next_cursor)
        yield self.create_text_message(f"Returned {len(conversations)} conversation(s).")
