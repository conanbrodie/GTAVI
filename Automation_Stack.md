---
# AUTOMATION STACK & TOOL RECOMMENDATIONS
# Minimal Manual Work. Maximum Output Quality.
---

## THE COMPLETE TOOL STACK

### TIER 1: ESSENTIAL (Use on Every Production)

| Tool | Purpose | Cost | Why It's Essential |
|------|---------|------|-------------------|
| **DaVinci Resolve** | Video editing, color grading, VFX | FREE ($295 Studio for advanced features) | Professional-grade, free tier is sufficient for Shorts. Best color grading in the industry. |
| **ElevenLabs** | AI voiceover, voice cloning, SFX | $5-22/month | Most natural AI voices. Clone your own voice for brand consistency. |
| **Whisper (OpenAI)** | Speech-to-text, subtitle generation | $0.006/minute | Best accuracy for gaming terminology. Handles accents and fast speech. |
| **Canva Pro** | Thumbnails, graphics, templates | $13/month | Fast template-based design. Brand kit ensures consistency. |
| **CapCut** | Quick mobile edits, AI features, templates | FREE | Best for rapid iteration and mobile-first editing. AI tools are genuinely useful. |
| **Topaz Video AI** | Upscaling, frame interpolation, enhancement | $199 (one-time) | Essential for zooming into trailer frames without losing quality. |
| **Udio** | AI music generation (instrumental) | $10/month | Original, copyright-free music that sounds professionally composed. |
| **Epidemic Sound** | Licensed SFX and music library | $15/month | Copyright-safe music and sound effects. Critical for monetization. |

### TIER 2: HIGH-VALUE (Use for T1 Content & Special Projects)

| Tool | Purpose | Cost | When to Use |
|------|---------|------|-------------|
| **Runway Gen-3** | AI video generation, motion brush, inpainting | $15-35/month | Map animations, background extensions, motion effects |
| **Midjourney v7** | AI image generation (thumbnails, concepts) | $10-30/month | Thumbnail base images, concept art, visual exploration |
| **Veo 3 (Google)** | AI video generation (photorealistic) | $20-50/month (via Gemini Advanced) | AI-generated B-roll when original footage isn't available |
| **Kling 2.0** | AI video generation (motion coherence) | ~$20/month | Alternative to Veo when motion smoothness is priority |
| **Descript** | Transcription, text-based editing, overdub | $15/month | Batch subtitle processing, text-based rough cuts |
| ** TubeBuddy** | YouTube SEO, A/B testing, analytics | $4-20/month | Tag optimization, thumbnail A/B testing, trend alerts |
| **Later** | Cross-platform scheduling | $15/month | Queue content across all four platforms from one dashboard |

### TIER 3: NICE-TO-HAVE (Batch Operations & Scale)

| Tool | Purpose | Cost | When to Use |
|------|---------|------|-------------|
| **Adobe Premiere Pro** | Advanced editing, After Effects integration | $55/month | When you need complex motion graphics or AE workflows |
| **Photoshop** | Advanced image compositing, thumbnail refinement | $22/month | Complex thumbnail compositing beyond Canva's capability |
| **Make (Integromat)** | Workflow automation, API connections | $9-16/month | Connect tools: auto-download trailer → generate script → queue for editing |
| **Airtable** | Content database, production tracking | FREE | Track every Short in production, scheduled, and published |
| **Notion** | Documentation, SOPs, content calendar | FREE | Central knowledge base for the entire studio |

---

## AUTOMATION WORKFLOWS

### WORKFLOW 1: Trend Alert → Script Draft (Fully Automated)

```
TRIGGER: Google Alert / RSS / Reddit keyword match
  ↓
ACTION: Webhook → Make (Integromat)
  ↓
ACTION: Make sends alert to GPT/Claude API with prompt template
  ↓
OUTPUT: Draft script, hook options, and SEO metadata generated
  ↓
ACTION: Draft saved to Airtable with status = "Needs Review"
  ↓
NOTIFICATION: Slack / Discord alert to producer
```

**Prompt Template for Auto-Script Generation:**
```
You are a viral gaming content scriptwriter. Write a 50-second YouTube Short script about the following GTA 6 topic:

TOPIC: [insert trend alert]

Requirements:
- Hook must stop the scroll in the first 2 seconds
- Word-for-word voiceover script with timing
- Include 2-3 specific visual cues for the editor
- End with a question that drives comments
- Tone: knowledgeable, excited, fast-paced
- Max 120 words total

Output format:
1. Hook (text overlay + voiceover)
2. Body (timestamped)
3. CTA (timestamped)
```

---

### WORKFLOW 2: Script → Voiceover → Subtitles (Semi-Automated)

```
INPUT: Approved script from Airtable
  ↓
ACTION: Copy script to ElevenLabs
  ↓
ACTION: Generate voiceover with brand voice profile
  ↓
OUTPUT: .WAV file (48kHz, 320kbps)
  ↓
ACTION: Upload .WAV to Whisper API
  ↓
OUTPUT: .SRT subtitle file with timestamps
  ↓
ACTION: Import .SRT into Descript for timing refinement
  ↓
OUTPUT: Final .SRT synced to beat sheet
```

**ElevenLabs Voice Profile Settings (Brand Voice):**
```
Voice: Adam (or your cloned voice)
Model: Eleven Multilingual v2
Stability: 0.50 (balanced, natural variation)
Similarity: 0.75 (clear but not robotic)
Style: 0.30 (slightly expressive, not theatrical)
Speed: 1.0 (normal pacing — adjust in editing if needed)
```

---

### WORKFLOW 3: Thumbnail Generation (Semi-Automated)

```
INPUT: Short topic + thumbnail type from template
  ↓
ACTION: Generate Midjourney image using Thumbnail_Brief_Template.md prompt
  ↓
OUTPUT: 4 image variations
  ↓
ACTION: Select best image → import to Canva Pro
  ↓
ACTION: Apply brand template (text layers, logo, color grading)
  ↓
OUTPUT: 1080×1920 PNG thumbnail
  ↓
ACTION: Upload to Airtable linked to Short record
```

**Canva Brand Kit Setup:**
- Primary color: #FF9500
- Secondary color: #000000
- Accent color: #FFFFFF
- Headline font: Bebas Neue
- Body font: Montserrat Bold
- Logo: PNG with transparent background, 200×200px minimum
- Templates: 5 thumbnail layouts saved as "Brand Templates"

---

### WORKFLOW 4: Upload & Cross-Post (Semi-Automated)

```
INPUT: Final video file + metadata package from Airtable
  ↓
ACTION: Upload to Later (or Buffer) content calendar
  ↓
ACTION: Platform-specific posts scheduled with optimized copy
  ↓
TRIGGER: Scheduled publish time
  ↓
OUTPUT: Live on YouTube Shorts, TikTok, Instagram Reels, Facebook Reels
  ↓
ACTION: Auto-post link to Slack/Discord for monitoring
  ↓
ACTION: Set calendar reminder for 30-minute comment pinning
```

**Optimal Posting Schedule (GMT, adjust for your audience):**

| Day | Platform | Time | Content Type |
|-----|----------|------|--------------|
| Mon | YouTube Shorts | 15:00 | Analysis/Deep Dive |
| Mon | TikTok | 20:00 | Trending/Reaction |
| Tue | Instagram Reels | 19:00 | Character/Visual |
| Tue | Facebook Reels | 20:00 | News/Discussion |
| Wed | YouTube Shorts | 15:00 | Easter Egg/Secret |
| Wed | TikTok | 20:00 | List/Countdown |
| Thu | Instagram Reels | 19:00 | Comparison/Graphics |
| Thu | Facebook Reels | 20:00 | Community/Theory |
| Fri | YouTube Shorts | 15:00 | Fun/Entertainment |
| Fri | TikTok | 20:00 | Trending Sound/Format |
| Sat | Instagram Reels | 12:00 | Best of the week |
| Sat | Facebook Reels | 13:00 | Community highlight |
| Sun | ALL PLATFORMS | 14:00 | Trailer remix / compilation |

---

### WORKFLOW 5: Analytics & Optimization (Weekly, Automated)

```
TRIGGER: Every Sunday at 10:00 GMT
  ↓
ACTION: Python script pulls data from:
        - YouTube Analytics API
        - TikTok Analytics
        - Instagram Insights (manual export or Meta API)
        - Facebook Insights
  ↓
OUTPUT: Aggregated dashboard in Google Sheets / Notion
  ↓
ACTION: Script calculates:
        - Top performer by platform
        - Worst performer by platform
        - Average retention rate
        - CTR trends
        - Best posting times (actual vs. scheduled)
  ↓
OUTPUT: Weekly report auto-generated
  ↓
ACTION: Insights feed into next week's content calendar
```

**Sample Python Dashboard Script (Google Sheets integration):**
```python
# Requires: gspread, google-auth, pandas
# Publishes weekly analytics to a Google Sheet with charts

# Key metrics to track:
# - Views per Short (by platform)
# - Avg View Duration (%) 
# - Likes, Comments, Shares (absolute + rate)
# - Followers/Subscribers gained per Short
# - Best performing hook type (A/B test tracking)
# - Best performing thumbnail type
# - Best posting time (correlation analysis)
```

---

## MINIMUM VIABLE STACK (Budget-Conscious)

If you need to start with $0-50/month:

| Tool | Free Tier | What You Get |
|------|-----------|--------------|
| DaVinci Resolve | FREE | Full professional editing |
| CapCut | FREE | Mobile editing, AI captions, templates |
| Canva Free | FREE | Basic thumbnails, limited templates |
| Whisper (OpenAI) | PAYG | $0.006/minute — extremely cheap |
| Udio Free | FREE | 600 credits/month = ~10 instrumental tracks |
| YouTube Studio | FREE | Scheduling, analytics, SEO tools |
| TikTok Native | FREE | Scheduling, analytics, Creative Center |
| Instagram/Meta | FREE | Business Suite scheduling |
| Google Sheets | FREE | Content calendar, analytics tracking |
| Google Alerts | FREE | Trend monitoring |

**Total monthly cost: ~$5-10** (Whisper usage + Udio credits if needed)

---

## SCALING STACK (High-Volume Production)

For 3-5 Shorts per day across 4 platforms:

| Tool | Monthly Cost | Role |
|------|-------------|------|
| DaVinci Resolve Studio | $25 (subscription) | Advanced color, multi-user collaboration |
| ElevenLabs | $22 | 100,000 characters/month (voiceover for all Shorts) |
| Udio | $30 | Unlimited AI music generation |
| Midjourney | $30 | Unlimited image generation |
| Canva Pro | $13 | Thumbnails, graphics, brand kit |
| Later | $15 | Cross-platform scheduling |
| TubeBuddy | $9 | YouTube SEO and A/B testing |
| Epidemic Sound | $15 | Unlimited licensed SFX and music |
| Make (Integromat) | $16 | Workflow automation |
| Airtable | $12 | Content database and production tracking |
| **TOTAL** | **~$187/month** | Full studio automation |

---

## AI TOOL SELECTION DECISION TREE

```
Do you need to generate original video footage?
├── YES → Is photorealism critical?
│   ├── YES → Veo 3 (best realism)
│   └── NO → Kling 2.0 (best motion) or Runway (best control)
│
└── NO → Do you need to enhance existing footage?
    ├── YES → Is it upscaling low resolution?
    │   ├── YES → Topaz Video AI (best quality)
    │   └── NO → Is it frame interpolation (slow-mo)?
    │       ├── YES → Topaz Video AI or Rife
    │       └── NO → CapCut AI (quick enhancement)
    │
    └── NO → Do you need editing?
        ├── YES → Is it fast-paced Shorts?
        │   ├── YES → DaVinci Resolve (control) or CapCut (speed)
        │   └── NO → Descript (text-based editing)
        │
        └── NO → Do you need thumbnails?
            ├── YES → Midjourney (base) + Canva (text/layout)
            └── NO → Do you need music?
                ├── YES → Udio (original) or Epidemic Sound (licensed)
                └── NO → Do you need voiceover?
                    └── YES → ElevenLabs (most natural)
```

---

## EMERGING TOOLS TO WATCH (2025-2026)

| Tool | Capability | Why It Matters for GTA VI Content |
|------|------------|----------------------------------|
| **Suno v4** | AI music with lyrics + instrumental | Could generate custom GTA-style radio tracks for background |
| **Pika 2.0** | Fast AI video generation | Rapid B-roll creation for when actual footage is scarce |
| **ElevenLabs SFX** | AI-generated sound effects | Custom gunshots, car engines, city ambience without licensing |
| **Adobe Firefly Video** | Generative video in Premiere | Seamless integration with existing Adobe workflows |
| **Luma Dream Machine** | Free AI video generation | Good for quick tests and concept exploration |
| **Hedra / LivePortrait** | Animate still images into video | Could animate GTA 6 screenshots for dynamic Shorts content |

---

*Document: `Automation_Stack.md` | Studio: GTA VI Short-Form Content Studio*
