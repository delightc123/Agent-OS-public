---
title: "Atomic Design implementation"
description: "Refactor a selected component into reusable units while preserving presentation and behavior."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Atomic Design implementation

Scope the requested component and read the project's design system and atomic component conventions. Propose the files to create or reuse and explain where state, effects, and business logic will remain.

- Keep layout, styling, accessibility, requests, and user interactions stable.
- Extract coherent atoms, molecules, or organisms only where a boundary improves maintainability.
- Keep state with its owning feature, preserving server and client boundaries and type-safe interfaces.
- Compare the existing and refactored UI and verify the relevant interactions, loading states, errors, and responsive behavior.
