from collections.abc import Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from rewuu_api import request


class GetFormTool(Tool):
    def _invoke(self, tool_parameters: dict) -> Generator[ToolInvokeMessage, None, None]:
        form_id = tool_parameters["form_id"]
        form = request(
            "GET",
            f"/forms/{form_id}",
            self.runtime.credentials["api_key"],
        )

        yield self.create_variable_message("id", form.get("id"))
        yield self.create_variable_message("name", form.get("name"))
        yield self.create_variable_message("purpose", form.get("purpose"))
        yield self.create_variable_message("link", form.get("link") or "")
        yield self.create_variable_message("status", form.get("status"))
        yield self.create_variable_message("response_limit", form.get("response_limit") or 0)
        yield self.create_variable_message("created_at", form.get("created_at"))
        yield self.create_text_message(
            f"{form.get('name')} ({form.get('status')}): {form.get('link') or 'no link yet'}"
        )
