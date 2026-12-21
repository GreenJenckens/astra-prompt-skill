# Choose checks for the relevant surface

Use the project's actual tools and test commands when known. A successful edit only confirms that an edit was attempted or applied. Inspect the resulting diff and test the affected behavior. Keep examples of libraries or rendering tools optional unless the project or user requires them.

- Software and regression fixes. Capture reproduction, observed and expected behavior. Verify the original failure and an adjacent working case. For refactors compare behavior against the original fixtures. Use project commands when known.
- Backend and automation. Preserve contracts and permission boundaries. Check malformed inputs, retries and partial failures. For jobs with external effects use a dry run or fixtures where available and verify reruns avoid duplicate effects.
- Websites, apps and design systems. Preserve existing tokens and components. State which features of a reference matter. Trace the main user journey through relevant loading, empty, failure and success states. Verify actual rendering, keyboard focus and content fit on target widths. For mobile include gesture cancellation, back navigation and state restoration where applicable.
- 3D, Blender, WebGL and animation. Carry over specified scale, camera, lighting, movement and output. Compare a cheap preview with the reference before expensive rendering. Check silhouettes from relevant angles and adjacent frames for intersections, sliding and discontinuity. Test interactive scenes on the intended device when known.
- Games. Describe input, state change, feedback, win or failure and restart. Replay a representative loop and check that reset clears stale state. Keep the requested mechanics and leave unspecified engines open.
