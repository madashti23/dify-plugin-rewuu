from collections.abc import Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from rewuu_api import request


class ListFormsTool(Tool):
    def _invoke(self, tool_parameters: dict) -> Generator[ToolInvokeMessage, None, None]:
        params: dict = {}

        limit = tool_parameters.get("limit")
        if limit is not None:
            params["limit"] = int(limit)

        cursor = tool_parameters.get("cursor")
        if cursor:
            params["cursor"] = cursor

        page = request(
            "GET",
            "/forms",
            self.runtime.credentials["api_key"],
            params=params,
        )

        forms = page.get("data") or []
        next_cursor = page.get("next_cursor") or ""

        yield self.create_variable_message("forms", forms)
        yield self.create_variable_message("next_cursor", next_cursor)
        yield self.create_text_message(f"Returned {len(forms)} form(s).")
