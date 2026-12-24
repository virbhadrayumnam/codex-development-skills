---
name: modern-web-development
description: Builds and improves modern web experiences using semantic HTML, CSS, JavaScript and browser platform capabilities. Use for frontend implementation, responsive layouts, accessibility, browser compatibility and web performance.
---

# Modern Web Development

Build resilient web interfaces using the platform and the project's established stack. Do not introduce a framework merely because it is familiar.

## 1. Inspect
- Read project instructions, package manifests, build configuration, source and existing tests.
- Identify supported browsers, rendering model, routing, styling approach and component conventions.
- Reuse current dependencies and design tokens where sound.

## 2. Semantic structure
- Use landmarks, headings, lists, buttons, links, forms and tables according to their meaning.
- Use links for navigation and buttons for actions.
- Associate controls with labels and descriptions.
- Give informative images meaningful alternative text and decorative images empty alt text.
- Keep DOM structure valid and understandable.

## 3. CSS and layout
- Prefer Grid for two-dimensional layouts, Flexbox for one-dimensional alignment and normal flow for content.
- Use custom properties for shared tokens.
- Use logical properties, intrinsic sizing and fluid functions such as clamp() when useful.
- Consider container queries for components responding to available space.
- Choose breakpoints where content requires them, not by device-brand presets.
- Preserve visible focus styles and avoid brittle selector specificity.

## 4. JavaScript
- Use project-supported modern language features and module conventions.
- Prefer native HTML and browser APIs for simple interactions.
- Keep modules focused and state local where possible.
- Implement loading, success, empty and error states for asynchronous interactions.
- Use progressive enhancement so essential content is not needlessly dependent on scripts.
- Avoid unsafe insertion of untrusted strings into the DOM.

## 5. Accessibility
- Target the applicable accessibility standard; WCAG 2.2 AA is a common baseline when no stricter requirement is specified.
- Use native semantics before ARIA.
- Support keyboard operation, logical focus order and clear focus indicators.
- Provide accessible names, form instructions and useful error messages.
- Do not communicate meaning by colour or motion alone.
- Respect prefers-reduced-motion and support zoom and reflow.
- Treat automated scans as evidence, not proof of accessibility.

## 6. Performance
- Measure representative pages before optimizing.
- Consider LCP, INP and CLS using current Web Vitals guidance.
- Serve responsive, compressed images and reserve their layout space.
- Do not lazy-load the likely LCP image; defer non-critical media appropriately.
- Limit font families, weights, third-party scripts and unused JavaScript.
- Report the tool and conditions for any performance score.

## 7. Security and SEO
- Treat user and remote input as untrusted.
- Validate on the server, encode output for its context and sanitize rich HTML with trusted libraries.
- Do not expose secrets in client bundles.
- Use accurate titles, descriptions, canonical URLs and structured data only when applicable.
- Check current official guidance for version-sensitive APIs and browser support.

## 8. Verify
- Inspect narrow, medium and wide layouts with realistic content.
- Exercise keyboard flows, forms, navigation and dialogs.
- Run relevant lint, tests and builds.
- Check console errors and failed requests when browser tools are available.
- Disclose what was tested, only inspected or not checked.

## Output
Summarize changes, compatibility decisions, checks performed and remaining limitations.
