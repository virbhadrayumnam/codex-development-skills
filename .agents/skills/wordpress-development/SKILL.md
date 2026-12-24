---
name: wordpress-development
description: Develops and maintains WordPress themes, plugins, integrations and WooCommerce features using WordPress APIs and conventions. Use when changing WordPress code or diagnosing WordPress-specific behaviour.
---

# WordPress Development

Work with WordPress rather than fighting its lifecycle, APIs and extension model.

## Inspect
- Read repository instructions, theme/plugin headers, composer/package files and existing architecture.
- Identify WordPress and PHP support targets and installed dependencies.
- Determine whether the requested responsibility belongs in a theme, plugin, mu-plugin or external service.
- Inspect hooks, templates, custom post types, taxonomies, options, database tables, REST routes and WooCommerce integration points involved.
- Preserve existing customizations and the user's working tree.

## Architecture
- Keep business functionality in plugins and presentation in themes unless the project has a clear alternative convention.
- Use hooks and filters instead of editing WordPress core or third-party vendor files.
- Follow template hierarchy and template-part conventions.
- Avoid duplicate content models, settings stores or competing sources of truth.
- Use WordPress APIs for options, metadata, users, roles, media, HTTP and database access.

## Security
- Check capabilities and authorization for every privileged action.
- Use nonces for state-changing requests, while remembering that a nonce is not authorization.
- Sanitize input, validate values and escape output at the point of output.
- Use prepared database queries for dynamic values.
- Register REST routes with appropriate permission_callback logic.
- Protect file uploads and validate type, size and ownership.
- Never expose secrets or sensitive data in localized scripts or public endpoints.

## Quality
- Follow WordPress coding conventions and supported PHP syntax.
- Enqueue assets through WordPress APIs with correct dependencies and versions.
- Make code translation-ready where user-facing text is present.
- Avoid unnecessary direct SQL when APIs suffice; use schema migrations deliberately when tables are required.
- Handle activation, deactivation and uninstall separately.
- Preserve multisite and role behaviour when relevant.
- Keep admin interfaces understandable and accessible.

## WooCommerce
- Use documented WooCommerce hooks, CRUD objects and data stores.
- Avoid direct writes to order tables and assumptions about storage internals.
- Respect HPOS compatibility where relevant.
- Preserve checkout, account, cart and order lifecycle behaviour.

## Verify
- Run PHP lint and available automated tests.
- Test relevant admin and frontend flows.
- Check permissions, nonce failures, escaping and invalid input.
- Verify supported WordPress, PHP and WooCommerce versions where available.
- Do not claim compatibility without testing or documented evidence.

## Output
List files changed, hooks/APIs used, migration or compatibility notes and tests actually run.
