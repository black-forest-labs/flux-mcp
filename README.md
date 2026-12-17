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
  Make and edit images and videos in FLUX Studio from any MCP client.
</p>

<p align="center">
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.black-forest-labs%2Fflux-mcp"><img alt="MCP Registry" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fio.github.black-forest-labs%252Fflux-mcp%2Fversions%2Flatest&query=%24.server.version&label=MCP%20Registry&logo=modelcontextprotocol&color=b9b5d0"></a>
  <a href="./LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-07130e.svg"></a>
  <a href="https://docs.bfl.ai/api_integration/mcp_integration"><img alt="Docs" src="https://img.shields.io/badge/Docs-docs.bfl.ai-07130e"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#sign-in-and-credits">Sign in</a> ·
  <a href="#showcase">Showcase</a> ·
  <a href="#tools">Tools</a> ·
  <a href="#example-prompts">Examples</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

<p align="center">
  <video src="https://github.com/black-forest-labs/flux-mcp/raw/main/assets/demo.mp4" controls width="100%"></video>
</p>

---

The **FLUX MCP server** brings [FLUX Studio](https://flux.bfl.ai/studio) to any client that speaks the [Model Context Protocol](https://modelcontextprotocol.io). Make images and video clips from a prompt, edit them with references, run Studio tools such as try-on and video upscale, and search your Library. Teams on FLUX Platform can also manage projects, members and API keys from the same connection.

- **Hosted and remote.** Connect to `https://mcp.bfl.ai`. Sign in on [flux.bfl.ai](https://flux.bfl.ai), pick an organization and the access to grant. No API key.
- **Every Studio model.** Image and video models, with their settings and prices, come from `studio_models_list`.
- **Studio tools.** Deblur, expand, remove object, try-on, video edit and video upscale.
- **Your Library.** Every output is saved to your Studio Library, marked as made via MCP. Search it by what an image shows and reuse any file as a reference.
- **Studio credits.** Runs spend your organization's Studio credits. See [plans](https://flux.bfl.ai/studio/plans).
- **FLUX Platform and FLUX Agent.** Their tools appear when your account has access.

---

## Install

<details open>
<summary><strong>Claude Desktop and claude.ai</strong></summary>

1. Open [Settings > Connectors](https://claude.ai/settings/connectors).
2. Click **Add custom connector**.
3. Name it `FLUX`, URL `https://mcp.bfl.ai`.
4. Click **Connect**. Sign in on flux.bfl.ai, pick the organization and the access to grant.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```bash
claude mcp add --transport http FLUX https://mcp.bfl.ai
```

A browser opens on first use to sign in. Tokens refresh automatically.

</details>

<details>
<summary><strong>Cursor</strong></summary>

**One click:** [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=FLUX&config=eyJ1cmwiOiJodHRwczovL21jcC5iZmwuYWkifQ==). It opens Cursor with the FLUX server filled in.

**Manual:** add to `.cursor/mcp.json`:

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

Edit `~/.codeium/windsurf/mcp_config.json`. Windsurf uses `serverUrl`, not `url`:

```json
{
  "mcpServers": {
    "FLUX": {
      "serverUrl": "https://mcp.bfl.ai"
    }
  }
}
```

Reload plugins from the Cascade panel. The first FLUX call opens a browser to sign in.

</details>

<details>
<summary><strong>Other MCP clients (stdio bridge via <code>mcp-remote</code>)</strong></summary>

Use this for clients that run stdio MCP servers but can't sign in to a remote server themselves, for example **Hermes** (Nous Research) and tools that only accept static bearer tokens:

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

`mcp-remote` opens a browser to sign in, caches tokens in `~/.mcp-auth/`, and refreshes them automatically.

</details>

---

## Sign in and credits

1. Your client opens [flux.bfl.ai](https://flux.bfl.ai). Sign in with your BFL account.
2. Pick the organization the connection works in.
3. Pick the access to grant: **Studio** (make and manage your Library, spends Studio credits), **Platform** (projects, members, API keys, usage) or **Agent** (FLUX Agent sessions). You only see the access your account has.
4. Click **Allow**. The tools for that access appear in your client.

Studio runs, Studio tools and FLUX Agent generations spend the organization's Studio credits. Ask your client to check your Studio credits to see the balance.

Each sign-in is one connection. See and revoke them on flux.bfl.ai in **Settings > Connected apps**.

**Connected before?** The next tool call asks you to sign in once more. If the sign-in page says the connection is from the old FLUX MCP, remove the FLUX connector in your client and add `https://mcp.bfl.ai` again.

---

## Showcase

### Generate a batch of options in one prompt

> *"Generate 4 editorial portrait variants, with varied lighting, palette and mood."*

<p align="center">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/c3f2d4e1211258390694350b73564199b0ec1f9b-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/a4016c043d3afb049d51381b0695d52411030026-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/d3e95a7892d15aa647ea098bdf66256cc5d4de31-1440x1792.jpg" width="24%">
  <img src="https://cdn.sanity.io/images/2gpum2i6/production/f6eaa9ed0645cdd9df0ceeaf5962477958c15be4-1440x1792.jpg" width="24%">
</p>

### Or just one, when a single hero shot is what you need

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

### Find and reuse anything in your Library

> *"Find my images of the desert salt pools."*

Every output is saved to your Studio Library. Search it by what an image shows, then use any file as a reference for the next run.

---

## Tools

Your client picks the tool from your prompt. You don't need to call tools by name.

Studio tools are on for everyone. Platform and FLUX Agent tools appear when your account has access and you granted that access at sign-in.

### Studio

| Tool | What it does |
| --- | --- |
| `studio_models_list` | Lists the image and video models, the files and settings each takes, and its price per output. |
| `studio_runs_create` | Makes images or video clips from a prompt and optional Library files: references, a start image, keyframes or sound. Also makes variations of an earlier run. Spends Studio credits. |
| `studio_runs_list` | Lists your Studio runs, newest first. Filter by prompt text, model, board or origin. |
| `studio_runs_get` | Gets a run that is still rendering, such as a video. Can wait up to `waitSeconds` for it to finish. |
| `studio_runs_retry` | Tries the failed outputs of a run again. Spends Studio credits. |
| `studio_credits_get` | Returns the Studio credits left in your organization. |
| `studio_tools_list` | Lists the Studio tools (deblur, expand, remove object, try-on, video edit, video upscale) with their inputs, limits and prices. |
| `studio_tools_run` | Runs a Studio tool on Library files. Spends Studio credits. |
| `studio_assets_search` | Finds images, clips and sounds in your Library by what they show. |
| `studio_assets_get` | Gets one Library file with a signed link, the run that made it and its board. |
| `studio_assets_rename` | Renames a file you uploaded. |
| `studio_assets_delete` | Removes a file you made from the Library. |
| `studio_references_check` | Checks Library files against a model's limits before a run, and says how to fix each file that doesn't fit. |
| `studio_assets_fit` | Makes a smaller copy of an image that fits a model's limits. The Library keeps the original. |
| `studio_uploads_list` | Lists the files you uploaded. |
| `studio_uploads_start` | Starts an upload of a local file. Your client sends the file to the returned URL. |
| `studio_uploads_complete` | Finishes an upload and adds the file to your Library. Returns the asset id to use as an input. |
| `studio_boards_list` | Lists your Studio boards, most recently active first. |

Images come back finished. Videos render in the background: clients that show the FLUX run viewer update by themselves, other clients call `studio_runs_get` until the run is done.

### FLUX Platform

Appears when your account has FLUX Platform access and you granted **Platform** at sign-in.

| Area | Tools |
| --- | --- |
| Organizations | `platform_organizations_list` |
| Projects | `platform_projects_list`, `platform_projects_create`, `platform_projects_rename`, `platform_projects_delete`, `platform_projects_leave`, `platform_projects_credits` |
| Project members | `platform_project_members_list`, `platform_project_members_set_role`, `platform_project_members_remove` |
| Project invitations | `platform_project_invitations_list`, `platform_project_invitations_send`, `platform_project_invitations_resend`, `platform_project_invitations_revoke` |
| Organization members | `platform_members_list`, `platform_members_projects`, `platform_members_set_role`, `platform_members_remove` |
| Organization invitations | `platform_invitations_send`, `platform_invitations_resend`, `platform_invitations_revoke` |
| API keys | `platform_api_keys_list`, `platform_api_keys_revoke` |
| Usage and activity | `platform_usage_get`, `platform_activity_log_list`, `platform_activity_log_facets` |
| Licensing | `platform_licensing_models_list`, `platform_licensing_subscriptions_list`, `platform_licensing_usage_get`, `platform_licensing_builder_get` |
| Pipelines and fine-tuning | `platform_pipelines_list`, `platform_pipelines_get`, `platform_fine_tuning_get` |

Create new API keys on flux.bfl.ai. The MCP lists and revokes them.

### FLUX Agent

Appears when your account has FLUX Agent access and you granted **Agent** at sign-in. The FLUX Agent plans and makes images and videos in your Studio. Its generations spend Studio credits.

| Area | Tools |
| --- | --- |
| Messages and turns | `agent_messages_send`, `agent_messages_send_queued`, `agent_turns_get`, `agent_turns_respond`, `agent_turns_stop`, `agent_turns_spend_rule_set`, `agent_turns_rate` |
| Sessions | `agent_sessions_list`, `agent_sessions_get`, `agent_sessions_create`, `agent_sessions_rename`, `agent_sessions_delete`, `agent_sessions_move`, `agent_sessions_fork`, `agent_sessions_share`, `agent_sessions_export` |
| Projects | `agent_projects_list`, `agent_projects_get`, `agent_projects_create`, `agent_projects_update`, `agent_projects_delete` |
| Templates | `agent_templates_list`, `agent_templates_get`, `agent_templates_use` |
| Brand kits | `agent_brand_kit_get`, `agent_brand_kit_save`, `agent_brand_kit_delete`, `agent_brand_kit_import` |
| Skills | `agent_skills_list`, `agent_skills_get`, `agent_skills_create`, `agent_skills_import`, `agent_skills_update`, `agent_skills_toggle`, `agent_skills_delete` |
| Memory and knowledge | `agent_memory_list`, `agent_memory_save`, `agent_memory_forget`, `agent_knowledge_list`, `agent_knowledge_node_update`, `agent_knowledge_node_delete`, `agent_knowledge_fact_update`, `agent_knowledge_fact_delete`, `agent_graph_query` |
| Lessons and ratings | `agent_lessons_list`, `agent_lessons_decide`, `agent_outputs_rate` |
| Documents | `agent_documents_list`, `agent_documents_read` |

A turn takes from about a minute to 7 minutes. Your client calls `agent_turns_get` until it is done.

---

## Example prompts

Try these once FLUX is connected:

```
Generate 4 editorial portrait variants, with varied lighting, palette and mood.
```

```
A top-down aerial photograph of shallow desert salt pools at golden hour,
intense direct sunlight, #FF6B6B and #F5E6D3 mineral deposits.
```

```
[attach an image]
Add a camel on the sand. Keep the rest of the composition exactly.
```

```
Generate a movie poster with the title "MIRAGE" in 1970s grindhouse type,
high-contrast cyan and orange.
```

```
[attach a selfie and a photo of a hoodie]
Try this hoodie on me.
```

```
[attach an image]
Animate this into a 10-second clip: slow push-in, wind through the palms,
distant surf.
```

```
Upscale my last video to 1080p.
```

```
Find my images of the desert salt pools and make 4 more like the best one.
```

```
How many Studio credits do I have left?
```

With Platform access:

```
List my API projects and the credits each one spent this month.
```

---

## Prompt tips

- **Front-load the subject.** Put the most important object, person or scene first.
- **Describe lighting.** *"Soft golden hour light"* or *"overcast diffused studio light"* gives the model useful direction.
- **Use hex colors.** `#FF6B6B (coral pink)` is more precise than *"pinkish red"*.
- **Quote rendered text.** Use exact quoted strings for typography, labels, posters and signs.
- **Avoid negative prompts.** FLUX responds to what you describe, not a list of what to avoid.
- **Iterate from results.** Ask for variations of a result you like, or keep editing it.

---

## Troubleshooting

<details>
<summary><strong>Tools don't appear after connecting</strong></summary>

- **Claude Desktop and claude.ai:** in Settings > Connectors, check that FLUX shows as **Connected**. If it failed, remove it and add it again. Allow pop-ups so the sign-in window can open.
- **Claude Code:** `claude mcp list` should show the server.
- **Codex:** `codex mcp list` should show `flux`. Start a new Codex session after adding it.
- Platform or FLUX Agent tools are missing: your account needs that access, and you need to grant it at sign-in. Sign in again to change the access.
- Quick check: ask your client *"check my Studio credits"*.

</details>

<details>
<summary><strong>Asked to sign in again after an update</strong></summary>

Connections from the old FLUX MCP sign in once more on the next tool call. If the sign-in page says the connection is from the old FLUX MCP, remove the FLUX connector in your client and add `https://mcp.bfl.ai` again.

</details>

<details>
<summary><strong>Refreshing tools or reconnecting the server</strong></summary>

- **Claude Desktop and claude.ai:** Settings > Connectors, toggle FLUX off and on, or click **Reconnect**.
- **Claude Code:** `/mcp` shows the status and lets you sign in again. Full rebuild:
  ```bash
  claude mcp remove FLUX
  claude mcp add --transport http FLUX https://mcp.bfl.ai
  ```
- **Codex:** `codex mcp login flux`. Full rebuild:
  ```bash
  codex mcp remove flux
  codex mcp add flux --url https://mcp.bfl.ai
  ```
- **mcp-remote clients:** `rm -rf ~/.mcp-auth` and restart the client to sign in again.

</details>

<details>
<summary><strong>Sign-in or credit errors</strong></summary>

- Make sure you can sign in on [flux.bfl.ai](https://flux.bfl.ai).
- Disconnect and reconnect the connector to sign in again.
- Check that the organization you picked has Studio credits left. See [plans](https://flux.bfl.ai/studio/plans).

</details>

<details>
<summary><strong>A video keeps loading</strong></summary>

Video renders take minutes. They continue if you close the chat. Clients with the FLUX run viewer update by themselves. In other clients, ask to check the run again.

</details>

<details>
<summary><strong>Attached files fail to upload</strong></summary>

Your client uploads attached files to BFL before a run. If your client blocks outbound HTTPS from its sandbox, allow `*.bfl.ai`. Video and sound uploads need the media consent, accepted once in Studio.

</details>

<details>
<summary><strong>Switching the organization</strong></summary>

Disconnect the FLUX connector in your client and connect it again. The sign-in page asks you to pick an organization again.

</details>

---

## Agent Skills (companion repo)

MCP and Agent Skills solve different problems:

|  | MCP (this repo) | [Agent Skills](https://github.com/black-forest-labs/skills) |
| --- | --- | --- |
| **What it does** | Makes and edits images and videos in FLUX Studio from chat | Teaches your coding agent how to write FLUX API code |
| **Best for** | Creative work inside Claude or another MCP client | Building applications that call the FLUX API |

Use both. They complement each other.

---

## Links

- **Docs:** [docs.bfl.ai](https://docs.bfl.ai)
- **FLUX Studio:** [flux.bfl.ai/studio](https://flux.bfl.ai/studio)
- **Studio plans:** [flux.bfl.ai/studio/plans](https://flux.bfl.ai/studio/plans)
- **Status:** [status.bfl.ai](https://status.bfl.ai)
- **Black Forest Labs:** [bfl.ai](https://bfl.ai)

---

## License

[MIT](./LICENSE) © Black Forest Labs
