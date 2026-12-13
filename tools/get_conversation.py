from collections.abc import Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from rewuu_api import request


class GetConversationTool(Tool):
    def _invoke(self, tool_parameters: dict) -> Generator[ToolInvokeMessage, None, None]:
        conversation_id = tool_parameters["conversation_id"]
        conversation = request(
            "GET",
            f"/conversations/{conversation_id}",
            self.runtime.credentials["api_key"],
        )

        form = conversation.get("form") or {}
        messages = conversation.get("messages") or []
        transcript = "\n".join(
            f"{message.get('from')}: {message.get('text')}" for message in messages
        )

        yield self.create_variable_message("id", conversation.get("id"))
        yield self.create_variable_message("form_id", form.get("id"))
        yield self.create_variable_message("form_name", form.get("name"))
        yield self.create_variable_message("status", conversation.get("status"))
        yield self.create_variable_message("submitted_at", conversation.get("submitted_at"))
        yield self.create_variable_message("customer", conversation.get("customer") or {})
        yield self.create_variable_message("transcript", transcript)
        yield self.create_variable_message("messages", messages)
        yield self.create_text_message(transcript or "The conversation has no messages.")
