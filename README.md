# Instagram Popular AI Agent

A Python agent that analyzes **popular Instagram posts** for a search keyword, fetches profile/post metadata, optionally downloads reels, and generates an **HTML story-style report**.

It uses:
- **PydanticAI** for the agent workflow
- **SerpApi** for Instagram search/profile data
- **Instaloader** for reel/video access by shortcode
- **Poetry** for dependency management

## What this project does

Given a prompt like:

> Find popular cafe posts in Indiranagar, analyze the creators, download the best reels, and generate an HTML report.

The agent can:
1. Search Instagram popular posts for a keyword
2. Inspect details for a selected post
3. Fetch creator profile information
4. Download reel video files
5. Write a styled HTML output using the built-in `writeHTML` tool

## Project structure

```text
instagram-popular-ai-agent/
├── instagram_popular_ai_agent/
│   ├── agents/
│   │   └── insta_agent.py          # PydanticAI agent setup
│   ├── prompts/
│   │   └── insta_system_prompt.py  # Agent system prompt
│   ├── services/
│   │   ├── base_http_client.py     # HTTP utilities + file download
│   │   └── instagram_service.py    # SerpApi + Instaloader integration
│   ├── tools/
│   │   └── insta_tools.py          # Agent tools exposed to the model
│   ├── app.py                      # CLI entrypoint
│   └── test_insta_tools.py         # Manual tool test script
├── tests/
├── pyproject.toml
├── poetry.lock
└── README.md
```

## How it works

### Agent layer
`instagram_popular_ai_agent/agents/insta_agent.py`
- Loads environment variables
- Creates a `pydantic_ai.Agent`
- Registers Instagram-related tools
- Streams the agent response to stdout

### Tool layer
`instagram_popular_ai_agent/tools/insta_tools.py`
Exposes these tools to the agent:
- `searchPopularPosts(keyword)`
- `getPopularPostDetails(popularPostId)`
- `getProfileDetails(profileId)`
- `downloadReel(reelShortCode, fileName)`
- `writeHTML(htmlStr, fileName)`

### Service layer
`instagram_popular_ai_agent/services/instagram_service.py`
- Calls SerpApi's Instagram engines
- Caches searched popular posts in memory
- Uses `instaloader` to resolve reels from shortcode
- Downloads video files through `BaseHTTPClient.downloadFile`

## Requirements

- **Python 3.14**
- **Poetry**
- An **OpenAI API key**
- A **SerpApi key**

> Note: `pyproject.toml` currently pins `python = "^3.14"`, so Poetry will expect Python 3.14.x.

## Environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
SERP_BASE_URL=https://serpapi.com
SERP_API_KEY=your_serpapi_key
```

### Important security note
If secret keys were ever committed to the repository, rotate them immediately and replace them with new values.

## Setup with Poetry

### 1. Install Poetry
If Poetry is not installed:

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Verify:

```bash
poetry --version
```

### 2. Use Python 3.14
Make sure Python 3.14 is available:

```bash
python3.14 --version
```

If needed, point Poetry to it:

```bash
poetry env use python3.14
```

### 3. Install dependencies
From the project root:

```bash
poetry install
```

### 4. Activate the virtual environment
Option A:

```bash
poetry shell
```

Option B: run commands without activating shell:

```bash
poetry run <command>
```

## How to run the project with Poetry

### Run the main AI agent
From the project root:

```bash
poetry run python instagram_popular_ai_agent/app.py "Find popular coffee reels in Bangalore and create an HTML report"
```

Another example:

```bash
poetry run python instagram_popular_ai_agent/app.py "Analyze popular ice cream posts in Bangalore, compare creators, and download the best reel"
```

### Run the manual tool test script
This script directly exercises the Instagram tools and writes JSON/video outputs:

```bash
poetry run python instagram_popular_ai_agent/test_insta_tools.py
```

Expected outputs may include files like:
- `test_ice_cream.json`
- `test_popular_post_details.json`
- `test_reel_resp.json`
- `test_reel.mp4`

## Step-by-step run flow

### A. Fresh setup

```bash
git clone <your-repo-url>
cd instagram-popular-ai-agent
poetry env use python3.14
poetry install
```

Create `.env`:

```bash
cp .env.example .env
```

If there is no `.env.example`, create `.env` manually with the required keys.

Then run:

```bash
poetry run python instagram_popular_ai_agent/app.py "Find popular cafe reels in Indiranagar and build a report"
```

### B. Daily usage

```bash
cd instagram-popular-ai-agent
poetry run python instagram_popular_ai_agent/app.py "your prompt here"
```

## Example prompts

- `Find popular cafe posts in Indiranagar and summarize the best creators.`
- `Search popular ice cream reels in Bangalore, download the best reel, and generate HTML.`
- `Analyze trending coffee creators and create a lightweight report.`

## Outputs

Depending on the prompt, the project may generate:
- Downloaded `.mp4` reel files
- `.html` reports written by the agent
- `.json` data dumps from manual tests

## Notes and limitations

1. **The agent relies on external APIs**
   - OpenAI is used for the LLM
   - SerpApi is used for Instagram search/profile information

2. **Popular post details depend on in-memory cache**
   - `getPopularPostDetails()` only works for post IDs returned during the current `searchPopularPosts()` call.

3. **Module execution style**
   - This project is currently safest to run as:
     ```bash
     poetry run python instagram_popular_ai_agent/app.py "..."
     ```
   - Running with `python -m instagram_popular_ai_agent.app` may require import cleanup.

4. **Tests are minimal**
   - `test_insta_tools.py` is more of a manual integration script than a formal test suite.

5. **HTML generation is agent-driven**
   - The final report quality depends on the model output and tool usage.

## Recommended improvements

To make the project more production-ready, consider:
- Adding a real `.env.example`
- Moving to package-relative imports
- Adding proper pytest-based tests
- Declaring `requests` and `python-dotenv` explicitly in `pyproject.toml`
- Adding structured logging
- Saving generated HTML outputs in a dedicated `outputs/` folder
- Adding error handling for missing environment variables

## Troubleshooting

### Poetry says Python version is incompatible
Because the project requires Python 3.14:

```bash
poetry env use python3.14
```

Then reinstall:

```bash
poetry install
```

### Missing API key errors
Make sure `.env` exists and includes:
- `OPENAI_API_KEY`
- `SERP_BASE_URL`
- `SERP_API_KEY`

### Reel download fails
Possible reasons:
- Invalid shortcode
- Instagram access restrictions
- Network/rate limiting
- Instaloader unable to resolve the post

### SerpApi request fails
Check:
- The API key is valid
- `SERP_BASE_URL` is correct (`https://serpapi.com`)
- Your SerpApi account/quota is active

## Current command summary

Install:

```bash
poetry install
```

Run agent:

```bash
poetry run python instagram_popular_ai_agent/app.py "Find popular reels for a niche and create HTML"
```

Run tool test:

```bash
poetry run python instagram_popular_ai_agent/test_insta_tools.py
```

## License

Add your preferred license here.
