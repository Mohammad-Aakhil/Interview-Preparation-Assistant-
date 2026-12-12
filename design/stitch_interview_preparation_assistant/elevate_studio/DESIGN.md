```markdown
# Design System Specification: The Cognitive Atelier

## 1. Overview & Creative North Star
**Creative North Star: "The Guided Sanctuary"**

This design system rejects the frantic, cluttered aesthetic of traditional productivity tools. For an Interview Preparation Assistant, the user’s mental state is often one of high anxiety. Our mission is to provide a "Guided Sanctuary"—a digital environment that feels authoritative yet calming, sophisticated yet invisible.

We break the "standard SaaS" template by moving away from rigid boxes and harsh dividers. Instead, we utilize **Editorial Asymmetry** and **Tonal Depth**. By leveraging expansive white space and intentional layering, we create a signature experience where the interface feels like high-end stationery rather than a database. The layout should feel "curated," using exaggerated typography scales to guide the eye through the preparation journey.

---

## 2. Colors & Surface Philosophy

### The "No-Line" Rule
Traditional 1px borders are strictly prohibited for sectioning. We define boundaries through **background color shifts** only. To separate a sidebar from a main content area, use `surface-container-low` (#f2f4f6) against the main `surface` (#f7f9fb). This creates a "soft edge" that reduces cognitive load and feels infinitely more premium.

### Surface Hierarchy & Nesting
Treat the UI as a series of stacked, physical layers. 
- **Base Layer:** `surface` (#f7f9fb)
- **Secondary Logic:** Use `surface-container-lowest` (#ffffff) for the highest-priority content (e.g., the active interview question card).
- **Sub-Navigation/Sidebars:** Use `surface-container-low` (#f2f4f6).
- **Inactive/Deep Backgrounds:** Use `surface-dim` (#d8dadc) for subtle contrast in modal backdrops.

### The "Glass & Gradient" Rule
To inject "soul" into the Indigo palette, use a subtle linear gradient for Primary CTAs: 
*   **From:** `primary` (#3525cd) 
*   **To:** `primary_container` (#4f46e5) at a 135-degree angle.
For floating overlays (like "AI Feedback" toasts), apply **Glassmorphism**: `surface_container_lowest` at 80% opacity with a `20px` backdrop-blur.

---

## 3. Typography
We use **Inter** as a functional workhorse, but we treat it with editorial intent.

*   **Display (lg/md):** Use for "Confidence Scores" or "Time Remaining." These should be tracked slightly tighter (-0.02em) to feel punchy and modern.
*   **Headline (lg/sm):** Reserved for "Interview Modules." These provide the authoritative "voice" of the assistant.
*   **Body (md):** Our primary reading grade. Ensure a line-height of 1.6 for long-form interview tips to maintain readability.
*   **Label (md):** Always uppercase with +0.05em letter spacing when used for categories or metadata (e.g., "MOCK INTERVIEW").

The hierarchy is designed to move the user from **Macro** (Headlines: "Prepare for Google") to **Micro** (Body: "Commonly asked questions...").

---

## 4. Elevation & Depth

### The Layering Principle
Depth is achieved through **Tonal Layering**, not structural lines. 
*   *Correct:* Placing a `surface-container-lowest` card on a `surface-container-low` background. 
*   *Incorrect:* Placing a white card on a white background with a 1px gray border.

### Ambient Shadows
When a component must float (e.g., a dropdown or a floating action button), use **Ambient Shadows**:
- **Color:** `on_surface` (#191c1e) at 4% to 6% opacity.
- **Blur:** Large and diffused (24px to 40px). 
- **Offset:** Y: 8px. This mimics soft studio lighting.

### The "Ghost Border" Fallback
If contrast is legally required for accessibility, use a **Ghost Border**: `outline-variant` (#c7c4d8) at **15% opacity**. It should be felt, not seen.

---

## 5. Components

### Buttons
- **Primary:** Gradient fill (`primary` to `primary_container`), `DEFAULT` roundedness (8px). Text is `on_primary`. 
- **Secondary:** Surface-only. Use `primary_fixed` (#e2dfff) background with `on_primary_fixed_variant` (#3323cc) text. No border.
- **Tertiary:** Pure text with `on_surface_variant` (#464555). Use for "Cancel" or "Skip."

### Input Fields
- **Container:** `surface_container_highest` (#e0e3e5) background. 
- **Active State:** Change background to `surface_container_lowest` (#ffffff) and apply a 2px `primary` bottom-border (no full rings).
- **Rounding:** `sm` (4px) for a sharper, more professional tool-like feel.

### Cards & Lists
- **Strict Rule:** Forbid divider lines. 
- **Separation:** Use `Spacing-8` (2rem) of vertical whitespace or a shift from `surface-container-low` to `surface-container-highest`.
- **Interactivity:** On hover, a card should shift from `surface` to `surface_container_lowest` and gain an Ambient Shadow.

### Pill-Style Tabs
- **Unselected:** `surface_container_high` (#e6e8ea) with `on_surface_variant` text.
- **Selected:** `primary` background with `on_primary` text.
- **Shape:** `full` (9999px) to contrast against the `DEFAULT` (8px) card corners.

---

## 6. Do’s and Don’ts

### Do:
*   **Do** use `Spacing-12` (3rem) for page margins to create an "Editorial" feel.
*   **Do** overlap elements. Let a primary card slightly "bleed" over the sidebar boundary to break the grid.
*   **Do** use `tertiary` (#7e3000) for "Critique" or "Improvement Needed" feedback—it feels more sophisticated than "Warning Yellow."

### Don’t:
*   **Don't** use 100% black (#000000) for text. Use `on_surface` (#191c1e) to keep the "Sanctuary" vibe soft.
*   **Don't** use a standard "card-on-gray-background" layout for everything. Experiment with large, airy typography headers that sit directly on the `surface`.
*   **Don't** use icons without a clear purpose. If an icon is used, it should be the same color as the text it accompanies to maintain a monochromatic, high-end feel.

---

## 7. Signature Layout: The Split-Focus
The "Interview Preparation Assistant" uses a **60/40 Split Layout**:
- **Left (60%):** A high-contrast, `surface_container_lowest` area for deep work (Reading questions, writing responses).
- **Right (40%):** A `surface_container_low` sidebar for "Live Coaching" and "AI Hints." 
- **Result:** This creates a functional hierarchy where the user's focus is naturally pulled to the "Deep Work" area.```