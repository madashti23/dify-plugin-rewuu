import httpx
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from rewuu_api import RewuuError, request


class RewuuProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            request("GET", "/me", credentials.get("api_key", ""))
        except (RewuuError, httpx.HTTPError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
