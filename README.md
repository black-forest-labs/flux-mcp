<p align="center">
  <a href="https://bfl.ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://bfl.ai/brand/logotype-white.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://bfl.ai/brand/logotype-black.svg">
      <img alt="Black Forest Labs" src="https://bfl.ai/brand/logotype-black.svg" width="220">
    </picture>
  </a>
</p>

<h1 align="center">FLUX MCP</h1>

<p align="center">
  <strong>Bring FLUX into the tools you already use.</strong><br>
  Generate, edit, vary, and browse FLUX and videos from any MCP-compatible client.
</p>

<p align="center">
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.black-forest-labs%2Fflux-mcp"><img alt="MCP Registry" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fio.github.black-forest-labs%252Fflux-mcp%2Fversions%2Flatest&query=%24.server.version&label=MCP%20Registry&logo=modelcontextprotocol&color=b9b5d0"></a>
  <a href="./LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-07130e.svg"></a>
  <a href="https://docs.bfl.ai/api_integration/mcp_integration"><img alt="Docs" src="https://img.shields.io/badge/Docs-docs.bfl.ai-07130e"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#showcase">Showcase</a> ·
  <a href="#tools">Tools</a> ·
  <a href="#prompting-skills">Skills</a> ·
  <a href="#example-prompts">Examples</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

<p align="center">
  <video src="https://github.com/black-forest-labs/flux-mcp/raw/main/assets/demo.mp4" controls width="100%"></video>
</p>

---

The **FLUX MCP server** exposes the full FLUX toolkit — text-to-image, image editing, multi-reference composition, virtual try-on, FLUX 3.1 video, variations, and history — to any client that speaks the [Model Context Protocol](https://modelcontextprotocol.io). Generate options in parallel, edit attached images through prompts, try garments on a photo, animate stills into clips with audio, and branch into variations from any result you like. No API code, no keys pasted into the conversation.

- **Hosted, remote, OAuth-only.** Connect to `https://mcp.bfl.ai`. Sign in with your BFL account, pick the org to bill, done.
- **FLUX 3.1 Image, the default.** Text-to-image, edits, multi-reference composition, masked local edits (`mask`), layout control (`bounding_boxes`), web grounding (`grounding`), `quality` / `fast` modes, and `jpeg` / `png` output.
- **FLUX 3 Image & Klein.** Previous FLUX 3 Image release plus FLUX 3 Image Klein — the fast, cheap sibling for volume work and repeatable output with `seed`, `steps`, and `output_format`.
- **Every FLUX.2 model.** Pro, Max, Klein (4B & 9B), Flex. Still selectable when you want the previous generation.
- **FLUX 3.1 Video, the default for video.** Text-to-video, image-to-video from an opening frame, and reference-to-video (`r2v`) from up to 8 images, videos, or audio files, with synchronized audio. `quality` / `fast` variants, up to 4K-class output (`uhd`).
- **FLUX 3 Video.** Used automatically for drafts, `enhance_video`, keyframe pairs and storyboards, keyframe timestamps, continuation (`v2v`), and silent clips.
- **Built for chat.** Up to 8 images in parallel per prompt. Edit attached images. Browse and reuse history.
- **Specialist prompting guides.** Official BFL guides cover focused image and FLUX 3 workflows.
- **You pay BFL directly.** No middleman, no shared quotas. Current rates: [bfl.ai/pricing](https://bfl.ai/pricing).

---

## Install

<details open>
<summary><strong>Claude — Desktop &amp; claude.ai</strong></summary>

1. Open [Settings → Connectors](https://claude.ai/settings/connectors).
2. Click **Add custom connector**.
3. Name it `FLUX`, URL `https://mcp.bfl.ai`.
4. Click **Connect**, sign in, choose the BFL organization to bill.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```bash
claude mcp add --transport http FLUX https://mcp.bfl.ai
```

A browser opens on first use for OAuth. Tokens refresh automatically.

</details>

<details>
<summary><strong>Cursor</strong></summary>

**One-click:** [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=FLUX&config=eyJ1cmwiOiJodHRwczovL21jcC5iZmwuYWkifQ==) — opens Cursor with the FLUX server pre-filled.

**Manual** — add to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "FLUX": {
      "url": "https://mcp.bfl.ai"
    }
  }
}
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex mcp add flux --url https://mcp.bfl.ai
codex mcp login flux
```

Or append to `~/.codex/config.toml`:

```toml
[mcp_servers.flux]
url = "https://mcp.bfl.ai"
```

</details>

<details>
<summary><strong>Windsurf</strong></summary>

Edit `~/.codeium/windsurf/mcp_config.json` (note Windsurf uses `serverUrl`, not `url`):

```json
{
  "mcpServers": {
    "FLUX": {
      "serverUrl": "https://mcp.bfl.ai"
    }
  }
}
```

Reload plugins from the Cascade panel. The first FLUX call opens a browser for sign-in.

</details>

<details>
<summary><strong>Other MCP clients (stdio bridge via <code>mcp-remote</code>)</strong></summary>

For clients that support stdio MCP but don't handle the OAuth flow themselves — for example **Hermes** (Nous Research) and similar tools that only accept static bearer tokens:

```json
{
  "mcpServers": {
    "FLUX": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.bfl.ai"]
    }
  }
}
```

`mcp-remote` opens a browser for OAuth, caches tokens to `~/.mcp-auth/`, and refreshes them automatically.

</details>

---

## Showcase

### Generate a batch of options in one prompt

> *"Generate 4 editorial portrait variants — varied lighting, palette, and mood."*

<p align="center">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/c3f2d4e1211258390694350b73564199b0ec1f9b-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/a4016c043d3afb049d51381b0695d52411030026-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/d3e95a7892d15aa647ea098bdf66256cc5d4de31-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/f6eaa9ed0645cdd9df0ceeaf5962477958c15be4-1440x1792.jpg" width="24%">
</p>

### Or just one — when a single hero shot is what you need

> *"A top-down aerial photograph of shallow desert salt pools, intense direct sunlight."*

<p align="center">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/0dc6f45f41c1e8d2b6606285b4c785d6cfc586e0-1920x1440.jpg" width="100%">
</p>

### Edit any image directly in chat

> *"Add a camel on the sand."*

<table>
  <tr>
    <td align="center"><strong>Before</strong></td>
    <td align="center"><strong>After</strong></td>
  </tr>
  <tr>
    <td><img src="https://cdn.sanity.io/images/2gpum2i6/production/0dc6f45f41c1e8d2b6606285b4c785d6cfc586e0-1920x1440.jpg"></td>
    <td><img src="https://cdn.sanity.io/images/2gpum2i6/production/627eb91f1da5299c96c1d591b0bbc48368c4e2f2-1920x1440.jpg"></td>
  </tr>
</table>

### Browse and reuse your full generation history

> *"Show me my recent FLUX generations."*

Every generation is saved. Tap any tile to edit, vary, or download. Variations branch off any past image in one click.

---

## Tools

Your client picks which tool to call based on your prompt — you don't need to invoke them by name.

| Tool | What it does |
| --- | --- |
| `generate_image` | Generate **1–8 images in parallel**. Covers text-to-image, edits, multi-reference composition, style transfer, masked inpainting (`mask`), and layout control (`bounding_boxes`). |
| `vto` | **Virtual try-on** — dress a person (or pet) in a garment, hat, sunglasses, shoes, bag, or any wearable from a reference image. Designed to preserve the subject's face, hair, and pose while changing the wearable. |
| `generate_video` | Generate **1–4 videos in parallel** with FLUX 3.1 Video — text-to-video, image-to-video, reference-to-video (`r2v`), or continuation of an existing video. 5–20 seconds, synchronized audio. |
| `enhance_video` | Re-render a **draft** video at full quality — the same composition, seed, and prompt plan as the draft you picked. |
| `upscale_video` | Increase the resolution of a finished clip by 1.5 to 3 times. Precise mode is the default; this works on finished clips, not only drafts. |
| `edit_video` | Edit an MP4 clip with a prompt. Sources must be at most 15.05 seconds and at least 160 pixels on each side; output follows the source within a 720p budget. |
| `generate_variations` | Produce N more images **in the same direction** as a previous generation (identified by `request_id`). Defaults to 4, max 8. |
| `get_history` | List recent generations as a **thumbnail grid** with per-tile Variations / Edit / copy / download actions. Keyset pagination, date filters. |
| `get_credits` | Return your remaining BFL credit balance. |
| `list_skills` | List the official **BFL prompting guides** — image best practices, video direction, audio and dialogue, keyframes, product ads, archival looks, API integration. |
| `get_skill` | Fetch one guide by name. Long guides return an intro plus a section index; fetch the sections the task needs. |

### Models

`generate_image` defaults to `flux31_image`. Pass `model` to pick another one:

| Model | Use it for |
| --- | --- |
| `flux31_image` *(default)* | FLUX 3.1 Image. Text-to-image, edits, multi-reference composition, masked local edits (`mask`), and object layout (`bounding_boxes`, up to 32). Supports `mode` (`quality` default \| `fast`), `grounding` (`auto` default \| `force` \| `off`), and `output_format` (`jpeg` default \| `png`). `resolution`: `1k` (default), `2k`, `4k`, `1MP`–`16MP`, `hd`/`fhd`/`qhd`/`uhd`, `match_first_image` (edits), or `auto`. `aspect_ratio`: `auto`, `match_first_image` (edits), or 15 fixed ratios. Up to 10 reference images (9 with `mask`). |
| `flux3_image` | FLUX 3 Image (previous FLUX 3 release). `resolution`: `768sq`, `1k` (default), `1.5k`, `2k`, `4k`. `aspect_ratio`: `auto` or 15 fixed ratios. Returns PNG. Up to 10 reference images. |
| `flux3_image_klein` | FLUX 3 Image Klein. Fast and cheap at FLUX 3 sizes and 10-image limit, with `seed` (0 to 4294967295), `steps` (1 to 16, 16 is the default) and `output_format` (`jpeg` or `png`). |
| `flux2_pro_preview` | FLUX.2 [pro], previous generation. Everyday work |
| `flux2_max` | FLUX.2 [max], previous generation. Hero shots, final assets |
| `flux2_klein_9b_preview` | FLUX.2 [klein] 9B, previous generation. Up to 4 input images |
| `flux2_klein_4b` | FLUX.2 [klein] 4B, previous generation. Fastest option |
| `flux2_flex` | FLUX.2 [flex], previous generation. Typography and readable text |

All image models use `aspect_ratio` and `resolution`; the MCP interface has no pixel `width` or `height` fields. `flux31_image` accepts `1k`/`2k`/`4k`, `1MP`–`16MP`, `hd`/`fhd`/`qhd`/`uhd`, `match_first_image`, and `auto` (not `768sq` or `1.5k`). FLUX.2 tops out at `2k`. Flex accepts `guidance` from 1.5 to 10 and `steps` from 1 to 50. For edits without a resolution, FLUX 3.1 and FLUX 3 choose the nearest tier for bucket-hosted references and fall back to `1k` for external URLs.

The full catalog, per-model reference-image limits, the FLUX Tools (`vto`), and FLUX 3.1 and FLUX 3 video are also exposed as the `bfl://models` MCP resource.

### Video

`generate_video` renders 24fps MP4 clips of 5–20 seconds with synchronized audio, up to 4 in parallel per call. Every request uses one of four modes:

| Mode | Input | What you get |
| --- | --- | --- |
| `t2v` | Prompt only | A clip generated from your description |
| `i2v` | Prompt + 1–10 keyframe images | One keyframe animates a still from its exact opening frame; two bridge an opening and a closing frame; 3–10 form a storyboard spread evenly across the clip (explicit `duration` required) |
| `r2v` | Prompt + 1–8 `references` | Keeps a subject, product, or look from images, borrows motion or a scene from a video, or lip-syncs to an audio file. Each reference is `{type: image \| video \| audio, media: {id} \| {url}}`. Name them in the prompt as `IMAGE_1`, `VIDEO_1`, `AUDIO_1`, numbered per type |
| `v2v` | Prompt + a source video | A continuation of the source's final seconds, audio included |

- **Prompts are prose.** The model reasons about the prompt and plans the generation before rendering. Describe the scene, the motion, and the sound. There is no seed parameter on video.
- **Models.** `generate_video` defaults to FLUX 3.1 Video (`flux31_video`). Each request can set `model` to `flux31_video` or `flux3_video`, but you normally leave it unset. FLUX 3 Video runs automatically for drafts and `enhance_video`, two or more keyframes, keyframe timestamps, `v2v`, and `generate_audio: false`.
- **Variants.** `variant` is `quality` (default) or `fast`. Use `fast` to explore, then re-run the pick at `quality`.
- **Keyframes** reference a prior result (`request_id`), an uploaded image, or a public URL. Optional per-keyframe timestamps (in seconds, ascending — set on all keyframes or none) pin exact positions in the clip; with `duration` set to `auto`, the clip runs to the last timestamp (20 seconds max).
- **Reference audio** for `r2v` can be an uploaded file or a public URL. Upload audio through `request_upload_url` with `kind: "audio"`: WAV, MP3, M4A, FLAC, or OGG, up to 20 MB and 60 seconds. Trim longer tracks first.
- **Source videos** for `v2v` are a prior `generate_video` result, an attached MP4 up to 50 MB, or a public MP4 URL.
- **Format controls.** `duration`: 5–20 seconds or `auto` (default). `aspect_ratio`: `auto` (default), `21:9`, `2:1`, `16:9`, `4:3`, `1:1`, `3:4`, or `9:16`. `resolution`: `hd` (default, 704p-class), `fhd` (1080p-class), `qhd`, or `uhd` (4K-class). `qhd` and `uhd` are FLUX 3.1 Video only. `generate_audio`: on by default; `false` makes a silent clip on FLUX 3 Video.
- **Free generations** cover `hd` and `fhd` video only. `qhd` and `uhd` renders always bill your credits.
- **Drafts** run on FLUX 3 Video. `draft: true` renders a fast low-step preview of the exact planned generation (`hd` only). Pick the winner, and `enhance_video` re-renders it at full quality from its `request_id`. To explore on FLUX 3.1 Video, use `variant: "fast"` instead.
- **Renders take minutes** — long clips up to about an hour. The tool returns immediately with a pending `request_id`; results survive closing the chat and resume automatically.

---

## Prompting skills

The server ships specialist prompting guides from [black-forest-labs/skills](https://github.com/black-forest-labs/skills) and serves them three ways, so every client gets at least one. These guides cover focused workflows; a general FLUX 3 prompting guide is not included yet:

- **Tools** — `list_skills` and `get_skill(name)`. Works everywhere, including ChatGPT.
- **Resources** — `bfl://skills/<name>` for clients with resource pickers (Claude, Cursor).
- **Prompts** — `skill_<name_with_underscores>` slash-prompts where the client supports them (e.g. `skill_flux_image_best_practices`).

Ask *"what FLUX skills do you have?"*, or just request something specialized like a product ad, Super 8 footage, dialogue direction. The generation tools point your client at the matching guide before it writes the prompt.

---

## Example prompts

Try these in your client once FLUX is connected:

```
Generate 4 editorial portrait variants — varied lighting, palette, and mood.
Use FLUX.2 [pro] at 1440×1792.
```

```
A top-down aerial photograph of shallow desert salt pools at golden hour,
intense direct sunlight, #FF6B6B and #F5E6D3 mineral deposits, FLUX.2 [max].
```

```
[attach an image]
Add a camel on the sand. Preserve the rest of the composition exactly.
```

```
Generate a movie poster with the title "MIRAGE" in 1970s grindhouse type,
high-contrast cyan and orange. Use FLUX.2 [flex].
```

```
[attach a selfie]
Try this on me — a red Nike Tech Fleece hoodie, oversized fit.
```

```
[attach an image]
Animate this into a 10-second clip — slow push-in, wind through the palms,
distant surf.
```

```
Generate 3 draft videos of a paper lantern rising over a night market,
each with a different camera move. I'll enhance the best one.
```

```
Show me my recent FLUX generations.
```

```
[click Variations on a past image]
4 more like this one, vary the lighting.
```

---

## Prompt tips

- **Front-load the subject.** Put the most important object, person, or scene first.
- **Describe lighting.** *"Soft golden hour light"* or *"overcast diffused studio light"* gives the model useful direction.
- **Use hex colors.** `#FF6B6B (coral pink)` is more precise than *"pinkish red"*.
- **Quote rendered text.** Use exact quoted strings for typography, labels, posters, and signs.
- **Avoid negative prompts.** FLUX responds to what you describe, not a list of what to avoid.
- **Iterate from results.** Use Variations for alternatives, or Edit to keep refining a generated image.

The server exposes specialist guides for focused workflows. A general FLUX 3 prompting guide is not included yet.

---

## Troubleshooting

<details>
<summary><strong>Tools don't appear after connecting</strong></summary>

- **Claude Desktop / claude.ai:** Settings → Connectors, confirm FLUX shows as **Connected**. If it failed silently, remove and re-add — make sure pop-ups aren't blocked so the OAuth window can open.
- **Claude Code:** `claude mcp list` should show the server.
- **Codex:** `codex mcp list` should show `flux`. Start a new Codex session after adding.
- Quick smoke test: ask your client *"check my BFL credits"*.

</details>

<details>
<summary><strong>Refreshing tools or reconnecting the server</strong></summary>

- **Claude.ai / Desktop:** Settings → Connectors → toggle FLUX off and on, or click **Reconnect**.
- **Claude Code:** `/mcp` shows status and reauth. Full rebuild:
  ```bash
  claude mcp remove FLUX
  claude mcp add --transport http FLUX https://mcp.bfl.ai
  ```
- **Codex:** `codex mcp login flux`. Full rebuild:
  ```bash
  codex mcp remove flux
  codex mcp add flux --url https://mcp.bfl.ai
  ```
- **mcp-remote clients:** `rm -rf ~/.mcp-auth` and restart the client to force a fresh OAuth.

</details>

<details>
<summary><strong>Authentication or billing errors</strong></summary>

- Make sure you have a BFL account at [bfl.ai](https://bfl.ai).
- Disconnect and reconnect the connector to redo OAuth.
- Check the selected organization has sufficient credits.
- Ask your client to check your BFL credits to verify the balance.

</details>

<details>
<summary><strong>A generation keeps loading</strong></summary>

Large batches, FLUX.2 [max], or complex edits take longer than smaller generations. Visual MCP clients update the image view automatically.

Video renders take minutes — long clips up to about an hour. They return a pending request immediately and resume automatically, even if you close the chat and come back later.

</details>

<details>
<summary><strong>Attached image or video editing fails</strong></summary>

Your MCP client needs permission to upload attached media to BFL. If your client blocks outbound HTTPS from its sandbox, allow `*.bfl.ai` or pass a public URL instead. Video uploads are MP4 only, up to 50 MB. Audio uploads are WAV, MP3, M4A, FLAC, or OGG, up to 20 MB.

</details>

<details>
<summary><strong>Switching the billed organization</strong></summary>

Disconnect the FLUX connector in your client and reconnect it. The OAuth flow will prompt you to select an organization again.

</details>

---

## Agent Skills (companion repo)

MCP and Agent Skills solve different problems:

|  | MCP (this repo) | [Agent Skills](https://github.com/black-forest-labs/skills) |
| --- | --- | --- |
| **What it does** | Generates, edits, varies, and browses images directly in chat | Teaches your coding agent how to write FLUX API code |
| **Best for** | Creative work inside Claude or another MCP client | Building applications that call the FLUX API |

Use both. They complement each other and the skills repo's prompting guides are served directly over MCP too (see [Prompting skills](#prompting-skills)).

---

## Links

- **Docs** — [docs.bfl.ai](https://docs.bfl.ai)
- **Pricing** — [bfl.ai/pricing](https://bfl.ai/pricing)
- **Status** — [status.bfl.ai](https://status.bfl.ai)
- **Black Forest Labs** — [bfl.ai](https://bfl.ai)

---

## License

[MIT](./LICENSE) © Black Forest Labs
