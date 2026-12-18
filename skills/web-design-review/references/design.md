# Art direction and responsive mockups

Let the team see and evaluate the future interface before changing the product. Trace each audit recommendation and owner correction to a state and target. Record whether to keep, rethink, combine, reject, or investigate it, with reasons and affected screens. If there is no audit, work from the brief and current interface. A separate audit is optional.

## 1. Define the intent

Describe the value, mood, and first focal point in one paragraph. Demonstrate the idea through the main action. Identify characteristic proportions, imagery, typography, voice, and behavior. What should stay, improve, or disappear? Which changes would dilute the identity? Study the current system and accepted mockups before inventing patterns.

For the signature surface, sketch six to ten rough directions first, narrow them to three, and refine one. Most of this work is meant to be discarded. Elsewhere, start from the familiar pattern and justify any departure by a user benefit.

Explore three approaches for important problems. A refines the existing element. B recomposes the same capabilities. C introduces an interaction specific to the product. Compare clarity, visual impact, cognitive load, accessibility, cost, and behavior across widths. Name the metric or test that would show the chosen approach works; team preference is not evidence. Show disputed alternatives side by side, choose one, and explain the trade-off.

Before adding a hint, badge, button, divider, or navigation layer, explore order, scale, alignment, rhythm, timing, and feedback. Retain meaningful data, useful grouping, and available actions. Avoid identical cards for different content and generic icons in place of the actual subject.

## 2. Design the page, component, and interaction together

- **Page.** Set the visual entry point, groups, alignment axes, reading width, vertical rhythm, emphasis, and next step. Make the state's primary action the loudest element at every width and tone the rest down. Inspect the initial viewport on a short laptop and phone. For long pages, design the sequence of focal points, transitions, and ending. For working tools, consider useful density and repeated task speed.
- **Component.** Refine internal geometry, baselines, tracking, numeral size, icon proportions, image focal points, materials, borders, shadows, edges, cursors, and states. Show a close-up and the same component in context. Revisit the components themselves after rearranging the layout.
- **Responsive behavior.** Document which elements stretch, stop growing, wrap, or move when space runs out. Specify content priorities, minimum child widths, text wrapping, columns, images, navigation, tables, and panels. Base choices on available container space. Preserve logical reading and tab order. Check intermediate sizes, short windows, zoom, and resizing without state loss.
- **Data.** Use plausible content, real constraints, assets, and available font weights. Check critical cards with and without photos, varying name lengths, amounts, units, overflow, and failure states. Preserve comparisons and header associations in tables. For large datasets, show how to find an item and act on it.
- **Interaction.** Document trigger, outcome, retained context, focus restoration, keyboard, touch, cancellation, retry, deep links, and return. Preserve the agreed task. If the mockup lets users rearrange widgets on the dashboard, moving customization to a settings page changes the workflow. Show dragging, insertion, cancellation, saving, a non-drag alternative, and recovery.
- **Motion.** Show the beginning, transition, and end of the signature interaction. Explain what communicates change, which objects stay connected, timing, easing, interruption, and reduced motion behavior. Avoid forced scrolling, delayed primary content, and effects that disrupt work.
- **System.** Map elements to project components, tokens, variants, and rules. Distinguish page composition, shared component defects, API changes, and product changes. Identify other consumers and compatibility needs. Ask the owner only about genuine choices.

## 3. Show the result and review it again

Create a local gallery of full-size targets and a responsive HTML/CSS prototype or equivalent interactive demonstration. For each changed state, show original and target at equal width and height with the same data. Label rejected versions. Demonstrate intermediate behavior. If a fixed mockup exists at only one size, distinguish the proposed adaptation from the approved reference.

The prototype should open locally, use real layout, and expose the key branches. Walk through it yourself. Label proposals as such. Verify fonts, assets, transitions, buttons, and links. Avoid screenshot backgrounds, block diagrams, or promotional renders as substitutes for actual layouts.

Run a second pass as a critical art director. Review the **entire** gallery beside the originals. What reads in three seconds? Count the elements competing for attention. Is the goal clearer? Look for custom treatments outside the signature surface, extra elements, empty bands, crowding, clipping, awkward wraps, loss of character, and dead ends. What could disappear without losing meaning? Is every width stronger? Revise the actual mockup, update the prototype, and review again. Apply the same process to late additions.

## 4. Handoff

Create a single index in design-plan/ linking the direction, audit decisions, design system and motion, gallery, prototype, validation plan with a metric per S-ID, tasks, dependencies, and disputed choices. For every state include the path, data, constraints, one current target per applicable size, changes from the original, behavior between widths, copy, interaction, unacceptable shortcuts, and separate visual and functional criteria. Prepare the expected inventory before implementation using [the register format](registry.md) or the project's equivalent.

Report five major decisions, the strongest before-and-proposed comparisons, revisions after critique, the signature interaction, implementation order, and outstanding questions for the owner.
