# Triton IV Model 540 board QC

Use this procedure to review the assembly the user names. Review one assembly at a time and return a report for that assembly. Keep the review read-only unless the user also asks for corrections.

## Identify the board and sources

- Read [AGENTS.md](AGENTS.md) and the [Triton 540 restoration skill](.agents/skills/triton-540-restoration/SKILL.md).
- Open the requested assembly's `<assembly>.md` and `<assembly>_<function>.kicad_sch`. Follow the actual `Sheetfile` reference in [the top sheet](triton_540.kicad_sch) and confirm the assembly number and function. Record any additional sheet instances.
- Locate the original assembly schematic and main chassis wiring in the [Model 540 owner manual](literature/540%20Triton%20Owner%20Manual.pdf). Consult the service description, alignment instructions, adjacent photos, and any accessory installation manual where relevant. Record the drawing identifier or revision, one-based PDF page, and printed page where available. Identify which factory version the KiCad sheet represents. If sources disagree, show the discrepancy and cite both.

## 1. Match the factory schematic layout

Render the factory schematic and current KiCad sheet at readable scales and inspect them side by side. Compare the relative placement and orientation of components, pin and connector locations, wire routing, junctions, labels, and drawing boundaries. Check the dashed-line rectangle for its position, extent, and which components and wires it encloses. Inventory the handwritten notes, including arrows or callouts, and verify their wording, placement, and the circuit features they refer to. Compare legible notes even when only part of the scan is unclear. Record each visible mismatch and cite its location on both drawings. If a feature is absent from the factory drawing, record that explicitly. Mark illegible areas as unverified.

## 2. Match the factory schematic date

Read the date directly from the selected factory schematic and compare it with the date shown on the KiCad sheet. Check the title block and any comment that explicitly identifies the factory drawing date. Record both displayed dates and their locations. Equivalent date formats are fine when the day, month, and year agree. A missing or different factory date is a discrepancy. If the source date is absent, ambiguous, or illegible, mark the comparison unverified and describe what the source shows.

## 3. Verify semiconductor datasheets

Inventory every placed IC, diode, and transistor by reference and factory part number. Account for every reference when parts share an archive and check all placed units for multi-unit parts. For each device, verify that its placed `Datasheet` field resolves from `${KIPRJMOD}/datasheets/...` to a readable local file that covers the actual part and applicable package. Compare the archive entry in [datasheets/README.md](datasheets/README.md) with the file and its SHA-256. Report missing links, bare URLs, broken paths, incorrect parts or packages, and missing or inconsistent archive entries by reference.

## 4. Verify the board README

Review `<assembly>.md` using the board-document requirements in [AGENTS.md](AGENTS.md). Check that it contains all of the following:

- A **How it works** section, or equivalent, that follows the circuit and explains the role of every reference designator.
- **Simulation evidence** that identifies the studies actually run, what they tested, and where the retained results live. Follow links to the relevant files under `spice/studies/<assembly>/` and check the reported results against the retained evidence. Record any claimed run whose evidence is missing.
- **Simulations still to be done** that identify the remaining functional or alignment questions, the proposed method and expected result, and the corresponding bench check. If the board document says no work remains, compare that claim against the documented functions, alignment steps, and retained studies. Flag any evidenced gap.
- **Proposed bench checks** for completed and pending simulations, with setup, board-pin probe points, procedure, and an empty measured-results column for unperformed checks. Verify the link to `bench/<assembly>/README.md` for detailed procedures. Check that proposals are clearly marked and measured claims link to hardware evidence.

Run a read-only Markdown lint check on `<assembly>.md` using markdownlint and the repository's configuration, if present. If there is no project configuration, use the linter defaults and report that choice. Use a version that supports `MD060` and verify whether the effective configuration enables it. Record the tool version, command, configuration, and total diagnostics. Report findings by rule ID and count, with affected line numbers or table and section locations. For repeated findings such as `MD060` table formatting, group the diagnostics while keeping the affected tables identifiable. If the check cannot run or a rule is disabled, record the limitation and mark the affected coverage **Unverified**. Leave auto-fixes off during QC.

## 5. Trace every board pin through the top sheet

1. **Build the factory pin map.** List every board terminal, including power, ground, control, signal, optional, and unused terminals. Trace each one from the board drawing through the original chassis wiring to the actual component terminal, other assembly pin, switch section and contact, supply or return junction, or documented harness endpoint. Record the factory connector pin and wire label or color where shown. Follow off-page continuations, junctions, harnesses, and accessory installation wiring where they affect the connection.
2. **Build the KiCad pin map.** Start at the placed board terminal. Follow the internal wire and hierarchical label to the parent sheet pin, then through the top-sheet wiring to the exact component reference and pin or terminal. Follow any further sheet crossings to their endpoints. Export a fresh netlist from the root schematic and verify actual pin membership. Use the rendered schematic to confirm junctions and drawn wiring where the netlist does not convey the route or branch.
3. **Compare endpoints and branches.** A shared name such as `+12`, `R`, `T`, or `GND` is only a starting point. Identify the factory wire by its source terminal, relevant branch or junction, any intervening switch or component, and the destinations tied to it. Compare those connections with KiCad. Flag a pin tied to the wrong source, branch, switch contact, or return, and check for missing or extra endpoints, unintended shorts between factory branches, and factory ties split across KiCad nets. Check operating states where switching changes the connection. For example, a factory `+12` terminal fed from a particular switch contact must trace to that contact in KiCad. A generic `+12` label leaves that check open.
4. **Record the kind of proof.** If the manual shows physical branch routing that a single electrical net cannot distinguish, record what matches electrically and whether the drawing or harness documentation establishes the branch. Keep documented off-board wiring, KiCad connectivity, and any physically verified wiring distinct. For an open terminal, cite the source that shows it is unused. If a factory or KiCad destination cannot be established, name the missing evidence and mark the trace unverified.

## Report the result

Identify the assembly, the inspected KiCad sheet and board README, and the factory drawing revision and pages. Give each of the five checks a status of **Pass**, **Discrepancy**, or **Unverified**. Use **N/A** only when the evidence shows the item does not apply. Report discrepancies even when other items in the same check remain unverified. A board passes QC when all applicable checks pass.

Include a row for every board terminal. Use as many rows as needed to show switched paths or multiple factory destinations.

| Board terminal | Factory source, branch and destination | KiCad sheet pin, net and destination | Status | Evidence or discrepancy |
| --- | --- | --- | --- | --- |

List every discrepancy with the expected condition, observed condition, and precise source and project locations. List unverified items with the evidence needed to resolve them. Cite significant manual findings by PDF page and printed page, and cite KiCad findings by sheet, reference, and pin. Identify any inference explicitly.

### Numbered action checklist

End the report with a checklist whose items start with explicit, visible action numbers. Write `- [ ] **#1**`, `- [ ] **#2**`, and so on, so the user can say “address #4” or “skip #7.” Give every discrepancy and every unresolved verification step an action number. Use one independently assignable change or verification per item. Include the file and exact location, the requested change or evidence to collect, and how to verify completion. Group repetitive Markdown diagnostics only when the same fix applies, and include the rule ID, count, and affected tables or sections. Refer to dependencies by their `#` numbers. Keep existing action numbers when following up on the same report and assign any new items the next unused numbers. If all checks pass and nothing remains to verify, state that there are no action items.
