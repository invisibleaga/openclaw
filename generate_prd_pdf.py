#!/usr/bin/env python3
"""Generate OpenClaw PRD as PDF using reportlab."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Preformatted
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import datetime

W, H = A4
output = '/home/user/openclaw/OpenClaw_PRD.pdf'

doc = SimpleDocTemplate(output, pagesize=A4,
                        leftMargin=2*cm, rightMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)

styles = getSampleStyleSheet()
DARK = HexColor('#1a1a2e')
MID = HexColor('#555577')
LIGHT_BG = HexColor('#f0f0fa')

styles.add(ParagraphStyle('Title2', parent=styles['Title'], fontSize=36, textColor=DARK, spaceAfter=6))
styles.add(ParagraphStyle('Sub', parent=styles['Normal'], fontSize=18, textColor=MID, alignment=TA_CENTER, spaceAfter=20))
styles.add(ParagraphStyle('H1', parent=styles['Heading1'], fontSize=18, textColor=DARK, spaceBefore=20, spaceAfter=8, borderWidth=1, borderColor=DARK, borderPadding=4))
styles.add(ParagraphStyle('H2', parent=styles['Heading2'], fontSize=14, textColor=HexColor('#283050'), spaceBefore=14, spaceAfter=6))
styles.add(ParagraphStyle('H3', parent=styles['Heading3'], fontSize=12, textColor=HexColor('#3c3c64'), spaceBefore=10, spaceAfter=4))
styles.add(ParagraphStyle('Body', parent=styles['Normal'], fontSize=10, leading=14, spaceAfter=6))
styles.add(ParagraphStyle('Bullet2', parent=styles['Normal'], fontSize=10, leading=14, leftIndent=18, bulletIndent=8, spaceAfter=3))
styles.add(ParagraphStyle('Num', parent=styles['Normal'], fontSize=10, leading=14, leftIndent=22, spaceAfter=2))
styles.add(ParagraphStyle('Code2', parent=styles['Code'], fontSize=7.5, leading=9, backColor=HexColor('#f5f5f5'), leftIndent=6, rightIndent=6, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle('Meta', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER))

story = []
S = Spacer

def tbl(headers, rows, col_widths=None):
    data = [headers] + rows
    if not col_widths:
        n = len(headers)
        tw = 490
        col_widths = [tw // n] * n
        col_widths[-1] = tw - sum(col_widths[:-1])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('LEADING', (0, 0), (-1, -1), 12),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), LIGHT_BG]),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    return t

def b(bold, rest):
    return Paragraph(f'<b>{bold}</b>{rest}', styles['Body'])

# ═══════════════════ TITLE PAGE ═══════════════════
story.append(S(1, 120))
story.append(Paragraph('OpenClaw', styles['Title2']))
story.append(Paragraph('Product Requirements Document (PRD)', styles['Sub']))
story.append(S(1, 30))
meta = [['Document Version', '1.0'], ['Date', datetime.date.today().strftime('%B %d, %Y')],
        ['Status', 'Draft'], ['Classification', 'Internal'],
        ['Product', 'OpenClaw \u2014 Multi-Channel AI Agent Gateway']]
mt = Table(meta, colWidths=[150, 250])
mt.setStyle(TableStyle([('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'), ('FONTSIZE', (0,0), (-1,-1), 10),
                         ('ALIGN', (0,0), (0,-1), 'RIGHT'), ('ALIGN', (1,0), (1,-1), 'LEFT'),
                         ('LEFTPADDING', (0,0), (-1,-1), 8), ('RIGHTPADDING', (0,0), (-1,-1), 8)]))
story.append(mt)
story.append(PageBreak())

# ═══════════════════ TOC ═══════════════════
story.append(Paragraph('Table of Contents', styles['H1']))
toc = ['1. Executive Summary', '2. Problem Statement', '3. Product Vision &amp; Goals',
       '4. Target Users &amp; Personas', '5. Product Architecture Overview',
       '6. Core Feature Requirements',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.1 Multi-Channel Messaging Gateway',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.2 AI Agent Execution Engine',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.3 Tool &amp; Capability System',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.4 Session &amp; State Management',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.5 Routing &amp; Binding System',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.6 Plugin &amp; Extension Framework',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.7 Configuration Management',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.8 CLI Interface',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.9 Gateway Server',
       '&nbsp;&nbsp;&nbsp;&nbsp;6.10 Security &amp; Authentication',
       '7. Non-Functional Requirements', '8. API Specifications',
       '9. User Journeys', '10. Release Strategy', '11. Success Metrics',
       '12. Dependencies &amp; Risks', '13. Appendix']
for t in toc:
    story.append(Paragraph(t, styles['Body']))
story.append(PageBreak())

# ═══════════════════ 1. EXECUTIVE SUMMARY ═══════════════════
story.append(Paragraph('1. Executive Summary', styles['H1']))
story.append(Paragraph('OpenClaw is an open-source, self-hosted AI agent gateway that connects large language models (LLMs) to real-world messaging platforms and gives them tools to act autonomously. It serves as a universal bridge between AI providers (Anthropic Claude, OpenAI GPT, Google Gemini, AWS Bedrock, local models via Ollama, and more) and communication channels (Telegram, Discord, Slack, WhatsApp, Signal, iMessage, Microsoft Teams, Matrix, and others).', styles['Body']))
story.append(Paragraph('The product enables individuals and teams to deploy persistent, tool-using AI agents that can receive messages on any platform, execute code, browse the web, manage files, send replies, and orchestrate sub-agents \u2014 all from a single self-hosted gateway. Unlike cloud-hosted AI chat products, OpenClaw gives users full ownership of their data, sessions, and agent behavior.', styles['Body']))
story.append(Paragraph('Key differentiators: (a) true multi-channel support with a single agent identity across platforms, (b) a rich tool execution system with sandboxing, (c) a plugin architecture for adding new channels and capabilities, (d) session persistence with automatic context compaction, and (e) production-grade resilience with auth failover, model fallback chains, and per-session concurrency control.', styles['Body']))

# ═══════════════════ 2. PROBLEM STATEMENT ═══════════════════
story.append(Paragraph('2. Problem Statement', styles['H1']))
story.append(Paragraph('2.1 Current Pain Points', styles['H2']))
for bold, rest in [
    ('Fragmented AI Access: ', 'Users interact with AI through isolated web interfaces disconnected from the communication platforms they use daily. No unified way to reach an AI agent from Telegram, Discord, Slack, or WhatsApp.'),
    ('No Persistent Agent Identity: ', 'Existing products offer stateless or session-limited conversations. Users cannot deploy a persistent AI agent that remembers context across days and platforms.'),
    ('Limited Tool Use in Messaging: ', 'Most chatbot frameworks provide text-in/text-out. They lack code execution, web browsing, file management, or real-world action capabilities.'),
    ('Vendor Lock-In: ', 'Cloud-hosted products lock users into a single provider. Switching requires rebuilding integrations.'),
    ('Data Sovereignty: ', 'Organizations need conversation data, agent configs, and session histories on infrastructure they control.'),
    ('Channel Integration Complexity: ', 'Building a bot for even one messaging platform requires significant protocol-specific engineering. Supporting multiple platforms simultaneously is a major challenge.'),
]:
    story.append(b(bold, rest))

story.append(Paragraph('2.2 Opportunity', styles['H2']))
story.append(Paragraph('There is a significant gap for an open-source, self-hosted platform that unifies AI agent deployment across messaging channels. The rise of tool-using LLMs makes it possible to build agents far beyond simple chatbots. OpenClaw fills this gap with a production-ready, extensible, provider-agnostic gateway.', styles['Body']))

# ═══════════════════ 3. VISION & GOALS ═══════════════════
story.append(PageBreak())
story.append(Paragraph('3. Product Vision &amp; Goals', styles['H1']))
story.append(Paragraph('3.1 Vision Statement', styles['H2']))
story.append(Paragraph('<i>"Give every person and team a persistent, tool-using AI agent that lives on the messaging platforms they already use \u2014 powered by any LLM, running on infrastructure they own."</i>', styles['Body']))
story.append(Paragraph('3.2 Product Goals', styles['H2']))
for bold, rest in [
    ('G1 \u2014 Universal Channel Support: ', 'Support all major messaging platforms through a unified plugin interface.'),
    ('G2 \u2014 Provider-Agnostic AI: ', 'Abstract away provider differences; freely switch between Anthropic, OpenAI, Google, Bedrock, Azure, and local models.'),
    ('G3 \u2014 Rich Tool Execution: ', 'Comprehensive tool system: sandboxed bash, file ops, web browsing, image analysis, channel actions.'),
    ('G4 \u2014 Production Resilience: ', 'Auth failover, model fallback chains, session compaction, graceful error handling, per-session concurrency control.'),
    ('G5 \u2014 Extensibility: ', 'Plugin SDK for adding channels, providers, tools, and features without modifying core code.'),
    ('G6 \u2014 Self-Hosted &amp; Private: ', 'All data stays on user infrastructure. No telemetry leaves the system.'),
    ('G7 \u2014 Developer Experience: ', 'Powerful CLI, comprehensive docs, and control web UI.'),
]:
    story.append(b(bold, rest))

story.append(Paragraph('3.3 Non-Goals', styles['H2']))
for ng in ['Cloud-hosted SaaS offering', 'Training or fine-tuning AI models', 'Consumer-facing chat product', 'Replacing platform-native bots for simple commands', 'Real-time voice/video calling (experimental only)']:
    story.append(Paragraph(f'\u2022 {ng}', styles['Bullet2']))

# ═══════════════════ 4. PERSONAS ═══════════════════
story.append(PageBreak())
story.append(Paragraph('4. Target Users &amp; Personas', styles['H1']))
for title, desc, ucs in [
    ('4.1 Power User / Individual Developer',
     'Technically proficient individual wanting a personal AI assistant on preferred messaging apps. Self-hosts on VPS/Pi. Values privacy and model flexibility.',
     ['Deploys on Raspberry Pi or VPS', 'Configures for productivity (research, coding, automation)', 'Uses WhatsApp and Telegram', 'Switches between Claude and GPT per task']),
    ('4.2 Small Team / Startup',
     'Team deploying internal AI agents on Slack or Discord. Needs role-based access, multiple agent personas, and tool integration.',
     ['Shared agents for engineering, research, ops', 'Slack threads for context-specific conversations', 'Different agents with different models/permissions', 'Routing system directs messages to right agent']),
    ('4.3 DevOps / Infrastructure Engineer',
     'Engineer giving AI agent access to servers, monitoring, deployment. Needs bash, SSH, scheduled tasks.',
     ['Agents with bash tools and filesystem access', 'Cron-based automated tasks', 'OpenAI-compatible API for system integration', 'Control UI for monitoring']),
    ('4.4 Plugin Developer',
     'Developer extending OpenClaw with new channels, tools, or providers via plugin SDK.',
     ['Builds channel plugins for niche platforms', 'Creates domain-specific tools', 'Contributes to existing adapters', 'Tests via local dev workflow']),
]:
    story.append(Paragraph(title, styles['H2']))
    story.append(Paragraph(desc, styles['Body']))
    story.append(Paragraph('<b>Typical Use Cases:</b>', styles['Body']))
    for uc in ucs:
        story.append(Paragraph(f'\u2022 {uc}', styles['Bullet2']))

# ═══════════════════ 5. ARCHITECTURE ═══════════════════
story.append(PageBreak())
story.append(Paragraph('5. Product Architecture Overview', styles['H1']))
story.append(Paragraph('5.1 System Architecture', styles['H2']))
story.append(Paragraph('OpenClaw follows a gateway architecture where a central long-running process orchestrates communication between messaging channels, AI providers, and tool execution environments.', styles['Body']))

arch = """CHANNELS              GATEWAY                    AI PROVIDERS
---------             -------                    ------------
Telegram  ----+       Channel Manager            Anthropic Claude
Discord   ----+-----> Routing Engine    -------> OpenAI GPT
Slack     ----+       Agent Executor             Google Gemini
WhatsApp  ----+       Session Manager   <------- AWS Bedrock
Signal    ----+       Tool Runtime               Azure OpenAI
iMessage  ----+       Plugin Loader              Ollama (Local)
MS Teams  ----+       HTTP/WS APIs
Matrix    ----+       Cron Scheduler
Web UI    ----+       Control UI
                          |
                    TOOL RUNTIME
                    Bash Execution | File Ops | Web Browser
                    Web Search | Image Analysis | Sub-Agents"""
story.append(Preformatted(arch, styles['Code2']))

story.append(Paragraph('5.2 Core Components', styles['H2']))
for bold, rest in [
    ('Gateway Server: ', 'Central orchestrator. Channel connections, agent queues, HTTP/WS APIs, plugins, cron.'),
    ('Agent Execution Engine: ', 'LLM interaction loop: prompts, streaming, tool calls, context management, failover.'),
    ('Channel Plugins: ', 'Platform-specific adapters translating between internal format and native protocols.'),
    ('Routing Engine: ', 'Matches messages to agents via configurable bindings (channel, sender, group).'),
    ('Session Manager: ', 'JSONL persistence, compaction, concurrent access control, session key derivation.'),
    ('Tool Runtime: ', 'Sandboxed bash, file ops, Playwright browser, web search, image analysis, channel actions.'),
    ('Plugin Loader: ', 'Dynamic loading from extensions/. Manifest validation, method registration.'),
    ('Configuration: ', 'JSON config with Zod validation, hot-reload, legacy migration, hierarchical defaults.'),
    ('CLI: ', 'Commander.js-based interface for all admin and operational tasks.'),
    ('Control UI: ', 'Web dashboard for monitoring, session browsing, and configuration.'),
]:
    story.append(b(bold, rest))

story.append(Paragraph('5.3 Technology Stack', styles['H2']))
story.append(tbl(['Layer', 'Technology', 'Notes'], [
    ['Language', 'TypeScript (ESM)', 'Strict typing'],
    ['Runtime', 'Node.js 22+ / Bun', 'Bun dev, Node prod'],
    ['AI SDK', 'Pi Agent Core / Pi AI', 'Anthropic framework'],
    ['HTTP', 'Express + Hono', 'Gateway server'],
    ['CLI', 'Commander.js', 'Arg parsing'],
    ['Test', 'Vitest', '70% coverage'],
    ['Lint', 'Oxlint / Oxfmt', 'Rust-based'],
    ['Build', 'TSDown (Rolldown)', 'ESM bundling'],
    ['Pkg Mgr', 'pnpm', 'Workspace monorepo'],
    ['Browser', 'Playwright', 'computer_use tool'],
    ['Image', 'Sharp', 'Processing'],
    ['Vector DB', 'sqlite-vec', 'Memory/RAG'],
], col_widths=[80, 150, 260]))

# ═══════════════════ 6. CORE FEATURES ═══════════════════
story.append(PageBreak())
story.append(Paragraph('6. Core Feature Requirements', styles['H1']))

# 6.1
story.append(Paragraph('6.1 Multi-Channel Messaging Gateway', styles['H2']))
story.append(Paragraph('The gateway MUST support simultaneous connections to multiple messaging platforms, allowing a single agent to be reachable from any configured channel.', styles['Body']))
story.append(tbl(['ID', 'Requirement'], [
    ['FR-CH-01', 'Support Telegram via Bot API (polling and webhook modes)'],
    ['FR-CH-02', 'Support Discord via Gateway API (bot accounts)'],
    ['FR-CH-03', 'Support Slack via Bolt SDK (RTM and Events API)'],
    ['FR-CH-04', 'Support WhatsApp via Web Protocol (Baileys)'],
    ['FR-CH-05', 'Support Signal via signal-cli protocol'],
    ['FR-CH-06', 'Support iMessage via macOS daemon'],
    ['FR-CH-07', 'Support Microsoft Teams via extension plugin'],
    ['FR-CH-08', 'Support Matrix via extension plugin'],
    ['FR-CH-09', 'Each channel: text, media, replies/threads, reactions, group/DM'],
    ['FR-CH-10', 'Auto-reconnect on network failures'],
    ['FR-CH-11', 'Channel status queryable via CLI'],
    ['FR-CH-12', 'New channels addable via plugin (no core changes)'],
], col_widths=[60, 430]))

# 6.2
story.append(Paragraph('6.2 AI Agent Execution Engine', styles['H2']))
story.append(Paragraph('The core of OpenClaw. Manages the complete lifecycle: message receipt, LLM inference, tool execution, and response delivery.', styles['Body']))
story.append(Paragraph('<b>Agent Execution Loop:</b>', styles['Body']))
for i, step in enumerate([
    'Receive inbound message from channel', 'Resolve route via bindings', 'Derive session key',
    'Enqueue in session lane', 'Load session history (JSONL)', 'Resolve model and auth profile',
    'Build tool set per agent config/channel policy', 'Construct system prompt',
    'Stream request to LLM', 'Process events: text, tool calls, thinking',
    'Execute tools, feed results back', 'Repeat 9-11 until final response (agentic loop)',
    'Persist new turns', 'Deliver response via channel', 'Handle errors with failover'
], 1):
    story.append(Paragraph(f'{i}. {step}', styles['Num']))

story.append(tbl(['ID', 'Requirement'], [
    ['FR-AG-01', 'Multiple concurrent agents with own identity, model, tool policy'],
    ['FR-AG-02', 'Thinking levels: off, minimal, low, medium, high, xhigh (auto-downgrade)'],
    ['FR-AG-03', 'Streaming responses with real-time channel delivery'],
    ['FR-AG-04', 'Auto context compaction when window fills'],
    ['FR-AG-05', 'Model fallback chains on primary failure'],
    ['FR-AG-06', 'Auth profile rotation with auto-rotation on rate limits'],
    ['FR-AG-07', 'Error classification with recovery strategies'],
    ['FR-AG-08', 'Per-session execution lanes (no concurrent modification)'],
    ['FR-AG-09', 'Agent-to-agent: spawn sub-agents, message other sessions'],
    ['FR-AG-10', 'Configurable timeout per agent'],
], col_widths=[60, 430]))

# 6.3
story.append(PageBreak())
story.append(Paragraph('6.3 Tool &amp; Capability System', styles['H2']))
story.append(tbl(['Tool', 'Category', 'Description', 'Risk'], [
    ['bash/exec', 'Code Exec', 'Shell commands (sandboxed, PTY)', 'High'],
    ['read', 'File System', 'Read file contents', 'Low'],
    ['write', 'File System', 'Write/create files', 'Medium'],
    ['edit', 'File System', 'Targeted file edits', 'Medium'],
    ['message', 'Comms', 'Send to any channel', 'Medium'],
    ['sessions_spawn', 'Multi-Agent', 'Spawn sub-agent', 'Medium'],
    ['sessions_send', 'Multi-Agent', 'Message another session', 'Medium'],
    ['computer_use', 'Browser', 'Playwright browser control', 'High'],
    ['web_search', 'Internet', 'Web search', 'Low'],
    ['web_fetch', 'Internet', 'Fetch web content', 'Low'],
    ['image', 'Vision', 'Image analysis', 'Low'],
], col_widths=[80, 70, 230, 50]))

story.append(Paragraph('<b>Tool Policy Enforcement:</b>', styles['Body']))
for bold, rest in [
    ('FR-TP-01: ', 'Per-agent tool allowlists and blocklists'),
    ('FR-TP-02: ', 'Channel-level restrictions (no bash in groups)'),
    ('FR-TP-03: ', 'Approval gates for high-risk tools'),
    ('FR-TP-04: ', 'DM-specific policies'),
    ('FR-TP-05: ', 'Sandbox policies for bash execution'),
    ('FR-TP-06: ', 'Plugins can register custom tools'),
]:
    story.append(b(bold, rest))

# 6.4
story.append(Paragraph('6.4 Session &amp; State Management', styles['H2']))
for bold, rest in [
    ('FR-SE-01: ', 'Store at ~/.openclaw/sessions/{agentId}/{sessionKey}.jsonl'),
    ('FR-SE-02: ', 'Keys encode: agent, scope, channel, account, peer kind, peer ID'),
    ('FR-SE-03: ', 'DM scoping: main, per-peer, per-channel-peer, per-account-channel-peer'),
    ('FR-SE-04: ', 'Auto context compaction when window fills'),
    ('FR-SE-05: ', 'File-level locking for concurrent writes'),
    ('FR-SE-06: ', 'Session listing with previews'),
    ('FR-SE-07: ', 'Session deletion and cleanup'),
    ('FR-SE-08: ', 'Transcript repair for corrupted files'),
]:
    story.append(b(bold, rest))

# 6.5
story.append(Paragraph('6.5 Routing &amp; Binding System', styles['H2']))
for bold, rest in [
    ('FR-RT-01: ', 'Bind agents to channels'), ('FR-RT-02: ', 'Bind to peers (DMs, groups, threads)'),
    ('FR-RT-03: ', 'Bind to guilds/teams/workspaces'), ('FR-RT-04: ', 'Default agent for unmatched'),
    ('FR-RT-05: ', 'Thread inheritance'), ('FR-RT-06: ', 'Config via file and CLI'),
]:
    story.append(b(bold, rest))

# 6.6
story.append(Paragraph('6.6 Plugin &amp; Extension Framework', styles['H2']))
for bold, rest in [
    ('FR-PL-01: ', 'Self-contained packages with openclaw.plugin.json manifest'),
    ('FR-PL-02: ', 'Types: channel, feature, provider'),
    ('FR-PL-03: ', 'Dynamic loading at gateway startup'),
    ('FR-PL-04: ', 'Plugin SDK with TypeScript types'),
    ('FR-PL-05: ', 'Register RPC methods, HTTP routes, tools, hooks, config schemas'),
    ('FR-PL-06: ', 'Install via npm install --omit=dev'),
    ('FR-PL-07: ', 'No workspace:* in production deps'),
    ('FR-PL-08: ', 'Hooks for pre/post message processing'),
]:
    story.append(b(bold, rest))

# 6.7
story.append(Paragraph('6.7 Configuration Management', styles['H2']))
for bold, rest in [
    ('FR-CF-01: ', 'JSON at ~/.openclaw/config.json with Zod validation'),
    ('FR-CF-02: ', 'Hot-reload without restart'),
    ('FR-CF-03: ', 'Legacy migration'), ('FR-CF-04: ', 'Hierarchical agent defaults'),
    ('FR-CF-05: ', 'Interactive wizard'), ('FR-CF-06: ', 'CLI get/set/unset'),
    ('FR-CF-07: ', 'Schema validation before applying'),
]:
    story.append(b(bold, rest))

# 6.8
story.append(Paragraph('6.8 CLI Interface', styles['H2']))
story.append(tbl(['Command', 'Description'], [
    ['openclaw gateway run', 'Start gateway server'],
    ['openclaw agent --message', 'Send message to agent'],
    ['openclaw agents list/add/delete', 'Manage agents'],
    ['openclaw channels list/add/remove/status', 'Manage channels'],
    ['openclaw config get/set/unset', 'Configuration'],
    ['openclaw configure / onboard', 'Interactive setup'],
    ['openclaw sessions list', 'List sessions'],
    ['openclaw message send/read/edit/delete', 'Message ops'],
    ['openclaw status / doctor', 'Health and diagnostics'],
    ['openclaw daemon install/start/stop', 'OS service mgmt'],
], col_widths=[200, 290]))

# 6.9
story.append(Paragraph('6.9 Gateway Server', styles['H2']))
for bold, rest in [
    ('FR-GW-01: ', 'Daemon (systemd), launchd (macOS), or foreground'),
    ('FR-GW-02: ', 'OpenAI-compatible /v1/chat/completions + OpenResponses API'),
    ('FR-GW-03: ', 'WebSocket for control UI and mobile/web clients'),
    ('FR-GW-04: ', 'Bind: loopback, LAN, Tailnet, auto'),
    ('FR-GW-05: ', 'TLS termination'), ('FR-GW-06: ', 'mDNS + Tailscale discovery'),
    ('FR-GW-07: ', 'Cron scheduling'), ('FR-GW-08: ', 'Per-session execution lanes'),
    ('FR-GW-09: ', 'Gateway auth (API keys, bearer tokens)'),
    ('FR-GW-10: ', '60+ RPC methods for programmatic control'),
]:
    story.append(b(bold, rest))

# 6.10
story.append(Paragraph('6.10 Security &amp; Authentication', styles['H2']))
for bold, rest in [
    ('FR-SC-01: ', 'Credentials at ~/.openclaw/credentials/ with file permissions'),
    ('FR-SC-02: ', 'Multiple auth profiles per provider'),
    ('FR-SC-03: ', 'OAuth with auto refresh'), ('FR-SC-04: ', 'Gateway-level auth'),
    ('FR-SC-05: ', 'Bash sandbox policies'), ('FR-SC-06: ', 'No keys in logs/sessions'),
    ('FR-SC-07: ', 'Per-sender/group tool restrictions'),
    ('FR-SC-08: ', 'Allowlist-based routing'),
]:
    story.append(b(bold, rest))

# ═══════════════════ 7. NFRs ═══════════════════
story.append(PageBreak())
story.append(Paragraph('7. Non-Functional Requirements', styles['H1']))
story.append(tbl(['ID', 'Category', 'Requirement', 'Target'], [
    ['NFR-01', 'Perf', 'Gateway startup', '&lt; 5s'],
    ['NFR-02', 'Perf', 'Msg-to-first-token latency', '&lt; 500ms'],
    ['NFR-03', 'Perf', '50+ concurrent sessions', 'No degradation'],
    ['NFR-04', 'Reliability', 'Channel auto-reconnect', '&lt; 30s'],
    ['NFR-05', 'Reliability', 'Provider outage handling', 'Fallback chains'],
    ['NFR-06', 'Reliability', 'Session data integrity', 'Atomic writes'],
    ['NFR-07', 'Scale', '100+ channels simultaneous', 'Tested'],
    ['NFR-08', 'Maintain', 'Test coverage', '70% all metrics'],
    ['NFR-09', 'Maintain', 'Files under 500 LOC', 'Monitored'],
    ['NFR-10', 'Portable', 'Linux, macOS, Windows', 'CI-tested'],
    ['NFR-11', 'Portable', 'Node 22+ and Bun', 'Dual runtime'],
    ['NFR-12', 'Security', 'No creds in logs', 'Audited'],
    ['NFR-13', 'Extend', 'New channel via plugin', '&lt; 1 day'],
    ['NFR-14', 'Usability', 'Setup wizard', '&lt; 10 min'],
], col_widths=[50, 60, 200, 120]))

# ═══════════════════ 8. APIs ═══════════════════
story.append(Paragraph('8. API Specifications', styles['H1']))
story.append(Paragraph('8.1 OpenAI-Compatible HTTP API', styles['H2']))
for bold, rest in [
    ('POST /v1/chat/completions: ', 'Chat completion with SSE streaming. OpenAI client compatible.'),
    ('GET /v1/models: ', 'List available models and providers.'),
    ('POST /responses: ', 'OpenResponses format for tool-using AI.'),
    ('GET /health: ', 'Gateway health check.'),
]:
    story.append(b(bold, rest))
story.append(Paragraph('8.2 Gateway RPC Methods (60+)', styles['H2']))
for g in ['agent.* \u2014 Agent management', 'chat.* \u2014 Chat operations', 'channels.* \u2014 Channel management',
          'sessions.* \u2014 Session management', 'config.* \u2014 Configuration', 'health.* \u2014 Diagnostics',
          'cron.* \u2014 Job scheduling', 'models.* \u2014 Provider catalog']:
    story.append(Paragraph(f'\u2022 {g}', styles['Bullet2']))

# ═══════════════════ 9. USER JOURNEYS ═══════════════════
story.append(PageBreak())
story.append(Paragraph('9. User Journeys', styles['H1']))
story.append(Paragraph('9.1 First-Time Setup', styles['H2']))
for i, s in enumerate(['Install via npm or script', 'Run "openclaw onboard"', 'Select AI provider + API key',
                        'Select channel + credentials', 'Wizard creates agent + binding', 'Gateway starts, verifies connectivity',
                        'Test message from phone \u2014 agent responds', 'Gateway runs as daemon'], 1):
    story.append(Paragraph(f'{i}. {s}', styles['Num']))

story.append(Paragraph('9.2 Daily Interaction', styles['H2']))
for i, s in enumerate(['Open Telegram (or any channel)', 'Send natural language message', 'Gateway routes to agent',
                        'Agent responds, using tools as needed', 'Response streams to channel',
                        'Follow-ups maintain context', 'Switch channels seamlessly'], 1):
    story.append(Paragraph(f'{i}. {s}', styles['Num']))

story.append(Paragraph('9.3 Multi-Agent Deployment', styles['H2']))
for i, s in enumerate(['Create agents: "general" (Claude), "coder" (GPT-4), "ops" (Ollama)',
                        'Configure routing bindings per channel/group', 'Each agent gets own identity/model/tools',
                        'Messages route automatically', 'Agents communicate via sessions_send'], 1):
    story.append(Paragraph(f'{i}. {s}', styles['Num']))

# ═══════════════════ 10. RELEASE ═══════════════════
story.append(Paragraph('10. Release Strategy', styles['H1']))
story.append(tbl(['Channel', 'Cadence', 'npm Tag', 'Description'], [
    ['Stable', 'As needed', 'latest', 'Tagged (vYYYY.M.D). Production.'],
    ['Beta', 'Frequent', 'beta', 'Pre-release. Testing.'],
    ['Dev', 'Continuous', 'N/A', 'main branch. Git only.'],
], col_widths=[70, 70, 60, 290]))

story.append(Paragraph('<b>Distribution:</b> npm global install, installer scripts (sh/ps1), macOS .dmg app, Android APK/Play Store, iOS App Store, Docker.', styles['Body']))

# ═══════════════════ 11. METRICS ═══════════════════
story.append(Paragraph('11. Success Metrics', styles['H1']))
story.append(tbl(['Metric', 'Target', 'Measurement'], [
    ['Channels supported', '10+', 'Production-ready plugins'],
    ['AI providers', '8+', 'Integrations'],
    ['Setup time', '&lt; 10 min', 'Install to first response'],
    ['Uptime', '99.9%', 'Excl. maintenance'],
    ['Message delivery', '&gt; 99%', 'Successful delivery rate'],
    ['Context utilization', '&gt; 90%', 'With compaction'],
    ['Plugin dev time', '&lt; 1 day', 'New channel plugin'],
    ['Test coverage', '&gt; 70%', 'All metrics'],
], col_widths=[120, 100, 270]))

# ═══════════════════ 12. RISKS ═══════════════════
story.append(PageBreak())
story.append(Paragraph('12. Dependencies &amp; Risks', styles['H1']))
story.append(Paragraph('12.1 External Dependencies', styles['H2']))
for bold, rest in [
    ('AI Provider APIs: ', 'External API changes impact product. Mitigation: abstraction layer + fallback chains.'),
    ('Messaging Platform APIs: ', 'WhatsApp uses unofficial Baileys (higher risk). Mitigation: plugin isolation.'),
    ('Node.js Runtime: ', 'Pinned Node 22+; Bun as secondary.'),
]:
    story.append(b(bold, rest))

story.append(Paragraph('12.2 Risk Matrix', styles['H2']))
story.append(tbl(['Risk', 'Impact', 'Prob.', 'Mitigation'], [
    ['WhatsApp protocol breaks', 'High', 'Med', 'Baileys community; Cloud API fallback'],
    ['AI rate limiting', 'Med', 'High', 'Auth rotation + fallback + backoff'],
    ['Context overflow', 'Med', 'Med', 'Compaction + thinking downgrade'],
    ['Session corruption', 'High', 'Low', 'Atomic writes + locking + repair'],
    ['Plugin compat breaks', 'Med', 'Med', 'Versioned SDK + validation'],
    ['Tool execution vulns', 'Critical', 'Low', 'Sandbox + policy + approval gates'],
], col_widths=[120, 50, 40, 280]))

# ═══════════════════ 13. APPENDIX ═══════════════════
story.append(PageBreak())
story.append(Paragraph('13. Appendix', styles['H1']))
story.append(Paragraph('13.1 Glossary', styles['H2']))
story.append(tbl(['Term', 'Definition'], [
    ['Agent', 'Configured AI persona with own identity, model, instructions, tool policy'],
    ['Binding', 'Routing rule mapping messages to an agent'],
    ['Channel', 'Messaging platform integration'],
    ['Compaction', 'Summarizing older turns to free context space'],
    ['Gateway', 'Central server orchestrating channels, agents, tools'],
    ['Lane', 'Per-session queue serializing message processing'],
    ['Peer', 'Conversation endpoint (DM, group, thread)'],
    ['Plugin', 'Extension package for channels/providers/tools/features'],
    ['Session', 'Persistent conversation history'],
    ['Session Key', 'Unique ID: agent + channel + account + peer'],
    ['Tool', 'Agent capability (bash, files, web, messaging)'],
    ['Tool Policy', 'Rules governing tool access per context'],
    ['Thinking Level', 'LLM reasoning depth (off to xhigh)'],
], col_widths=[80, 410]))

story.append(Paragraph('13.2 Directory Structure', styles['H2']))
dir_struct = """openclaw/
  src/                     Core source code
    agents/                Agent execution engine
      pi-embedded-runner/  Main agent loop
      tools/               Tool implementations
    gateway/               Gateway server
    routing/               Message routing
    channels/              Channel abstractions
    cli/                   CLI interface
    config/                Configuration
    auto-reply/            Response delivery
    plugins/               Plugin loader
    plugin-sdk/            Plugin SDK exports
  extensions/              Channel & feature plugins (30+)
  apps/                    Native apps (iOS, Android, macOS)
  ui/                      Web UI
  docs/                    Documentation (Mintlify)
  scripts/                 Build & utility scripts"""
story.append(Preformatted(dir_struct, styles['Code2']))

# ── End ──
story.append(S(1, 40))
story.append(Paragraph('<i>--- End of Document ---</i>', ParagraphStyle('End', parent=styles['Normal'], alignment=TA_CENTER, textColor=HexColor('#999999'), fontSize=12)))
story.append(Paragraph(f'Generated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}', ParagraphStyle('GenDate', parent=styles['Normal'], alignment=TA_CENTER, fontSize=9)))

doc.build(story)
print(f'PDF saved to {output}')
