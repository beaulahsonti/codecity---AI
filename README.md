# codecity---AI
Final Year BTech Student | Major project | codecity-AI | python | java 
# CodeCity AI | Ultimate

CSE major project: visual software architecture exploration with local static source analysis. No uploaded code is sent to a server, and no input code is executed.

## Quick start
- Open `dist/index.html` in a modern desktop browser (WebGL2 required for 3D). If file URLs are blocked by your browser, run `python -m http.server 8080 --directory dist` and open http://localhost:8080.
- Optional development: Node.js 20+, `npm ci`, `npm run build`, `npm test`.
- Import a ZIP of a repository or select several source files. ZIP retains directory paths. Use the included Python / JavaScript Campus Store demo for a classroom presentation.
- Click a building or a graph node to inspect code, imports, dependents and findings. Simulate change on a module to highlight direct and transitive dependents. Toggle graph, day/night, camera zoom and build replay.
- Export report downloads JSON without source content (filenames, import names, findings and Git metadata are still included).
- Git history: `python tools/git_history.py /path/to/repo > history.json`. Import the generated file, click Highlight on a commit. Purple marks files still in the current snapshot, not reconstructed historical source. At most 100 commits.

## Implementation
- Three.js / WebGL2, OrbitControls, rendered geometric towers, instanced windows and moving dependency particles. Interactive 2D directed graph on browsers without WebGL.
- Python Lezer syntax parser; Babel JS/TS/JSX AST parser; local import resolution. Directed graph edges go from importing module to imported module.
- Estimated complexity = max(1, function count) + recognized decision nodes. This is not exact McCabe control-flow analysis. LOC excludes blank and single-line comment starts, but not all block comments/docstrings.
- Reverse BFS computes shortest dependency distance; Tarjan SCC detects circular groups. Static findings include syntax errors, dynamic evaluation, bare except, debugger and cycles. These are review indicators, not verified security vulnerabilities.
- ZIP: no filesystem extraction or execution; excluded dependency/build directories and traversal paths. 250 supported files max, 1 MB per file, 15 MB source total, 25 MB compressed. Analysis in browser memory, reset on reload.
- Layout is responsive, with reduced-motion preference support.

## Limitations
Supports Python and JS/TS (including JSX/TSX), not every language. Local import resolution is heuristic: package aliases, runtime imports, Python namespace packages, external libraries, implicit dependencies and type inference may be incomplete. Impact is a structural estimate, not actual runtime breakage. No generative AI, authentication, multi-user database, live GitHub integration, project persistence, or security certification. Real Git metadata must be exported from a repository. No GPU or physical mobile browser available in the preview QA environment; WebGL fallback visually inspected in Chromium. Three.js rendering code is bundled but requires verification on WebGL2 hardware. Six automated analysis tests passed. Build replay is current snapshot visualization.

## Source
`src/` UI, parser, city and example; `tests/` automated fixtures; `tools/` Git history exporter; `dist/` self-contained production build. Third-party libraries licensed by their respective authors; see vendor notices.

## City visual redesign
The default city has layered tower geometry, glass-like projected window strips,
illuminated platforms, colored architecture districts and import arcs. The
cinematic orbit control rotates the scene; replay animates module construction.
Without GPU WebGL2, CodeCity now uses an interactive CPU-projected 3D geometry
view, not a flat graph or an image. The separate graph mode remains available.
Both views use the actual parsed source graph. The stylized city is an
architectural visualization, not a photorealistic render. Software rendering
limits visible dependency arcs and window detail to maintain performance.

## Studio release
- Distinct charcoal / warm-metal UI, project folder explorer, responsive
  inspector, real directory districts and a metric-selectable skyline.
- Locate smoothly pans and zooms to a selected source module. Tour visits the
  highest complexity, largest transitive impact and largest source module
  using actual project metrics. Build replay is illustrative, not historical.
- Software projection caches static geometry and composites moving data
  packets separately, with smooth metric transitions and off-screen pause.
  WebGL uses instanced window geometry and pauses when offscreen. No
  performance benchmark or real device GPU test is claimed.
- Baseline comparison imports a second ZIP and compares exact relative paths
  and content. Added/changed modules highlight green; removed modules are
  listed. ZIP layouts should have matching relative paths.
- Nine Node tests passed, including district layout, snapshot comparison and
  tower metric mapping. Chromium preview exercised software city, graph,
  impact simulation, metric selection, and guided tour. Real WebGL hardware
  and physical phone testing remain outstanding.
- Design research: CodeCharta's folder-to-district and adjustable metric
  concepts (https://codecharta.com/docs/visualization/user-controls/map/);
  this implementation and visual identity are independent.

### Glass edition
The interactive Three.js city now uses procedural textured glass shells, reflective environment lighting, district-specific luminous accents, inset platforms, varied tower profiles and animated dependency traffic. The CPU canvas fallback uses a matching blue/violet palette. These are procedural architecture visualizations, not photographic buildings or ray-traced glass. The hosted QA browser ran the software fallback; GPU rendering should be evaluated on target phones and laptops. The code analyzer and existing reports use the same local data.

### Interactive learning mode
Tap any city tower or graph node (or Explain module in the inspector) to open a contextual learning panel. Overview shows origin project, source path, symbols and source-order evidence. Dependencies display resolved imports and incoming import lines. Impact lists shortest reverse-import chains and can highlight the city. Source & findings links to actual source lines and the complexity formula. The Guide explains city controls and metrics. Exact demo files receive authored summaries; unfamiliar or edited files receive parser-derived facts only, not generated semantic claims or an execution trace.
