# AI work log

## 2026-11-21 — Blueprint v1
- Read GARNET.zip static source tree, routing, models, settings, key views, requirements, README.
- Created versioned project development documents without modifying application source.
- Runtime tests, dependency installation, browser checks, penetration tests and performance benchmarking **not performed**.

## 2026-11-21 — Prerequisite evidence

- GNT-000: inventoried both supplied GDCS ZIPs and checked archive integrity. No live environment file, database, or key/export file appeared in their inventories. The historical archive and upstream Git history were unavailable. Track historical exposure verification in GNT-005, and rotate credentials if exposure is confirmed. Keep deploy secrets in host environment variables or an untracked local environment file. Share source-only packages and inspect their inventory before sending.
- GNT-001: on local Django 5.2.6/SQLite, the complete ZIP passed system checks, migrations through 0016, and production-mode collectstatic. The dry-run migration check reports five existing model-state differences. Chromium returned HTTP 200 for 48 baseline and 60 populated visual-audit combinations across FA/EN with zero measured document overflow.
- GNT-003: inspected computed styles, templates, and Chromium captures at 320, 390, 768, 1020, 1024, and 1440 px. P1 findings include white navigation on light backgrounds, near-10px CTA type, undersized touch controls, hard-coded directions, and 2.17:1 newsletter icon contrast. About and project grid redesign remain outside Phase 2. Local fixtures represent media and CMS content.

## 2026-11-21 — GNT-008 · Phase 2

- Adopted the approved monochrome palette and a shared typography, spacing, container, control and motion scale. Existing SiteTheme custom colors stay supported. Legacy decoration settings are retained for rollback and are inactive in the shared UI.
- Implemented a borderless glass header, bilingual keyboard navigation, visible focus, accessible shared controls, and basic responsive footer and newsletter contrast corrections.
- Verified Home, Projects, Project Detail, Blog and Article with Chromium and local fixture content in FA/EN at 320, 390, 768, 1024 and 1440px. All 50 combinations returned HTTP 200 with no measured horizontal document overflow. Keyboard skip link, menu/submenu, Escape/focus restoration, menu routes, CTA sizing, nested button text color and absence of button shadow were checked.
- The sampled default header contrast was at least 8.88:1 on forced black/white backgrounds, including before/after scroll on mobile and desktop. The default newsletter icon contrast is 18.42:1. Before/after captures were made with local fixtures.
- Both languages passed client-side consultation validation and test submission. Newsletter registration and duplicate handling passed, with one row per test email. Django system checks, collectstatic, Python AST, JavaScript syntax, SiteTheme override checks and git diff --check passed.
- No migration was added. The migration dry-run still reports the five baseline field differences recorded under GNT-001. Production media and live custom colors were unavailable for verification. Dedicated footer work is GNT-009.

## 2026-11-21 — GNT-009 · Shared header and footer refinement

- Made the shared header a full-width borderless glass strip. It uses dark glass over the home and project Heroes before scroll, light glass on other pages, and the configured logo variants. Desktop shows inline navigation and language switching. The existing mobile menu remains available at narrower widths.
- Rebuilt the dark footer around the reference layout with brand, purchase, quick links, company information, contact, newsletter and configured social links. Kept the existing purchase flow through the shared request form and omitted the WhatsApp/consultation CTA. Brand and contact values come from SiteSettings.
- Verified 50 Chromium combinations across home, project list, project detail, blog list and article at 320, 390, 768, 1024 and 1440px in FA and EN. Checked no horizontal overflow, shared grid alignment, menu/focus and footer links. Minimum measured header contrast was 7.94:1 on the local bright/dark test. Verified purchase and newsletter submissions and persisted rows in both languages. Captured desktop and mobile views with fixture content.
- Django system checks, collectstatic, GDCS and Git whitespace checks passed. Production settings, logo files and CSS overrides were unavailable locally. No migration is required for this change.

## 2026-11-21 — GNT-010 · Header, home, project and footer corrections

- Use the same light glass header over all pages. Scrolling increases glass opacity by three percentage points while slightly reducing the configured tint. Existing dark header tints are mixed into a light base. The desktop and mobile menus align with their respective triggers, stay inside the viewport, and reset on dismissal or layout change. The language switch moved to the footer.
- Use a 10px control radius and remove decorative borders from home cards and actions without removing keyboard focus indicators. Project actions fit their label and use a direction-aware arrow. Project status keeps only the value, with the generic label and legacy decorative dots removed.
- Render the footer wordmark in white using the logo alpha channel. Increase the social SVGs to 28px and give newsletter submission a dedicated contrast-safe button.
- Verified 70 local Chromium page/language/viewport combinations and pointer, touch and keyboard navigation. Also verified menus in a short viewport and during desktop/mobile resizing. Tested against sample legacy theme color overrides and fixture media. Minimum measured header contrast was 5.79:1, and newsletter control contrast was 14.16:1. Purchase and newsletter submissions and their saved rows were verified in both languages.
- Django system checks, collectstatic, JS syntax and GDCS checks passed. Production branding assets and separately configured custom CSS were unavailable. No schema migration.

## 2026-11-21 — GNT-011 · Transparent header, mobile menu and component alignment

- Keep the header transparent at the top. Scrolling reveals one full-width tinted glass overlay. The content wrapper stays transparent. Replace old wrapper/action selectors that could retain the opaque center or a decorative dot from site custom CSS.
- Use a native details/summary disclosure for the mobile menu. JavaScript enhances dismissal, focus restoration and nested menus. Keep desktop dropdown navigation and existing form routes.
- Use 12px button radii. Size project actions to their text and icon with 10px horizontal padding. Keep the entire project card clickable.
- Align the white wordmark to the inline start of the footer grid. Compensate for transparent padding in same-origin logo assets without changing their files.
- Verified 70 local Chromium page combinations, 12 touch scenarios in FA/EN with JavaScript enabled or disabled, desktop keyboard navigation, and both form submissions. Under fixture CSS simulating the old white wrapper and dot, the scrolled strip measured the same pixel value across six horizontal samples. The transparent padded logo reached the grid boundary at the sampled desktop sizes. Minimum tested nav contrast over black was 4.92:1.
- Django check, collectstatic, JS syntax, GDCS and Git whitespace checks passed. These tests use local fixture settings and media. No schema migration.

## 2026-11-21 — GNT-012 · Brand alignment and home project widths

- Put the logo on the left and purchase controls on the right in both languages. Keep navigation in the current language direction, preserve the glass strip and anchor the mobile menu on the right.
- Align the visible footer wordmark above the tagline, on the right in Persian. Calculate the horizontal alpha padding in the template and cache the result. Set the homepage card widths in both carousel modes, including the existing swipeable responsive fallback. Cards measured 232px at 390px and 290px at 1440px.
- Add editable bilingual heading and button labels and independent footer purchase colors through the existing admin. Migration `0017` adds six fields with the previous public labels as defaults. Migration dry-run still reports the five unrelated baseline field differences recorded under GNT-001.
- Chromium passed 90 page/language/viewport combinations and 14 carousel-off combinations. Touch menu operation, desktop keyboard navigation and focus, footer wordmark alignment with and without JavaScript, and purchase and newsletter submissions were verified in both languages. Admin form saves and browser-rendered settings were checked with fixture content and colors. Production assets and settings remain unverified.
- Django system checks, production-mode collectstatic, JavaScript syntax, GDCS and Git whitespace checks passed. Migration from 0016 applied on the local fixture database.

## 2026-11-22 — GNT-013 · Homepage presentation and compact footer

- Render a viewport-height, centered hero followed immediately by About. Use one theme color at the seam. Read video, poster, hero text and links from the existing Hero section. Keep the poster in reduced-motion and failure states.
- Show an editable all-projects label with a directional arrow. Use square default corners and a separate radius control for homepage previews. Keep the carousel and static fallback.
- Hide the Journal link from desktop and mobile headers by default through SiteSettings. Keep editable menu order and labels, submenus, and existing Journal entry points outside the header.
- Compact the four footer groups and keep both forms, social links, and the language switch. In FA fixture tests the footer measured 667px instead of 1108px at 390px and 408px instead of 507px at 1440px.
- Verified 110 Chromium page, language and viewport combinations, including short landscape. Checked touch and keyboard navigation, video playback and reduced motion, eight browser combinations with actual admin changes, and purchase and newsletter submissions in both languages. Checked matching seam pixels in the default palette. Captured before and after images with shared fixtures.
- Migration `0018` adds five settings fields and was applied and reversed on disposable SQLite fixtures. Django checks, collectstatic, JS syntax, GDCS and Git whitespace checks passed. The five unrelated model-state differences recorded under GNT-001 remain present. Production media, theme and database were outside verification.

## 2026-11-22 — GNT-014 · Transparent controls, compact footer and blog retirement

- Use a clear, outlined header purchase CTA and a plain all-projects text link. Retire old filled-background theme overrides for these controls. Make the homepage hero labels smaller while preserving 44px targets. Remove carousel arrow buttons while retaining mouse drag, touch, trackpad and keyboard navigation.
- Remove the footer description and reduce the space above the wordmark. Keep the four groups in native disclosures. Their default compact state grows only when a visitor opens a group. On the same FA fixtures the footer measured 222px instead of 667px at 390px wide and 292px instead of 408px at 1440px.
- Remove Journal links, routes, views, model, templates, sitemap entries and CMS controls. Legacy local blog links are filtered in navigation and the menu editor. Django returns 404 for old blog pages and covers. Migration 0019 moves the old table outside the application model registry and preserves existing rows. Reverse migration restored the same article content in SQLite.
- Verified 72 Chromium page, language and viewport combinations, including short desktop and landscape phone layouts. Default footer was less than half the viewport height in these fixtures. Verified native mobile disclosure with and without JavaScript, resized footer state, carousel drag and keyboard, consultation and newsletter persistence in both languages, sitemap and old routes, admin views and fresh migration. Production was outside this verification.

## 2026-11-23 — GNT-015 · Project portfolio and standalone About

- Match the supplied reference compositions with a photo-led project index and a split detail page with real project facts, optional construction progress, gallery and related projects. Keep current project URLs, status anchors, catalogue links, purchase availability and the shared header and footer.
- Add a bilingual About page with story, philosophy, principles, quote and portfolio CTA. Connect the homepage button, legacy internal menu links and the footer. Include the route in the sitemap.
- Expose page copy, section visibility and media in Site Sections, project story and progress in Projects, principles in Philosophy Features, labels in Site Texts and the scoped palette in SiteTheme. Use supplied concept WebPs for page illustration fallbacks. Project images remain from CMS records. Migration 0020 adds optional project fields, bilingual labels and initial sections while preserving existing records.
- Verified 100 page, language and viewport combinations in Chromium, including a project without photos or purchase, a zero value for progress and short landscape. Verified the gallery with touch, keyboard and focus restoration, project/status navigation, both forms and the persisted records in both languages. Saved actual admin form edits for titles, labels, colors, progress, principles and an uploaded image, and verified them in Chromium. A fresh SQLite migration and 0020 rollback and reapply passed. Django check, collectstatic, JavaScript syntax and Git whitespace passed. Screenshots use local test content.

## 2026-11-23 — GNT-016 · Project search, catalogue visibility and responsive refinements

- Add a shared header search icon and a compact server-rendered search form on Projects. Match active project name, code and location in both languages, with normalized Persian and Arabic characters and digits. Keep status groups, an editable bilingual hint, and a reset action.
- Add per-project catalogue action visibility. The PDF stays attached when the action is hidden. Existing catalogues default to visible after migration 0021.
- Refine editorial headings, spacing, gallery sizing and mobile breakpoints. Place progress percentage, a native progress bar and current stage together. Remove the public history-back and back-to-top controls and square the footer purchase button.
- Chromium passed 120 page, language and viewport combinations from 320px through 1920px, with separate search checks with and without JavaScript and eight long-text checks. Verified catalogue toggles and search labels through real Django admin saves, zero/unknown/100% progress, purchase and newsletter persistence, Django checks, production-mode collectstatic and migration 0021 apply/revert/reapply in SQLite.

## 2026-11-23 — GNT-017 · Single project search results grid

- Render one set of matching project cards while a query is active. A genuine zero-match search shows one message. The reset and standard status navigation restore the default portfolio view.
- Verified 64 Chromium result combinations covering completed-only, ongoing-only, mixed and zero results in FA/EN at four widths, with and without JavaScript. Verified search form submission, reset and result navigation in all 16 browser contexts. Django checks and production-mode collectstatic passed.

## 2026-11-23 — GNT-018 · Request dialog design and field feedback

- Align the shared request dialog with the dark homepage, using square controls, a neutral submit action and translucent backdrop. Compact the responsive field and option layout and keep the form scrollable on short screens.
- Bind error feedback to the corresponding controls and preserve input on server validation. Keep editable bilingual copy and active theme keys, with configurable field border, placeholder and close-icon colors.
- Verified 64 Chromium route, language and viewport combinations, including 320px widths and landscape. Verified keyboard focus trap and restoration, backdrop and Escape dismissal, a resized 228px viewport, client feedback, server errors and persisted request and newsletter submissions. Verified actual admin writes and browser-rendered colors and long labels at eight viewport and language combinations. Django checks, collectstatic, JavaScript syntax and Git whitespace passed.

## 2026-11-23 — GNT-019 · Request dialog frame and template styles

- Include scoped dialog styles in the shared template. Keep the dialog above the page with a compact charcoal panel, a thin visible frame and an opaque neutral base beneath the editable panel color.
- Reproduced the unstyled GNT-018 dialog with the actual GNT-017 stylesheet. Chromium passed 60 checks across Home and Project Detail in FA/EN at five viewport sizes in normal production mode, with older shared CSS, and with local CSS blocked. Captured eight before and after images at mobile and desktop sizes.
- Verified keyboard focus, touch controls, validation and two stored requests. Verified Django admin changes to the panel border and submit color, including the opaque fallback when given a transparent panel color. Django checks and production-mode collectstatic passed.

## 2026-11-23 — GNT-020 · Light glass request dialog

- Use a translucent off-white panel, scoped backdrop blur and an outlined, transparent submit action. Provide a solid fallback for reduced transparency and browsers without backdrop blur.
- Expose independent panel, field, action, state and layout settings in the existing SiteTheme admin section. Retain existing overrides and bilingual copy controls. Reuse the JSON settings field without schema changes.
- Chromium passed 60 checks on Home and Project Detail in FA/EN at five viewport sizes with normal, stale or blocked local CSS. Verified keyboard and touch interaction, validation, two persisted requests and eight before/after captures. A real admin save and reset covered colors, numeric limits, zero blur and bilingual copy. Verified custom styles and reduced transparency in six additional browser configurations. Django checks and production collectstatic passed. The migration dry-run output matched the GNT-019 baseline.

## 2026-11-23 — GNT-021 · Localized request phones and neutral form palette

- Share the accepted phone pattern between Django and the browser. Accept Latin, Persian and Arabic-Indic digits with optional separators and supported Iranian prefixes. Store normalized local numbers and keep invalid input intact.
- Use off-white glass, a neutral page veil and a transparent action. Replace control boxes with underlines and preserve keyboard focus. Keep retired form colors in SiteTheme for rollback and offer independent active settings.
- Reproduced the Persian-digit rejection and the orange button and dark boxes using GNT-020 and legacy fixture settings. Chromium passed 60 page, language, viewport and CSS combinations. Verified three browser submissions, 32 direct validation cases and four CSRF-protected POSTs without browser validation. Verified saved phone numbers, admin save and reset, eight before/after captures, Django checks, production static collection and JavaScript syntax. Migration dry-run output matched GNT-020.

## 2026-11-24 — GNT-022 · Project portfolio and gallery

- Use the supplied Gar.zip as the baseline. Simplify the portfolio opening to its title and label, move search and status links into a compact toolbar, and remove the About callout. Keep status anchors and compact the project cards.
- Share an editable charcoal and ivory palette across the portfolio and project details. Place the story and gallery side by side on desktop and reduce the height of related project cards on mobile. Restore the two existing About fallback images missing from the supplied archive.
- Replace the gallery viewer with a native dialog supporting touch, mouse dragging, keyboard, captions and focus restoration. Expand images inline without JavaScript or native dialog support.
- Chromium verified FA/EN at 320, 390, 768, 1024 and 1440px, including search, related cards, request modal and empty gallery scenarios. Separate gallery checks covered touch, dragging, arrows, keyboard and no-dialog fallback. Verified ten real admin color saves and computed styles on both project pages and About. Django checks, static collection and JavaScript syntax passed.

## 2026-11-24 — GNT-023 · Minimal project photo viewer

- Size the charcoal viewer to the uncropped photo and use a single overlaid close control. Preserve captions and the position indicator in a compact bar under the photo.
- Keep touch swipes, desktop dragging, keyboard navigation and inline enlargement. Add single-tap navigation at the photo edges and describe the controls for assistive technology.
- Chromium passed 12 bilingual modal configurations with portrait and landscape images, including a short landscape viewport. Checked the one-button layout, long captions, gestures, focus restoration, and expansion with JavaScript disabled or native dialog support unavailable. Django checks, production static collection and JavaScript syntax passed.

## 2026-11-24 — GNT-024 · Gallery arrows and related projects

- Add translucent navigation arrows on the left and right edges of the full-size photo. Visible discs use 44px touch targets and RTL-aware labels and navigation. Keep swipes, mouse dragging and the single-photo layout.
- Use a charcoal default background for related projects. SiteTheme can set its background and foreground independently through the existing color controls.
- Chromium passed 12 bilingual viewport configurations, gesture and keyboard navigation, the single-photo case and both inline fallbacks. Verified actual admin saves and rendered custom colors scoped to related projects. Django checks, production static collection and JavaScript syntax passed.

## 2026-11-24 — GNT-025 · Searchable CMS appearance and copy

- Hide retired controls and page sections in the admin, keep stored legacy data, and remove six unreferenced public/admin template or static files. Remove unused homepage context work. Resolve the project submenu by its internal destination and read the editable bilingual labels.
- Add a permission-aware appearance and content directory, searchable field groups, and an editable bilingual interface copy registry. Use the same values for the browser and Django request feedback. Add migration 0022 to store overrides without rewriting existing copy.
- Wire saved colors to the header, newsletter, sections of About, gallery, portfolio search and progress. Repair priority between default CSS and component settings.
- Django checks and production-mode static collection passed. Migration 0022 applied, reverted and reapplied on a fixture. Verified 26 real color saves, bilingual copy and reset, legacy override preservation and permission-restricted admin links. Chromium verified both languages across five widths and the admin filter. Submitted purchase and newsletter forms in both languages and verified persisted records and the localized server error.

## 2026-12-07 — GNT-026 · About V2 layout

- Redesign the About route using the existing site shell, charcoal and ivory palette, responsive editorial grids and stored bilingual content. Use a photo only when one is uploaded. Repair the About route when the supplied source lacks the old fallback images.
- Add bilingual leadership and capability records, editable headings and color controls through migration 0023. New entries start inactive. Optional sections appear when their heading and at least one entry are active.
- Chromium passed 20 FA/EN viewport checks at 320, 390, 768, 1024 and 1440 pixels covering missing and uploaded photos, CMS publication and colors, the shared request modal and project navigation. Django checks, production static collection and applying, reverting and reapplying migration 0023 passed on fixture data.

## 2026-12-07 — GNT-027 · Projects index and About photography

- Start the project index with search and status navigation. Retain the localized document title and an accessible H1. Use the same editable footer background and base text variables across the index, both status sections and the footer.
- Add a photographic About opening with original conceptual architecture and optimized mobile and desktop images. Keep CMS uploads as the higher-priority source. Follow the hero with the brand story and refine the responsive editorial sections.
- Chromium verified Projects and About in 12 bilingual viewport cases, including landscape mobile and keyboard and native anchor navigation. Verified real admin footer and search overrides and existing About uploads. Django checks and production static collection passed.

## 2026-12-07 — GNT-028 · Split About opening

- Restore a side-by-side opening with the photo at the left in Persian and the right in English. Stack the photo under the copy on mobile. Use the existing responsive images and CMS-uploaded image.
- Verified twenty Chromium layout and image cases across both languages, both sides of the responsive breakpoint and short landscape. The story link and Projects listing passed. Django checks and production static collection passed.

## 2026-12-19 — GNT-029 · Project progress gallery and About CMS

- The submitted GAR.zip contained GNT-025. Reapplied the verified GNT-026, GNT-027 and GNT-028 delivery patches to preserve the published layouts and About media. Prepared a patch for each baseline.
- Apply the themed foreground to project facts. Remove displayed project codes from detail pages while retaining existing project data and code search.
- Add an explicit progress category, separate gallery and localized heading. Previous photo categories stay in the main gallery. Progress photos are excluded from the implicit project cover. Both galleries have independent controls, gestures and CSS fallback.
- Link directly to bilingual About sections and principle cards from the CMS directory. Use the footer background and base text for leadership, capabilities and the Garnet statement, including saved footer overrides.
- Passed Django checks, collectstatic, JavaScript syntax, migration 0024 forward/reverse/forward, admin form saves and permissions, and Chromium in ten responsive FA/EN cases. Verified two independent galleries, single-photo controls, no-JavaScript expansion, computed contrast, actual CMS copy and theme changes, project search and opening/closing the purchase form. Verification used synthetic local data.

## 2026-12-19 — GNT-030 · Technical SEO and editable metadata

- Audited all 12 live sitemap pages, home tracking URL, www, English session behavior, search noindex, and the indexing header on a sample project photo. Prepared a separate Persian audit and content plan.
- Generate query-free canonicals and align Open Graph, sitemap and robots.txt with the preferred origin. Retain search-result noindex. Expose bilingual title and description overrides for the homepage, portfolio, About and each project, and scoped public share photo uploads using the existing public media path.
- Verified Django check, production static collection, migration 0025 forward/reverse/forward, direct admin writes and permissions for public share photo delivery. Chromium passed 16 route, language and viewport combinations and the progress gallery smoke check. Production rollout remains pending.

## GNT-031 · Recovery after a partial SEO deployment

- The production traceback showed the new SEO template tag invoking `SiteSettings.share_image` on a model without the field. The local complete GNT-030 package includes the model, configuration, migration 0025 and templates.
- Render optional share images and SEO descriptions safely when older models or interface copy are present. Use the current request origin if the canonical setting has not reached the deployment.
- Verified Django checks, both languages, all public route families, noindex on internal search, robots/sitemap and admin in mixed and fully upgraded installations. The single cumulative package contains the full GNT-030 release and the GNT-031 compatibility changes. Production rollout remains pending.

## 2026-12-21 — GNT-032 · Reference-based presentation

- Use the supplied About photography for the split opening and approach as optional fallbacks. Add the overview band, published project counts and editable area and delivery totals. Keep the existing About editorial content.
- Add a photo-led, scroll-snap projects carousel with three desktop cards, touch scrolling, arrows and controllable automatic rotation. Reuse the photo cards in the portfolio while preserving search and category links.
- Apply the Meadow detail structure with optional bilingual project specs, alternating editorial sections and the existing purchase, catalogue and gallery controls. Project numbers and sample feature content are not seeded. Keep the current URLs, SEO and shared shell.
- Passed 40 Chromium page/language/viewport combinations and targeted gallery, rotation, no-JavaScript, search and purchase checks. Verified admin writes, Django check, static collection, migration 0026 forward/reverse/forward against existing fixture data and the pre-existing model drift baseline.

## 2026-12-21 — GNT-033 · Reference corrections

- Live markup showed GNT-032 alongside original About defaults and unfilled Meadow editorial sections.
- Remove visible play/pause, repair automatic motion with pointer over projects and keep native scrolling and arrows. Set the home showcase to white, including the saved section color.
- Match the About, project listing and detail layouts more closely. Move supplementary About content into an expandable section and preserve existing SEO. Copy selected reference content into editable CMS fields when the corresponding defaults or Meadow fields are still unused. The three Meadow reference images are labeled as concept illustrations.
- Verified Django check, static collection, migration of existing GNT-032 data, responsive FA/EN rendering, pointer-over autoplay, two galleries, search, purchase dialog and CMS writes. Production rollout remains pending.

## GNT-035 · Project detail and home carousel

- Based the changes on the latest user archive, whose home carousel still used GNT-033. Restored five required editorial WebP assets missing from that archive.
- Remove the legacy story and gallery grid from the shared detail template. Keep distinct main and progress galleries. Projects without published editorial features can render their existing long copy and feature list with the new layout.
- Start the carousel about 1.1 seconds after it is visible. Keep rotation active after pointer interaction and allow movement with two or three cards. Keep keyboard navigation and manual arrows in reduced motion.
- Verified Django, static collection, four project cases in two languages at six widths, automatic movement at four widths, fallback copy, and gallery interactions. New database migrations are not required.

## GNT-036 · Project details and continuous motion

- Refine the project detail view across projects using the supplied Meadow reference, including its light shared header, image and column proportions, information hierarchy, progress bar and feature bands.
- Replace periodic card-by-card autoplay with a continuous scroll at a gentle speed, about 12px/s at the default setting. Repeat the card strip to keep the visual position consistent across loops. Preserve keyboard, arrows, reduced motion and touch.
- Verify bilingual detail views, progress/media and purchase controls, resize widths, continuous movement and wrap, two/three-card rails, and native swipe. The cumulative release includes GNT-035 files and the current changes.

## GNT-037 · Project gallery and About background

- Replace the lower main gallery with one inline photo rail in the project hero. Use the existing cover first, deduplicate it against the main gallery, and keep progress photos in their separate gallery. Include arrows, a counter, photo indicators, native swipe, keyboard navigation and the existing full-photo dialog.
- Display the editable English project name in the Persian hero and as the English title. Use the existing About hero photo as the full-width background. Clarify the bilingual project and About content controls in admin.
- Keep horizontal scrolling and access to the full-size image available without JavaScript.
- Passed Django check and production static collection, 24 Chromium views across six widths in FA and EN, gallery navigation, photo dialog and focus return, native touch, and admin saves with public rendering. Verified the home carousel glides at 12 px/s in both languages and wraps continuously. Verification used local fixture data. This task adds no database migration.

## GNT-038 · Default project body and missing editorial assets

- The user archive contained the GNT-037 shared hero and the old text-only fallback, with no editorial WebP assets. Use the same feature-band renderer for published custom sections and the default sections generated from bilingual project data.
- Build the introduction, specifications and location from recorded copy and facts. Pair the sections with available project photos, keeping construction photos in their gallery. Center sections without a usable image. Existing published custom feature sections retain their content and order.
- Include all five editorial images absent from the source ZIP. If a custom image or collected concept illustration is missing, use a project photo when available and render a balanced text section otherwise.
- Passed Django check and production static collection, 48 Chromium project views at six widths in FA and EN, rendering after creating a project via the admin add form with uploads, bilingual interface label edits, and missing asset fallbacks. This task adds no database migration.

## GNT-039 · Unified project editor

- Remove retired body and CTA inputs from ProjectAdmin. Give new projects and existing projects without sections editable introduction and specifications rows that can be left empty. Existing published sections appear first in the same editor.
- Migration 0028 copies bilingual introductions and feature lists to editable sections for projects whose legacy copy was public. Preserve published section layouts, including Meadow, and retain legacy columns for backup or rollback.
- Read public body text and its SEO fallback from saved sections, with structured facts and location available independently. Seed sample projects through the new model.
- Verified migration on a populated fixture and fresh database, admin add/update and uploads, rendering in both languages, no retired content resurfacing after unpublishing, and unchanged Meadow content.
- Chromium passed 48 public page cases at six widths and both admin forms at 390, 1024, 1440 and 1920 px. Side-by-side bilingual fields now fit the editor width, and the gallery table scrolls inside its panel.

## GNT-040 · Keep project body content in sync with the editor

- Confirmed that public Garnet 22 had only a generated location section, while Lavoo mixed stored sections with the generated location. The supplied ZIP included GNT-039 code and an older SQLite snapshot from migration 0010.
- Render a body section only when it is published and has text, a list, or a usable explicitly selected image. Keep header facts and gallery photos in their existing areas. Supply three empty editor rows for projects without sections and allow an editor-authored location section.
- Migration 0029 keeps project-specific legacy copy and turns off exact unchanged English-only seed sections copied by the previous migration. These sample rows remain editable in admin.
- Tested migration from the ZIP on an isolated copy of its database, the existing editor and new project form, language fallback, publication toggles, missing images and preserved Meadow sections.
- Chromium passed 48 public layout cases in both languages and verified the three blank editor rows on mobile and desktop.

## GNT-041 · Fit project photos and clarify section editing

- Display full photos in the main project gallery and progress previews. Keep the slide frame stable and cap its height for short viewports. Use intrinsic proportions with viewport height limits for project body and About page photos.
- Preserve full-bleed hero backgrounds and consistent listing cards with cover cropping. Use proportional project image previews in admin.
- Make the project section add link and selector easier to identify. Continue supporting the predefined roles and an editor-supplied title through the custom section role.
- Verified 56 public page and viewport combinations in Persian and English, portrait, square, landscape and panorama images, rotation, the enlarged viewer, and admin add and change flows. This task adds no migration.

## GNT-042 · Bilingual admin writing direction

- Set writing direction on the individual Persian and English content widgets. The previous CSS applied English direction to the shared row containing both languages.
- Verified project, section, gallery and site copy controls on mobile and desktop, including newly added rows. Typed and saved Persian mixed with Persian digits and Latin codes, and confirmed the value after reopening the form.
- Bundle the GNT-041 responsive photo changes with the fix. This task adds no migration.

## GNT-043 · Project captions, section headings and gallery framing

- Render a card subtitle from the project use type on the home, portfolio and related cards. Leave it empty when no type is provided. Keep the saved address in the project header.
- Edit section headings in the existing bilingual text fields. The project form now offers blank rows and new free-text sections without a role selector. Existing internal roles and their presentation remain compatible.
- Use the surrounding theme surface behind contained photos. Keep arrows symmetric, give the counter local contrast and snap to the measured slide width. Put the gallery above the copy at tablet widths as well as on phones.
- Verified section saves in both languages, the absence of blank persisted rows, and compatibility of existing sections with the simpler editor. This task adds no migration.
- Verified 48 public page and viewport cases in Persian and English. At capped gallery heights, the track uses the full frame width and image centers and controls remain aligned. Checked the dynamic section editor on mobile and desktop.
