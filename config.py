"""Settings you can change. Everything is in one place on purpose."""

# OpenAI model used to summarize posts (a small, cheap one is enough).
# If a run fails with "model not found", change this to a current small model
# listed at https://platform.openai.com/docs/models
MODEL = "gpt-5.4-nano"

# Cost control: maximum number of NEW posts sent to the AI per daily run.
MAX_NEW_POSTS_PER_RUN = 30

# Only look at posts that sparked a discussion (real problems get replies).
MIN_COMMENTS = 3

# How many top replies to read per post (these often contain the solutions).
TOP_COMMENTS = 5
