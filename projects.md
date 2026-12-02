---
layout: default
title: Projects
permalink: /projects.html
excerpt: "Denson Smith's projects in healthcare, art conservation, property research, and AI retrieval tools."
footer_description: "AI workflows that help people find evidence, learn together, and make better decisions."
---

<style>
  @media (max-width: 768px) {
    .nav-wrapper { flex-direction: column; gap: 0.5rem; }
    .nav-links { justify-content: center; flex-wrap: wrap; gap: 0.5rem; }
    .nav-links a { padding: 0.5rem; }
  }
</style>

# Projects

My current projects use AI to help people find evidence, learn the material, and make decisions together. I'm based in Pueblo, Colorado; the work can bring together people in different places. The <a href="https://agent-chief-of-staff-network.denson.chatgpt.site/">Agent Chief of Staff Network</a> describes how people direct their own agents around shared evidence.

## Current work

<div class="grid">
  <div class="card">
    <h3>ChatGPT Health</h3>
    <p>I connected my provider's patient portal and selected Apple Health data so my agent could help organize available records and prepare questions for a visit. I review the work and decide what to share with my healthcare professionals.</p>
    <p>Health care insurance plan choice is one application. To choose my own plan, I helped the agent navigate Medicare and insurer websites and sign in where needed. When two plans tied on overall stars, my insurance and customer-service experience led me to ask about member satisfaction. The evidence it organized changed my choice. That result depended on my questions and access assistance as well as the agent's research.</p>
    <p>Shared, source-linked <a href="https://acebilustat-lymphedema-research.denson.chatgpt.site/">lymphedema</a> and <a href="https://spinal-stenosis-research.denson.chatgpt.site/">spinal stenosis</a> guides give people and their agents a common research resource that experts can review.</p>
    <p>A Pueblo caregiver class and an employee Benefits Decision Guide are proposed next steps.</p>
    <div>
      <span class="card-tag">OpenAI</span>
      <span class="card-tag">Care preparation</span>
      <span class="card-tag">Shared research</span>
    </div>
    <p style="margin-top: 1.5rem;"><a href="https://human-team-chatgpt-health.denson.chatgpt.site/" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem;">Explore the Health case study &rarr;</a></p>
    <p><a href="https://pueblo-medicare-2027-review-n26.denson.chatgpt.site/">Explore health care insurance plan choice &rarr;</a></p>
  </div>
  <div class="card">
    <h3>Aspen Acres: Property Research After a Fire</h3>
    <p>A geospatial research prototype lets agents investigate properties in the Aspen Acres fire area. Starting with a parcel on a map, an agent can trace government records, follow leads to other sources, and organize the evidence for people to check.</p>
    <p>Real estate judgment shapes the questions: does a permit apply to the parcel or to the wider subdivision? People determine what the records establish and what needs a call or site visit. A more general tool for Pueblo real estate teams is future work.</p>
    <div>
      <span class="card-tag">Geospatial research</span>
      <span class="card-tag">Public records</span>
      <span class="card-tag">Evidence review</span>
    </div>
    <p style="margin-top: 1.5rem;"><a href="https://agent-chief-of-staff-network.denson.chatgpt.site/#section-5" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem;">Read the public Aspen Acres example &rarr;</a></p>
  </div>
  <div class="card">
    <h3>Art Curation: The Art of Preserving</h3>
    <p>A searchable field guide brings together documented conservation cases so owners, artists, and specialists can compare repair, restoration, stabilization, and preservation. The project can involve people across the country and, as others join, around the world.</p>
    <p>In one Monet case, repairing torn canvas and removing a later varnish were separate decisions. The next teaching step is to use an agent to explore cases until a learner can explain the trade-offs in their own words and apply that judgment to unfamiliar work.</p>
    <div>
      <span class="card-tag">Art curation</span>
      <span class="card-tag">Conservation</span>
      <span class="card-tag">Learning with AI</span>
    </div>
    <p style="margin-top: 1.5rem;"><a href="https://conservation-field-guide-denson.denson.chatgpt.site/" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem;">Explore The Art of Preserving &rarr;</a></p>
  </div>
</div>

## Retrieval and developer tools

<div class="grid">
  <div class="card">
    <h3>Hypergraph Code Explorer (HCE)</h3>
    <p>A tool that transforms codebases into interactive, queryable maps. HCE uses tree-sitter to parse code into a hypergraph — where a single edge groups multiple related entities (caller, callee, argument types, return type) as one relationship, rather than decomposing them into pairwise connections that lose information.</p>
    <p>Supports 9 languages. Provides MCP tools so AI agents like Claude can explore codebase structure in milliseconds without consuming LLM tokens for parsing. Captures seven relationship types: CALLS, IMPORTS, DEFINES, INHERITS, SIGNATURE, RAISES, and DECORATES.</p>
    <p>The research behind HCE showed that combining structural traversal with text search finds things neither approach finds alone — with the effect scaling dramatically on larger codebases.</p>
    <div>
      <span class="card-tag">Python</span>
      <span class="card-tag">Hypergraphs</span>
      <span class="card-tag">AST Analysis</span>
      <span class="card-tag">MCP Tools</span>
      <span class="card-tag">tree-sitter</span>
    </div>
    <p style="margin-top: 1.5rem;">
      <a href="https://github.com/denson/hypergraph_code_explorer" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem;">View on GitHub →</a>
      <a href="/blog/structured-data-as-llm-tools/" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem; margin-left: 0.5rem;">Read the Article →</a>
    </p>
  </div>
  <div class="card">
    <h3>Ariadne Thread</h3>
    <p>An open source document extraction and retrieval pipeline that saves AI agents 100–200x in token costs. Converts 20+ document formats into clean Markdown, chunks intelligently, embeds for semantic search, and stores everything in Postgres with pgvector.</p>
    <p>Deploy once on Railway (free tier works), connect Claude Code with one CLI command, and your agents get six tools for document ingestion, search, and retrieval. Any MCP-compatible agent system — Open Brain, OpenClaw, Cursor — connects the same way.</p>
    <p>Basic extraction is free via MarkItDown. The full pipeline costs pennies per document. The expensive model never touches raw documents.</p>
    <div>
      <span class="card-tag">Python</span>
      <span class="card-tag">Document Pipeline</span>
      <span class="card-tag">pgvector</span>
      <span class="card-tag">MCP Tools</span>
      <span class="card-tag">Semantic Search</span>
      <span class="card-tag">MarkItDown</span>
    </div>
    <p style="margin-top: 1.5rem;">
      <a href="https://github.com/denson/ariadne-thread" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem;">View on GitHub →</a>
      <a href="/blog/ariadne-thread-document-pipeline/" class="btn btn-secondary" style="padding: 0.5rem 1rem; font-size: 0.95rem; margin-left: 0.5rem;">Read the Article →</a>
    </p>
  </div>
</div>

Find more of my technical work on [GitHub](https://github.com/denson).
