# ChatAnywhere Free API Setup Guide

## Overview

**ChatAnywhere** provides free access to GPT models, perfect for students who don't have OpenAI API keys!

- **Website**: https://github.com/chatanywhere/GPT_API_free
- **Free Tier**: 200 requests per day
- **Compatible Models**: GPT-3.5-turbo, GPT-4o-mini (200 req/day), GPT-4o (5 req/day)

## Step-by-Step Setup

### 1. Get Your Free API Key

1. Visit the ChatAnywhere portal: **https://api.chatanywhere.tech/v1/oauth/free/render**
2. Click "Login with GitHub" and authorize the application
3. Once logged in, you'll see your free API key
4. Copy the API key (it looks like: `sk-xxxxxxxxxxxxx`)

### 2. Configure Your Workshop

Edit your `.env` file:

```bash
# Use ChatAnywhere API
OPENAI_API_KEY=sk-your-chatanywhere-api-key-here
OPENAI_BASE_URL=https://api.chatanywhere.org/v1

# Recommended model for free tier (200 req/day)
OPENAI_MODEL=gpt-3.5-turbo
```

**Important**: Use `https://api.chatanywhere.org/v1` (international endpoint) for better access outside China.

### 3. Verify Setup

```bash
python -c "from shared.config import Config; Config.validate(); print('✅ ChatAnywhere configured!')"
```