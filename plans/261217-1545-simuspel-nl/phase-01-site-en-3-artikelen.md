---
phase: 1-2
title: "Generator, magazine-layout en 3 boerderij-artikelen"
status: completed
priority: P1
effort: "0.5d"
dependencies: []
completed: 2026-12-17
smoke_test: "PASS — python3 build.py → 8 pagina's + sitemap; artikelen 792/602/444 woorden, elk 5 spellen (h3) met bron-URL, 1 CTA-knop naar https://spelletjeshihi.com/, browser-artikel 9× nofollow op Poki-links; screenshots desktop 1280px + mobiel 390px gecontroleerd"
---

## Overview
Statische generator in Python, licht magazine-ontwerp dat duidelijk afwijkt van mainseru-id.pages.dev, en drie artikelen over boerderijgames.

## Acceptance Criteria
- [x] 3 artikelen, elk 5 echte spellen met bron-URL
- [x] CTA onder elk artikel naar spelletjeshihi.com
- [x] Poki-links nofollow
- [x] Mobiel leesbaar (390px)
