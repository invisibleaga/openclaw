#!/usr/bin/env python3
"""Generate OpenClaw PRD as a Word document."""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
import datetime

doc = Document()

# ── Styles ──────────────────────────────────────────────────────────────
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)

for level in range(1, 4):
    h = doc.styles[f'Heading {level}']
    h.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

# ── Title Page ──────────────────────────────────────────────────────────
doc.add_paragraph()
doc.add_paragraph()
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('OpenClaw')
run.bold = True
run.font.size = Pt(36)
run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('Product Requirements Document (PRD)')
run.font.size = Pt(20)
run.font.color.rgb = RGBColor(0x55, 0x55, 0x77)

doc.add_paragraph()

# Meta table
meta_data = [
    ('Document Version', '1.0'),
    ('Date', datetime.date.today().strftime('%B %d, %Y')),
    ('Status', 'Draft'),
    ('Classification', 'Internal'),
    ('Product', 'OpenClaw — Multi-Channel AI Agent Gateway'),
]
meta_table = doc.add_table(rows=len(meta_data), cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, (label, value) in enumerate(meta_data):
    meta_table.rows[i].cells[0].text = label
    meta_table.rows[i].cells[1].text = value
    for cell in meta_table.rows[i].cells:
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ── Table of Contents placeholder ───────────────────────────────────────
doc.add_heading('Table of Contents', level=1)
toc_items = [
    '1. Executive Summary',
    '2. Problem Statement',
    '3. Product Vision & Goals',
    '4. Target Users & Personas',
    '5. Product Architecture Overview',
    '6. Core Feature Requirements',
    '   6.1 Multi-Channel Messaging Gateway',
    '   6.2 AI Agent Execution Engine',
    '   6.3 Tool & Capability System',
    '   6.4 Session & State Management',
    '   6.5 Routing & Binding System',
    '   6.6 Plugin & Extension Framework',
    '   6.7 Configuration Management',
    '   6.8 CLI Interface',
    '   6.9 Gateway Server',
    '   6.10 Security & Authentication',
    '7. Non-Functional Requirements',
    '8. API Specifications',
    '9. User Journeys',
    '10. Release Strategy',
    '11. Success Metrics',
    '12. Dependencies & Risks',
    '13. Appendix',
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(0)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════
# 1. EXECUTIVE SUMMARY
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('1. Executive Summary', level=1)
doc.add_paragraph(
    'OpenClaw is an open-source, self-hosted AI agent gateway that connects large language models '
    '(LLMs) to real-world messaging platforms and gives them tools to act autonomously. It serves '
    'as a universal bridge between AI providers (Anthropic Claude, OpenAI GPT, Google Gemini, AWS '
    'Bedrock, local models via Ollama, and more) and communication channels (Telegram, Discord, '
    'Slack, WhatsApp, Signal, iMessage, Microsoft Teams, Matrix, and others).'
)
doc.add_paragraph(
    'The product enables individuals and teams to deploy persistent, tool-using AI agents that can '
    'receive messages on any platform, execute code, browse the web, manage files, send replies, '
    'and orchestrate sub-agents — all from a single self-hosted gateway. Unlike cloud-hosted AI '
    'chat products, OpenClaw gives users full ownership of their data, sessions, and agent behavior.'
)
doc.add_paragraph(
    'Key differentiators include: (a) true multi-channel support with a single agent identity across '
    'platforms, (b) a rich tool execution system with sandboxing, (c) a plugin architecture that makes '
    'it straightforward to add new channels and capabilities, (d) session persistence with automatic '
    'context compaction, and (e) production-grade resilience with auth failover, model fallback chains, '
    'and per-session concurrency control.'
)

# ════════════════════════════════════════════════════════════════════════
# 2. PROBLEM STATEMENT
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('2. Problem Statement', level=1)

doc.add_heading('2.1 Current Pain Points', level=2)
problems = [
    ('Fragmented AI Access', 'Users interact with AI through isolated web interfaces (ChatGPT, '
     'Claude.ai, etc.) that are disconnected from the communication platforms they already use daily. '
     'There is no unified way to reach an AI agent from Telegram, Discord, Slack, or WhatsApp.'),
    ('No Persistent Agent Identity', 'Existing AI chat products offer stateless or session-limited '
     'conversations. Users cannot deploy a persistent AI agent that remembers context across days and '
     'platforms, acting as a true digital assistant.'),
    ('Limited Tool Use in Messaging', 'Most chatbot frameworks provide text-in/text-out interactions. '
     'They lack the ability to execute code, browse the web, manage files, or perform real-world '
     'actions — capabilities that are essential for an agentic AI assistant.'),
    ('Vendor Lock-In', 'Cloud-hosted AI products lock users into a single provider. Switching from '
     'OpenAI to Anthropic requires rebuilding integrations. There is no abstraction layer that lets '
     'users swap models while keeping their agent behavior and session history intact.'),
    ('Data Sovereignty', 'Organizations and privacy-conscious users need their conversation data, '
     'agent configurations, and session histories to remain on infrastructure they control, not on '
     'third-party servers.'),
    ('Channel Integration Complexity', 'Building a bot for even one messaging platform requires '
     'significant protocol-specific engineering. Supporting multiple platforms simultaneously is a '
     'major engineering challenge that few teams can justify for internal tools.'),
]
for title, desc in problems:
    p = doc.add_paragraph()
    run = p.add_run(f'{title}: ')
    run.bold = True
    p.add_run(desc)

doc.add_heading('2.2 Opportunity', level=2)
doc.add_paragraph(
    'There is a significant gap in the market for an open-source, self-hosted platform that unifies '
    'AI agent deployment across messaging channels. The rise of tool-using LLMs (function calling, '
    'computer use, code execution) makes it possible to build agents that go far beyond simple chatbots. '
    'OpenClaw fills this gap by providing a production-ready gateway that is extensible, provider-agnostic, '
    'and designed for real-world agentic workflows.'
)

# ════════════════════════════════════════════════════════════════════════
# 3. PRODUCT VISION & GOALS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('3. Product Vision & Goals', level=1)

doc.add_heading('3.1 Vision Statement', level=2)
p = doc.add_paragraph()
run = p.add_run(
    '"Give every person and team a persistent, tool-using AI agent that lives on the messaging '
    'platforms they already use — powered by any LLM, running on infrastructure they own."'
)
run.italic = True

doc.add_heading('3.2 Product Goals', level=2)
goals = [
    ('G1 — Universal Channel Support', 'Support all major messaging platforms (Telegram, Discord, '
     'Slack, WhatsApp, Signal, iMessage, MS Teams, Matrix) through a unified plugin interface, '
     'enabling a single agent to be reachable on any platform simultaneously.'),
    ('G2 — Provider-Agnostic AI', 'Abstract away AI provider differences so users can freely '
     'switch between Anthropic, OpenAI, Google, AWS Bedrock, Azure, and local models without '
     'changing agent behavior or losing session history.'),
    ('G3 — Rich Tool Execution', 'Provide agents with a comprehensive tool system including code '
     'execution (sandboxed bash), file operations, web browsing, image analysis, and channel-specific '
     'actions (send messages, add reactions, manage threads).'),
    ('G4 — Production Resilience', 'Ensure the system is reliable for always-on deployment with '
     'automatic auth failover, model fallback chains, session compaction, graceful error handling, '
     'and per-session concurrency control.'),
    ('G5 — Extensibility', 'Provide a plugin SDK that makes it straightforward to add new channels, '
     'AI providers, tools, and features without modifying core code.'),
    ('G6 — Self-Hosted & Private', 'All data (conversations, configs, credentials) stays on the '
     "user's infrastructure. No telemetry or data leaves the system without explicit configuration."),
    ('G7 — Developer Experience', 'Offer a powerful CLI, comprehensive documentation, and a control '
     'web UI for managing agents, channels, and sessions.'),
]
for title, desc in goals:
    p = doc.add_paragraph()
    run = p.add_run(f'{title}: ')
    run.bold = True
    p.add_run(desc)

doc.add_heading('3.3 Non-Goals (Out of Scope)', level=2)
non_goals = [
    'Cloud-hosted SaaS offering (OpenClaw is self-hosted by design)',
    'Training or fine-tuning of AI models',
    'Building a consumer-facing chat product',
    'Replacing platform-native bots for simple keyword/command responses',
    'Real-time voice/video calling (though a voice-call extension exists as experimental)',
]
for ng in non_goals:
    doc.add_paragraph(ng, style='List Bullet')

# ════════════════════════════════════════════════════════════════════════
# 4. TARGET USERS & PERSONAS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('4. Target Users & Personas', level=1)

personas = [
    ('Power User / Individual Developer',
     'A technically proficient individual who wants a personal AI assistant accessible from their '
     'preferred messaging apps. They self-host on a home server, VPS, or cloud VM. They value '
     'privacy, customization, and the ability to use the best AI model available.',
     ['Deploys OpenClaw on a Raspberry Pi or VPS',
      'Configures agents for personal productivity (research, coding help, home automation)',
      'Uses WhatsApp and Telegram as primary interfaces',
      'Switches between Claude and GPT models based on task']),

    ('Small Team / Startup',
     'A team that wants to deploy internal AI agents accessible from their team Slack or Discord '
     'server. They need role-based access, multiple agent personas, and integration with their '
     'existing tools and workflows.',
     ['Deploys shared agents for engineering support, customer research, and ops',
      'Uses Slack threads for context-specific conversations',
      'Configures different agents with different models and tool permissions',
      'Relies on the routing system to direct messages to the right agent']),

    ('DevOps / Infrastructure Engineer',
     'An engineer who wants to give their AI agent access to servers, monitoring, and deployment '
     'tools. They need bash execution, SSH access, and the ability to run automated tasks on a schedule.',
     ['Configures agents with bash tools and specific file system access',
      'Sets up cron-based automated agent tasks',
      'Uses the OpenAI-compatible API to integrate with existing systems',
      'Monitors agent activity through the control UI']),

    ('Open-Source Contributor / Plugin Developer',
     'A developer who wants to extend OpenClaw with new channel integrations, tools, or AI providers. '
     'They use the plugin SDK to build and share extensions.',
     ['Builds a new channel plugin (e.g., for a niche messaging platform)',
      'Creates custom tools for domain-specific workflows',
      'Contributes improvements to existing channel adapters',
      'Tests plugins using the local development workflow']),
]

for name, desc, use_cases in personas:
    doc.add_heading(name, level=2)
    doc.add_paragraph(desc)
    p = doc.add_paragraph()
    run = p.add_run('Typical Use Cases:')
    run.bold = True
    for uc in use_cases:
        doc.add_paragraph(uc, style='List Bullet')

# ════════════════════════════════════════════════════════════════════════
# 5. PRODUCT ARCHITECTURE OVERVIEW
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('5. Product Architecture Overview', level=1)

doc.add_heading('5.1 System Architecture', level=2)
doc.add_paragraph(
    'OpenClaw follows a gateway architecture pattern where a central long-running process (the Gateway) '
    'orchestrates communication between messaging channels, AI providers, and tool execution environments.'
)

arch_text = """
+------------------+         +------------------------+         +------------------+
|   CHANNELS       |         |      GATEWAY           |         |  AI PROVIDERS    |
|                  |         |                        |         |                  |
| Telegram  -------+-------->|  Channel Manager       |         | Anthropic Claude |
| Discord   -------+-------->|  Routing Engine        |-------->| OpenAI GPT       |
| Slack     -------+-------->|  Agent Executor        |         | Google Gemini    |
| WhatsApp  -------+-------->|  Session Manager       |<--------| AWS Bedrock      |
| Signal    -------+-------->|  Tool Runtime          |         | Azure OpenAI     |
| iMessage  -------+-------->|  Plugin Loader         |         | Ollama (Local)   |
| MS Teams  -------+-------->|  HTTP/WS APIs          |         | Others...        |
| Matrix    -------+-------->|  Cron Scheduler        |         |                  |
| Web UI    -------+-------->|  Control UI            |         |                  |
|                  |         |                        |         |                  |
+------------------+         +------------------------+         +------------------+
                                      |
                             +--------+--------+
                             |  TOOL RUNTIME   |
                             |                 |
                             | Bash Execution  |
                             | File Operations |
                             | Web Browser     |
                             | Web Search      |
                             | Image Analysis  |
                             | Sub-Agents      |
                             +-----------------+
"""
p = doc.add_paragraph()
run = p.add_run(arch_text.strip())
run.font.name = 'Courier New'
run.font.size = Pt(7)

doc.add_heading('5.2 Component Diagram', level=2)

components = [
    ('Gateway Server', 'Central orchestrator. Manages channel connections, agent execution queues, '
     'HTTP/WebSocket APIs, plugin lifecycle, and cron jobs. Runs as a long-lived process (daemon, '
     'systemd service, or macOS menu bar app).'),
    ('Agent Execution Engine', 'Handles the LLM interaction loop: builds prompts, streams responses, '
     'processes tool calls, manages context windows, and handles errors with automatic failover.'),
    ('Channel Plugins', 'Platform-specific adapters that translate between OpenClaw\'s internal message '
     'format and each platform\'s native protocol (Telegram Bot API, Discord Gateway, Slack Bolt, '
     'WhatsApp Web Protocol via Baileys, etc.).'),
    ('Routing Engine', 'Matches incoming messages to the correct agent based on configurable bindings '
     '(channel, sender, group, team). Supports default agents, peer-specific routing, and thread '
     'inheritance.'),
    ('Session Manager', 'Persists conversation history as JSONL files. Handles session key derivation, '
     'context compaction (summarizing old messages when the context window fills), and concurrent '
     'access control.'),
    ('Tool Runtime', 'Executes tools requested by the LLM: sandboxed bash commands, file read/write/edit, '
     'web browsing (Playwright), web search, image analysis, and channel-specific actions.'),
    ('Plugin Loader', 'Dynamically loads and initializes plugins from the extensions directory. Validates '
     'manifests, registers gateway methods, and manages plugin state.'),
    ('Configuration System', 'JSON-based configuration with Zod schema validation. Supports hot-reloading '
     'on file changes, legacy migration, and hierarchical agent defaults.'),
    ('CLI', 'Command-line interface built with Commander.js. Provides commands for agent interaction, '
     'channel management, configuration, gateway control, and system diagnostics.'),
    ('Control UI', 'Web-based dashboard served by the gateway for monitoring agent activity, browsing '
     'sessions, and managing configuration.'),
]
for name, desc in components:
    p = doc.add_paragraph()
    run = p.add_run(f'{name}: ')
    run.bold = True
    p.add_run(desc)

doc.add_heading('5.3 Technology Stack', level=2)
tech_table = doc.add_table(rows=1, cols=3)
tech_table.style = 'Light Grid Accent 1'
for i, header in enumerate(['Layer', 'Technology', 'Notes']):
    tech_table.rows[0].cells[i].text = header
    for p in tech_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True

tech_rows = [
    ('Language', 'TypeScript (ESM)', 'Strict typing, no any'),
    ('Runtime', 'Node.js 22+ / Bun', 'Bun for dev/scripts, Node for production'),
    ('AI SDK', 'Pi Agent Core / Pi AI', 'Anthropic agentic framework'),
    ('HTTP Server', 'Express + Hono', 'Express for gateway, Hono for lightweight routes'),
    ('CLI Framework', 'Commander.js', 'Argument parsing, help generation'),
    ('Testing', 'Vitest', 'V8 coverage, 70% thresholds'),
    ('Linting/Format', 'Oxlint / Oxfmt', 'Rust-based, fast'),
    ('Build', 'TSDown (Rolldown)', 'ESM bundling'),
    ('Package Manager', 'pnpm', 'Workspace monorepo'),
    ('Channels', 'grammy, Baileys, @slack/bolt, etc.', 'Platform-specific SDKs'),
    ('Browser Automation', 'Playwright', 'For computer_use tool'),
    ('Image Processing', 'Sharp', 'Resize, format conversion'),
    ('Vector DB', 'sqlite-vec', 'For memory/RAG extensions'),
    ('PDF', 'pdfjs-dist', 'PDF content extraction'),
]
for layer, tech, notes in tech_rows:
    row = tech_table.add_row()
    row.cells[0].text = layer
    row.cells[1].text = tech
    row.cells[2].text = notes

# ════════════════════════════════════════════════════════════════════════
# 6. CORE FEATURE REQUIREMENTS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('6. Core Feature Requirements', level=1)

# 6.1
doc.add_heading('6.1 Multi-Channel Messaging Gateway', level=2)
doc.add_paragraph(
    'The gateway MUST support simultaneous connections to multiple messaging platforms, allowing a '
    'single agent instance to be reachable from any configured channel.'
)

doc.add_heading('6.1.1 Functional Requirements', level=3)
reqs_6_1 = [
    ('FR-CH-01', 'Support Telegram via Bot API (polling and webhook modes)'),
    ('FR-CH-02', 'Support Discord via Gateway API (bot accounts)'),
    ('FR-CH-03', 'Support Slack via Bolt SDK (RTM and Events API)'),
    ('FR-CH-04', 'Support WhatsApp via Web Protocol (Baileys, no official API required)'),
    ('FR-CH-05', 'Support Signal via signal-cli protocol'),
    ('FR-CH-06', 'Support iMessage via macOS daemon (macOS-only)'),
    ('FR-CH-07', 'Support Microsoft Teams via extension plugin'),
    ('FR-CH-08', 'Support Matrix via extension plugin'),
    ('FR-CH-09', 'Each channel MUST support: text messages, media (images/audio/video/documents), '
     'replies/threads, reactions/emoji, group/DM distinction'),
    ('FR-CH-10', 'Channel connections MUST reconnect automatically on network failures'),
    ('FR-CH-11', 'Channel status MUST be queryable via CLI (openclaw channels status)'),
    ('FR-CH-12', 'New channels MUST be addable without modifying core code (plugin interface)'),
]
req_table = doc.add_table(rows=1, cols=2)
req_table.style = 'Light Grid Accent 1'
req_table.rows[0].cells[0].text = 'ID'
req_table.rows[0].cells[1].text = 'Requirement'
for p in req_table.rows[0].cells[0].paragraphs:
    p.runs[0].bold = True
for p in req_table.rows[0].cells[1].paragraphs:
    p.runs[0].bold = True
for rid, desc in reqs_6_1:
    row = req_table.add_row()
    row.cells[0].text = rid
    row.cells[1].text = desc

doc.add_heading('6.1.2 Channel Plugin Interface', level=3)
doc.add_paragraph(
    'Each channel plugin MUST implement a standard adapter interface that provides sub-adapters for '
    'messaging (inbound), outbound delivery, threading, group management, and security. The interface is:'
)
code = """ChannelPlugin {
  id: ChannelId              // Unique channel identifier
  meta: ChannelMeta          // Display name, icon, capabilities
  setup(ctx) -> ChannelAdapter {
    messaging: ChannelMessagingAdapter    // Receive messages
    outbound: ChannelOutboundAdapter      // Send messages
    threading?: ChannelThreadingAdapter   // Thread support
    groupAdapter?: ChannelGroupAdapter    // Group management
    security?: ChannelSecurityAdapter     // Permission checks
  }
  gatewayMethods?: GatewayRequestHandler[]  // Custom RPC methods
}"""
p = doc.add_paragraph()
run = p.add_run(code)
run.font.name = 'Courier New'
run.font.size = Pt(9)

# 6.2
doc.add_heading('6.2 AI Agent Execution Engine', level=2)
doc.add_paragraph(
    'The agent execution engine is the core of OpenClaw. It manages the complete lifecycle of an '
    'AI agent interaction: from receiving a user message, through LLM inference and tool execution, '
    'to delivering the final response.'
)

doc.add_heading('6.2.1 Agent Execution Loop', level=3)
doc.add_paragraph('The execution loop MUST follow this sequence:')
steps = [
    'Receive inbound message from channel adapter',
    'Resolve route: match message to agent via bindings (channel + sender + group)',
    'Derive session key: build unique key from agent + channel + account + peer',
    'Enqueue in session lane: serialize execution within a session to prevent races',
    'Load session history from JSONL persistence store',
    'Resolve model and auth profile: select provider, model, and API credentials',
    'Build tool set: assemble available tools based on agent config and channel policies',
    'Construct system prompt: include agent identity, instructions, and context',
    'Stream request to LLM: send conversation history + tools via streaming API',
    'Process streaming events: handle text deltas, tool calls, and thinking tokens',
    'Execute tool calls: run requested tools and feed results back to LLM',
    'Repeat steps 9-11 until LLM produces final response (agentic loop)',
    'Persist new conversation turns to session file',
    'Format and deliver response via channel outbound adapter',
    'Handle errors: classify and apply failover/fallback as needed',
]
for i, step in enumerate(steps, 1):
    doc.add_paragraph(f'{i}. {step}')

doc.add_heading('6.2.2 Functional Requirements', level=3)
reqs_6_2 = [
    ('FR-AG-01', 'Support multiple concurrent agents, each with its own identity, instructions, '
     'model preference, and tool policy'),
    ('FR-AG-02', 'Support graduated thinking/reasoning levels: off, minimal, low, medium, high, xhigh. '
     'Automatically downgrade if the model does not support the requested level.'),
    ('FR-AG-03', 'Support streaming responses with real-time delivery to channels that support it'),
    ('FR-AG-04', 'Support automatic context window management: compact (summarize) older messages '
     'when the context window fills'),
    ('FR-AG-05', 'Support model fallback chains: if primary model/provider fails, automatically '
     'try secondary options'),
    ('FR-AG-06', 'Support auth profile rotation: multiple API keys per provider with automatic '
     'rotation on rate limits or auth failures'),
    ('FR-AG-07', 'Classify errors into categories (auth, billing, rate_limit, context_overflow, '
     'network) and apply appropriate recovery strategies'),
    ('FR-AG-08', 'Support per-session execution lanes to prevent concurrent modification of the '
     'same conversation'),
    ('FR-AG-09', 'Support agent-to-agent communication: agents MUST be able to spawn sub-agents '
     'and send messages to other agent sessions'),
    ('FR-AG-10', 'Support timeout configuration per agent to prevent runaway executions'),
]
req_table2 = doc.add_table(rows=1, cols=2)
req_table2.style = 'Light Grid Accent 1'
req_table2.rows[0].cells[0].text = 'ID'
req_table2.rows[0].cells[1].text = 'Requirement'
for p in req_table2.rows[0].cells[0].paragraphs:
    p.runs[0].bold = True
for p in req_table2.rows[0].cells[1].paragraphs:
    p.runs[0].bold = True
for rid, desc in reqs_6_2:
    row = req_table2.add_row()
    row.cells[0].text = rid
    row.cells[1].text = desc

# 6.3
doc.add_heading('6.3 Tool & Capability System', level=2)
doc.add_paragraph(
    'Tools are the mechanisms through which agents interact with the world beyond text generation. '
    'The tool system MUST be extensible, secure, and policy-enforced.'
)

doc.add_heading('6.3.1 Built-in Tools', level=3)
tools_table = doc.add_table(rows=1, cols=4)
tools_table.style = 'Light Grid Accent 1'
for i, h in enumerate(['Tool', 'Category', 'Description', 'Risk Level']):
    tools_table.rows[0].cells[i].text = h
    for p in tools_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True
tools_data = [
    ('bash / exec', 'Code Execution', 'Execute shell commands with optional sandboxing (PTY support)', 'High'),
    ('read', 'File System', 'Read file contents from the filesystem', 'Low'),
    ('write', 'File System', 'Write/create files on the filesystem', 'Medium'),
    ('edit', 'File System', 'Make targeted edits to existing files', 'Medium'),
    ('message', 'Communication', 'Send messages to any configured channel', 'Medium'),
    ('sessions_spawn', 'Multi-Agent', 'Spawn a sub-agent with its own session and tool policy', 'Medium'),
    ('sessions_send', 'Multi-Agent', 'Send a message to another agent session', 'Medium'),
    ('computer_use', 'Browser', 'Control a web browser via Playwright for web interaction', 'High'),
    ('web_search', 'Internet', 'Search the web and return results', 'Low'),
    ('web_fetch', 'Internet', 'Fetch and process web page content', 'Low'),
    ('image', 'Vision', 'Analyze images using vision-capable models', 'Low'),
]
for tool, cat, desc, risk in tools_data:
    row = tools_table.add_row()
    row.cells[0].text = tool
    row.cells[1].text = cat
    row.cells[2].text = desc
    row.cells[3].text = risk

doc.add_heading('6.3.2 Tool Policy Enforcement', level=3)
policy_reqs = [
    ('FR-TP-01', 'Support per-agent tool allowlists and blocklists'),
    ('FR-TP-02', 'Support channel-level tool restrictions (e.g., no bash in group chats)'),
    ('FR-TP-03', 'Support approval gates: require human confirmation before executing high-risk tools'),
    ('FR-TP-04', 'Support DM-specific policies: different tool access in DMs vs. groups'),
    ('FR-TP-05', 'Support sandbox policies for bash execution (restrict filesystem access, network)'),
    ('FR-TP-06', 'Plugins MUST be able to register custom tools via the plugin SDK'),
]
for rid, desc in policy_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.4
doc.add_heading('6.4 Session & State Management', level=2)

doc.add_heading('6.4.1 Session Persistence', level=3)
doc.add_paragraph(
    'All conversation history MUST be persisted locally in JSONL format, one file per session. '
    'Each line represents a single conversation turn (user message, assistant response, tool call, '
    'or tool result).'
)
session_reqs = [
    ('FR-SE-01', 'Store sessions at ~/.openclaw/sessions/{agentId}/{sessionKey}.jsonl'),
    ('FR-SE-02', 'Session keys MUST encode: agent, scope, channel, account, peer kind, and peer ID'),
    ('FR-SE-03', 'Support DM scoping modes: main (shared), per-peer, per-channel-peer, '
     'per-account-channel-peer'),
    ('FR-SE-04', 'Support automatic context compaction: when the context window fills, summarize '
     'older messages to free space while preserving essential context'),
    ('FR-SE-05', 'Use file-level locking to prevent concurrent writes to the same session file'),
    ('FR-SE-06', 'Support session listing with previews (first message, last message, message count)'),
    ('FR-SE-07', 'Support session deletion and cleanup'),
    ('FR-SE-08', 'Support transcript repair for corrupted JSONL files'),
]
for rid, desc in session_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.5
doc.add_heading('6.5 Routing & Binding System', level=2)
doc.add_paragraph(
    'The routing system determines which agent handles an incoming message based on configurable '
    'bindings. This enables multi-agent deployments where different agents serve different channels, '
    'groups, or users.'
)
routing_reqs = [
    ('FR-RT-01', 'Support binding agents to specific channels (e.g., agent "ops" handles Discord)'),
    ('FR-RT-02', 'Support binding agents to specific peers (DMs, groups, threads)'),
    ('FR-RT-03', 'Support binding agents to specific guilds/teams/workspaces'),
    ('FR-RT-04', 'Support a default agent that handles unmatched messages'),
    ('FR-RT-05', 'Support thread inheritance: messages in a thread MUST route to the same agent '
     'that handles the parent message'),
    ('FR-RT-06', 'Bindings MUST be configurable via config file and CLI commands'),
]
for rid, desc in routing_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.6
doc.add_heading('6.6 Plugin & Extension Framework', level=2)
doc.add_paragraph(
    'The plugin system allows third-party developers to extend OpenClaw with new channels, AI providers, '
    'tools, and features without modifying core code.'
)
plugin_reqs = [
    ('FR-PL-01', 'Plugins MUST be self-contained packages with a manifest (openclaw.plugin.json) '
     'declaring their type, capabilities, and configuration schema'),
    ('FR-PL-02', 'Support plugin types: channel, feature, provider'),
    ('FR-PL-03', 'Plugins MUST be dynamically loadable at gateway startup'),
    ('FR-PL-04', 'Provide a Plugin SDK (openclaw/plugin-sdk) with TypeScript types and utilities'),
    ('FR-PL-05', 'Plugins MUST be able to register: custom gateway RPC methods, HTTP routes, tools, '
     'hooks (pre/post message processing), and configuration schemas'),
    ('FR-PL-06', 'Plugin installation MUST work via npm install --omit=dev in the plugin directory'),
    ('FR-PL-07', 'Plugins MUST NOT require workspace:* dependencies in their production dependencies'),
    ('FR-PL-08', 'Support a hooks system for pre/post message processing, tool definition modification, '
     'and channel/provider initialization'),
]
for rid, desc in plugin_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.7
doc.add_heading('6.7 Configuration Management', level=2)
config_reqs = [
    ('FR-CF-01', 'Store configuration in ~/.openclaw/config.json with Zod schema validation'),
    ('FR-CF-02', 'Support hot-reloading: configuration changes MUST take effect without restarting '
     'the gateway (where possible)'),
    ('FR-CF-03', 'Support legacy configuration migration from previous versions'),
    ('FR-CF-04', 'Support hierarchical agent defaults: global defaults that can be overridden per-agent'),
    ('FR-CF-05', 'Provide interactive configuration wizard (openclaw configure / openclaw onboard)'),
    ('FR-CF-06', 'Support CLI-based config get/set/unset for scripted configuration'),
    ('FR-CF-07', 'Validate all configuration against schemas before applying'),
]
for rid, desc in config_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.8
doc.add_heading('6.8 CLI Interface', level=2)
doc.add_paragraph(
    'The CLI is the primary interface for managing OpenClaw installations. It MUST cover all '
    'administrative and operational tasks.'
)
cli_commands = [
    ('openclaw gateway run', 'Start the gateway server with configurable port and bind address'),
    ('openclaw agent --message "..."', 'Send a message to an agent via the gateway'),
    ('openclaw agents list/add/delete', 'Manage agent configurations'),
    ('openclaw channels list/add/remove/status', 'Manage channel connections'),
    ('openclaw config get/set/unset', 'Read and write configuration values'),
    ('openclaw configure', 'Interactive configuration wizard'),
    ('openclaw onboard', 'First-time setup wizard'),
    ('openclaw sessions list', 'List active sessions with previews'),
    ('openclaw message send/read/edit/delete', 'Direct message operations'),
    ('openclaw status', 'System health overview'),
    ('openclaw doctor', 'Diagnostic tool for troubleshooting'),
    ('openclaw daemon install/uninstall/start/stop', 'OS service management'),
]
cli_table = doc.add_table(rows=1, cols=2)
cli_table.style = 'Light Grid Accent 1'
cli_table.rows[0].cells[0].text = 'Command'
cli_table.rows[0].cells[1].text = 'Description'
for p in cli_table.rows[0].cells[0].paragraphs:
    p.runs[0].bold = True
for p in cli_table.rows[0].cells[1].paragraphs:
    p.runs[0].bold = True
for cmd, desc in cli_commands:
    row = cli_table.add_row()
    row.cells[0].text = cmd
    row.cells[1].text = desc

# 6.9
doc.add_heading('6.9 Gateway Server', level=2)
gw_reqs = [
    ('FR-GW-01', 'Run as a long-lived process supporting daemon (systemd), launchd (macOS), '
     'and foreground modes'),
    ('FR-GW-02', 'Serve HTTP APIs: OpenAI-compatible /v1/chat/completions and OpenResponses format'),
    ('FR-GW-03', 'Serve WebSocket connections for real-time control UI and mobile/web clients'),
    ('FR-GW-04', 'Support configurable bind addresses: loopback (local only), LAN, Tailnet, auto'),
    ('FR-GW-05', 'Support TLS termination'),
    ('FR-GW-06', 'Support mDNS and Tailscale discovery for zero-config local network access'),
    ('FR-GW-07', 'Support cron job scheduling for automated agent tasks'),
    ('FR-GW-08', 'Manage per-session execution lanes for concurrency control'),
    ('FR-GW-09', 'Support gateway authentication (API keys, bearer tokens)'),
    ('FR-GW-10', 'Provide 60+ RPC methods for programmatic control of all gateway features'),
]
for rid, desc in gw_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# 6.10
doc.add_heading('6.10 Security & Authentication', level=2)
sec_reqs = [
    ('FR-SC-01', 'Store all credentials locally at ~/.openclaw/credentials/ with appropriate '
     'file permissions'),
    ('FR-SC-02', 'Support multiple authentication profiles per AI provider'),
    ('FR-SC-03', 'Support OAuth token management with automatic refresh'),
    ('FR-SC-04', 'Support gateway-level authentication for HTTP/WebSocket APIs'),
    ('FR-SC-05', 'Support tool sandbox policies to restrict bash execution filesystem and network access'),
    ('FR-SC-06', 'Never log, transmit, or persist API keys or tokens in plaintext in session files'),
    ('FR-SC-07', 'Support per-sender and per-group tool restrictions to limit what untrusted '
     'users can trigger'),
    ('FR-SC-08', 'Support allowlist-based message routing to prevent unauthorized users from '
     'interacting with agents'),
]
for rid, desc in sec_reqs:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid}: ')
    run.bold = True
    p.add_run(desc)

# ════════════════════════════════════════════════════════════════════════
# 7. NON-FUNCTIONAL REQUIREMENTS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('7. Non-Functional Requirements', level=1)

nfr_table = doc.add_table(rows=1, cols=4)
nfr_table.style = 'Light Grid Accent 1'
for i, h in enumerate(['ID', 'Category', 'Requirement', 'Target']):
    nfr_table.rows[0].cells[i].text = h
    for p in nfr_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True

nfrs = [
    ('NFR-01', 'Performance', 'Gateway startup time', '< 5 seconds'),
    ('NFR-02', 'Performance', 'Message-to-first-token latency (excluding LLM latency)', '< 500ms'),
    ('NFR-03', 'Performance', 'Support 50+ concurrent sessions without degradation', 'Measured'),
    ('NFR-04', 'Reliability', 'Automatic reconnection for all channel connections', '< 30s recovery'),
    ('NFR-05', 'Reliability', 'Graceful handling of LLM provider outages via fallback chains', '0 user-visible errors'),
    ('NFR-06', 'Reliability', 'Session data integrity: no data loss on crashes', 'JSONL atomic writes'),
    ('NFR-07', 'Scalability', 'Support 100+ configured channels simultaneously', 'Tested'),
    ('NFR-08', 'Maintainability', 'Test coverage minimum', '70% lines/branches/functions'),
    ('NFR-09', 'Maintainability', 'Source files under 500 LOC guideline', 'Monitored'),
    ('NFR-10', 'Portability', 'Run on Linux, macOS, and Windows (WSL)', 'CI-tested'),
    ('NFR-11', 'Portability', 'Run on Node.js 22+ and Bun', 'Dual runtime'),
    ('NFR-12', 'Security', 'No credentials in logs or session files', 'Audited'),
    ('NFR-13', 'Extensibility', 'New channel addable via plugin without core changes', '< 1 day'),
    ('NFR-14', 'Usability', 'First-time setup via interactive wizard', '< 10 minutes'),
]
for nid, cat, req, target in nfrs:
    row = nfr_table.add_row()
    row.cells[0].text = nid
    row.cells[1].text = cat
    row.cells[2].text = req
    row.cells[3].text = target

# ════════════════════════════════════════════════════════════════════════
# 8. API SPECIFICATIONS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('8. API Specifications', level=1)

doc.add_heading('8.1 OpenAI-Compatible HTTP API', level=2)
doc.add_paragraph(
    'The gateway MUST expose an OpenAI-compatible REST API that allows existing OpenAI client '
    'libraries to interact with OpenClaw agents without code changes.'
)
api_endpoints = [
    ('POST /v1/chat/completions', 'Send a chat completion request to an agent. Supports streaming '
     'via SSE. Compatible with OpenAI client libraries.'),
    ('GET /v1/models', 'List available models and providers.'),
    ('POST /responses', 'OpenResponses-format API for tool-using AI interactions.'),
    ('GET /health', 'Gateway health check endpoint.'),
]
for endpoint, desc in api_endpoints:
    p = doc.add_paragraph()
    run = p.add_run(f'{endpoint}: ')
    run.bold = True
    run.font.name = 'Courier New'
    p.add_run(desc)

doc.add_heading('8.2 Gateway RPC Methods', level=2)
doc.add_paragraph(
    'The gateway exposes 60+ RPC methods via WebSocket for programmatic control. Key method groups:'
)
rpc_groups = [
    'agent.* — Agent management (list, create, delete, configure)',
    'chat.* — Chat operations (send message, stream response)',
    'channels.* — Channel management (list, add, remove, status, probe)',
    'sessions.* — Session management (list, read, delete, compact)',
    'config.* — Configuration read/write',
    'health.* — System health and diagnostics',
    'cron.* — Cron job management',
    'models.* — Model and provider catalog',
]
for group in rpc_groups:
    doc.add_paragraph(group, style='List Bullet')

# ════════════════════════════════════════════════════════════════════════
# 9. USER JOURNEYS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('9. User Journeys', level=1)

doc.add_heading('9.1 First-Time Setup', level=2)
setup_steps = [
    'User installs OpenClaw via npm (npm install -g openclaw) or installer script',
    'User runs "openclaw onboard" to start the interactive setup wizard',
    'Wizard prompts for AI provider selection and API key',
    'Wizard prompts for channel selection (e.g., Telegram) and credentials (bot token)',
    'Wizard creates default agent with chosen model and channel binding',
    'Wizard starts the gateway and verifies channel connectivity',
    'User sends a test message from their phone — agent responds',
    'Setup complete. Gateway runs as a daemon for persistent operation.',
]
for i, step in enumerate(setup_steps, 1):
    doc.add_paragraph(f'{i}. {step}')

doc.add_heading('9.2 Daily Agent Interaction', level=2)
daily_steps = [
    'User opens Telegram (or any configured channel) on their phone',
    'User sends a natural language message to the OpenClaw bot',
    'Gateway receives message, routes to appropriate agent',
    'Agent processes message: generates response, optionally using tools',
    'Agent streams response back to the channel',
    'User may follow up — conversation history is maintained across sessions',
    'User can switch to a different channel (e.g., Discord) and continue context',
]
for i, step in enumerate(daily_steps, 1):
    doc.add_paragraph(f'{i}. {step}')

doc.add_heading('9.3 Multi-Agent Deployment', level=2)
multi_steps = [
    'Admin creates multiple agents: "general" (Claude), "coder" (GPT-4), "ops" (local Ollama)',
    'Admin configures routing bindings: Telegram DMs -> "general", Discord #dev -> "coder", '
    'Slack #ops -> "ops"',
    'Each agent has its own identity (name, avatar, emoji), instructions, model, and tool policy',
    'Messages from Telegram are handled by the general agent',
    'Messages from Discord #dev are handled by the coder agent with full bash access',
    'Slack #ops messages are handled by the ops agent with restricted, local-only model',
    'Agents can communicate with each other via sessions_send for complex workflows',
]
for i, step in enumerate(multi_steps, 1):
    doc.add_paragraph(f'{i}. {step}')

# ════════════════════════════════════════════════════════════════════════
# 10. RELEASE STRATEGY
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('10. Release Strategy', level=1)

doc.add_heading('10.1 Release Channels', level=2)
release_table = doc.add_table(rows=1, cols=4)
release_table.style = 'Light Grid Accent 1'
for i, h in enumerate(['Channel', 'Cadence', 'npm Tag', 'Description']):
    release_table.rows[0].cells[i].text = h
    for p in release_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True
releases = [
    ('Stable', 'As needed', 'latest', 'Tagged releases (vYYYY.M.D). Fully tested, production-ready.'),
    ('Beta', 'Frequent', 'beta', 'Pre-release tags (vYYYY.M.D-beta.N). May ship without macOS app.'),
    ('Dev', 'Continuous', 'N/A', 'Moving head on main branch. Git checkout only.'),
]
for ch, cadence, tag, desc in releases:
    row = release_table.add_row()
    row.cells[0].text = ch
    row.cells[1].text = cadence
    row.cells[2].text = tag
    row.cells[3].text = desc

doc.add_heading('10.2 Distribution', level=2)
distros = [
    'npm global install (primary): npm install -g openclaw',
    'Installer scripts: install.sh (Linux/macOS), install.ps1 (Windows)',
    'macOS app: .dmg with menu bar gateway + system tray',
    'Android app: APK / Play Store',
    'iOS app: App Store',
    'Docker (for server deployments)',
]
for d in distros:
    doc.add_paragraph(d, style='List Bullet')

# ════════════════════════════════════════════════════════════════════════
# 11. SUCCESS METRICS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('11. Success Metrics', level=1)

metrics_table = doc.add_table(rows=1, cols=3)
metrics_table.style = 'Light Grid Accent 1'
for i, h in enumerate(['Metric', 'Target', 'Measurement']):
    metrics_table.rows[0].cells[i].text = h
    for p in metrics_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True
metrics = [
    ('Channels supported', '10+ (built-in + extensions)', 'Count of production-ready channel plugins'),
    ('AI providers supported', '8+', 'Count of supported provider integrations'),
    ('Setup time', '< 10 minutes', 'Time from install to first agent response'),
    ('Uptime (self-hosted)', '99.9%', 'Gateway uptime excluding planned maintenance'),
    ('Message delivery success', '> 99%', 'Messages successfully delivered to channels'),
    ('Context utilization', '> 90%', 'Percentage of context window effectively used (with compaction)'),
    ('Plugin development time', '< 1 day', 'Time for experienced dev to create a new channel plugin'),
    ('Test coverage', '> 70%', 'Lines, branches, functions, and statements'),
    ('Community extensions', 'Growing', 'Number of third-party plugins in ecosystem'),
]
for metric, target, measurement in metrics:
    row = metrics_table.add_row()
    row.cells[0].text = metric
    row.cells[1].text = target
    row.cells[2].text = measurement

# ════════════════════════════════════════════════════════════════════════
# 12. DEPENDENCIES & RISKS
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('12. Dependencies & Risks', level=1)

doc.add_heading('12.1 External Dependencies', level=2)
deps = [
    ('AI Provider APIs', 'OpenClaw depends on external AI provider APIs (Anthropic, OpenAI, Google, etc.). '
     'Changes to API formats, pricing, or rate limits directly impact the product.',
     'Mitigation: Provider abstraction layer + fallback chains'),
    ('Messaging Platform APIs', 'Channel integrations depend on platform-specific APIs and protocols. '
     'Platforms may change APIs, enforce new restrictions, or shut down access.',
     'Mitigation: Plugin architecture isolates changes; WhatsApp uses unofficial web protocol (Baileys) '
     'which carries higher risk of breakage'),
    ('Node.js Runtime', 'Core runtime dependency. Major version changes may require adaptation.',
     'Mitigation: Pinned to Node 22+; Bun as secondary runtime'),
]
for name, desc, mitigation in deps:
    doc.add_heading(name, level=3)
    doc.add_paragraph(desc)
    p = doc.add_paragraph()
    run = p.add_run(mitigation)
    run.italic = True

doc.add_heading('12.2 Risks', level=2)
risks_table = doc.add_table(rows=1, cols=4)
risks_table.style = 'Light Grid Accent 1'
for i, h in enumerate(['Risk', 'Impact', 'Probability', 'Mitigation']):
    risks_table.rows[0].cells[i].text = h
    for p in risks_table.rows[0].cells[i].paragraphs:
        p.runs[0].bold = True
risks = [
    ('WhatsApp web protocol breaks', 'High', 'Medium',
     'Baileys community maintains patches; consider official WhatsApp Cloud API as fallback'),
    ('AI provider rate limiting', 'Medium', 'High',
     'Auth profile rotation + model fallback chains + configurable rate limit backoff'),
    ('Context window overflow', 'Medium', 'Medium',
     'Automatic session compaction + thinking level downgrade'),
    ('Session data corruption', 'High', 'Low',
     'Atomic JSONL writes + file locking + transcript repair'),
    ('Plugin compatibility breaks', 'Medium', 'Medium',
     'Versioned plugin SDK + manifest schema validation'),
    ('Security vulnerabilities in tool execution', 'Critical', 'Low',
     'Sandbox policies + tool policy enforcement + approval gates'),
]
for risk, impact, prob, mit in risks:
    row = risks_table.add_row()
    row.cells[0].text = risk
    row.cells[1].text = impact
    row.cells[2].text = prob
    row.cells[3].text = mit

# ════════════════════════════════════════════════════════════════════════
# 13. APPENDIX
# ════════════════════════════════════════════════════════════════════════
doc.add_heading('13. Appendix', level=1)

doc.add_heading('13.1 Glossary', level=2)
glossary_table = doc.add_table(rows=1, cols=2)
glossary_table.style = 'Light Grid Accent 1'
glossary_table.rows[0].cells[0].text = 'Term'
glossary_table.rows[0].cells[1].text = 'Definition'
for p in glossary_table.rows[0].cells[0].paragraphs:
    p.runs[0].bold = True
for p in glossary_table.rows[0].cells[1].paragraphs:
    p.runs[0].bold = True
glossary = [
    ('Agent', 'A configured AI persona with its own identity, model, instructions, and tool policy'),
    ('Binding', 'A routing rule that maps incoming messages (by channel, peer, group) to a specific agent'),
    ('Channel', 'A messaging platform integration (Telegram, Discord, Slack, etc.)'),
    ('Compaction', 'The process of summarizing older conversation turns to free context window space'),
    ('Gateway', 'The central long-running server that orchestrates channels, agents, and tools'),
    ('Lane', 'A per-session execution queue that serializes message processing'),
    ('Peer', 'A conversation endpoint (DM contact, group chat, channel, thread)'),
    ('Plugin', 'An extension package that adds channels, providers, tools, or features'),
    ('Session', 'A persistent conversation history between a user/group and an agent'),
    ('Session Key', 'A unique identifier encoding agent + channel + account + peer for session lookup'),
    ('Tool', 'A capability the agent can invoke (bash, file ops, web, messaging, etc.)'),
    ('Tool Policy', 'Rules governing which tools an agent can use in which contexts'),
    ('Thinking Level', 'The reasoning depth requested from the LLM (off to xhigh)'),
]
for term, defn in glossary:
    row = glossary_table.add_row()
    row.cells[0].text = term
    row.cells[1].text = defn

doc.add_heading('13.2 Configuration Schema (Key Sections)', level=2)
config_schema = """{
  "agents": {
    "defaults": {
      "model": "string",           // Default model (e.g., "claude-sonnet-4-5-20250929")
      "provider": "string",        // Default provider (e.g., "anthropic")
      "timeoutSeconds": "number",  // Execution timeout
      "fallbacks": [               // Fallback model chain
        { "provider": "string", "model": "string" }
      ]
    },
    "list": [                      // Isolated agent configurations
      {
        "id": "string",
        "name": "string",
        "emoji": "string",
        "instructions": "string",
        "model": "string",
        "provider": "string",
        "tools": { "allow": [], "block": [] }
      }
    ]
  },
  "bindings": [                    // Routing rules
    {
      "agentId": "string",
      "channel": "string",
      "peer": "string",
      "guild": "string"
    }
  ],
  "gateway": {
    "bind": "loopback | lan | tailnet | auto",
    "port": "number",
    "auth": { /* authentication config */ }
  },
  "channels": {
    "telegram": { "botToken": "string", /* ... */ },
    "discord": { "token": "string", /* ... */ },
    "slack": { "botToken": "string", /* ... */ }
  },
  "hooks": { /* pre/post processing hooks */ },
  "cron": { /* scheduled jobs */ },
  "plugins": { /* plugin configuration */ }
}"""
p = doc.add_paragraph()
run = p.add_run(config_schema)
run.font.name = 'Courier New'
run.font.size = Pt(8)

doc.add_heading('13.3 Directory Structure', level=2)
dir_structure = """openclaw/
├── src/                    # Core source code
│   ├── agents/             # Agent execution engine
│   │   ├── pi-embedded-runner/  # Main agent loop
│   │   ├── tools/          # Tool implementations
│   │   ├── model-selection.ts
│   │   ├── model-fallback.ts
│   │   ├── pi-tools.ts     # Tool building
│   │   └── openclaw-tools.ts
│   ├── gateway/            # Gateway server
│   │   ├── server.impl.ts  # Startup & init
│   │   ├── server-chat.ts  # Chat processing
│   │   ├── server-channels.ts
│   │   ├── server-methods.ts
│   │   └── server-lanes.ts # Concurrency
│   ├── routing/            # Message routing
│   │   ├── resolve-route.ts
│   │   ├── bindings.ts
│   │   └── session-key.ts
│   ├── channels/           # Channel abstractions
│   ├── cli/                # CLI interface
│   ├── config/             # Configuration
│   ├── auto-reply/         # Response delivery
│   ├── media/              # Media pipeline
│   ├── plugins/            # Plugin loader
│   └── plugin-sdk/         # Plugin SDK exports
├── extensions/             # Channel & feature plugins (30+)
│   ├── discord/
│   ├── telegram/
│   ├── slack/
│   ├── msteams/
│   ├── matrix/
│   └── ...
├── apps/                   # Native applications
│   ├── ios/
│   ├── android/
│   └── macos/
├── ui/                     # Web UI
├── docs/                   # Documentation (Mintlify)
├── scripts/                # Build & utility scripts
├── skills/                 # Built-in agent skills
└── packages/               # Workspace packages"""
p = doc.add_paragraph()
run = p.add_run(dir_structure)
run.font.name = 'Courier New'
run.font.size = Pt(8)

# ── Footer ──────────────────────────────────────────────────────────────
doc.add_page_break()
footer = doc.add_paragraph()
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer.add_run('--- End of Document ---')
run.italic = True
run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run(f'Generated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}')

# ── Save ────────────────────────────────────────────────────────────────
output_path = '/home/user/openclaw/OpenClaw_PRD.docx'
doc.save(output_path)
print(f'PRD saved to {output_path}')
