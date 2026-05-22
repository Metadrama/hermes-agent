"""Google Cloud Vertex AI provider profile.

vertex: Google Cloud Vertex AI (ADC OAuth or Explicit Credentials) — uses GeminiNativeClient.

Uses the custom native client that bypasses the standard OpenAI transport.
The API scheme requires a GCP project and location (region).
"""

from typing import Any
from providers import register_provider
from providers.base import ProviderProfile


class VertexProfile(ProviderProfile):
    """Vertex AI profile — inherits Gemini payload translation but modifies base_url dynamically."""

    def build_extra_body(
        self, *, session_id: str | None = None, **context: Any
    ) -> dict[str, Any]:
        """Emit extra_body.thinking_config (native) mirroring Gemini."""
        from agent.transports.chat_completions import (
            _build_gemini_thinking_config,
        )

        model = context.get("model") or ""
        reasoning_config = context.get("reasoning_config")

        raw_thinking_config = _build_gemini_thinking_config(model, reasoning_config)
        if not raw_thinking_config:
            return {}

        return {"thinking_config": raw_thinking_config}


vertex = VertexProfile(
    name="vertex",
    aliases=("google-vertex", "gcp-vertex"),
    api_mode="chat_completions",
    env_vars=("GCP_PROJECT", "GCP_LOCATION", "GOOGLE_APPLICATION_CREDENTIALS"),
    base_url="https://us-central1-aiplatform.googleapis.com/v1",
    auth_type="oauth_external",
    default_aux_model="gemini-3-flash-preview",
)

register_provider(vertex)
