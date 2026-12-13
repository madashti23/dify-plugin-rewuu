from collections.abc import Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from rewuu_api import request


class CreateFeedbackFormTool(Tool):
    def _invoke(self, tool_parameters: dict) -> Generator[ToolInvokeMessage, None, None]:
        body: dict = {
            "name": tool_parameters["name"],
            "purpose": tool_parameters["purpose"],
        }

        language = tool_parameters.get("opening_question_language")
        if language:
            body["opening_question_language"] = language

        tone = tool_parameters.get("tone")
        if tone:
            body["tone"] = tone

        response_limit = tool_parameters.get("response_limit")
        if response_limit is not None:
            body["response_limit"] = int(response_limit)

        form = request(
            "POST",
            "/forms",
            self.runtime.credentials["api_key"],
            body=body,
        )

        link = form.get("link")
        yield self.create_variable_message("id", form.get("id"))
        yield self.create_variable_message("name", form.get("name"))
        yield self.create_variable_message("link", link)
        yield self.create_variable_message("status", form.get("status"))
        yield self.create_variable_message("created_at", form.get("created_at"))

        if link:
            yield self.create_text_message(f"Created form {form.get('name')}: {link}")
        else:
            yield self.create_text_message(
                f"Created form {form.get('name')} (status: {form.get('status')})."
            )
