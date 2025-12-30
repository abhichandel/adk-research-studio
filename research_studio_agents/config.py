import os
import litellm
from google.adk.models.lite_llm import LiteLlm

# Configure LiteLLM proxy settings - this is required for ADK to use LiteLLM models
litellm.use_litellm_proxy = True

# Create ADK's LiteLLM model wrapper with proxy configuration
lite_llm_model = LiteLlm(
    model="ai-studio-gemini-2.5-flash",
    api_base=os.getenv("LITELLM_PROXY_API_BASE"),
    api_key=os.getenv("LITELLM_PROXY_GEMINI_API_KEY"),
)
