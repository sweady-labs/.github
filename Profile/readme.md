<p><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="tafel-still.webp">
  <img src="tafel.webp" width="100%" alt="An LED board reading sweady labs. It cycles through a ringed planet, a V-model, an agent pipeline, attention arcs between tokens, a context window, a frozen city under northern lights, a wafer being exposed and a house at dusk.">
</picture></p>

A one-person workshop in Germany. I build things to find out how they work, from simulated worlds to the way AI agents and regulated systems get engineered. The board above is modelled on the LED matrix in my hallway. This is what it is showing:

<table>
<tr>
<td width="42%"><img src="weltall.webp" width="100%" alt="Ringed planet with a moon, drawn in LEDs"></td>
<td>

### Space you can fly through

A solar system in the browser, with the planets where they really are tonight. Getting to the Moon takes a proper transfer orbit. After landing, you get out and walk.

`Three.js` `WebGPU` `orbital mechanics`

</td>
</tr>
<tr>
<td><img src="vmodell.webp" width="100%" alt="V-model with requirements on the left turning green as tests on the right prove them, drawn in LEDs"></td>
<td>

### Systems engineering and regulation

Rules are where many requirements start. I like being able to follow one from the regulation through the architecture to the test that proves it, with the model kept as text in Git and reviewed like code.

`MBSE` `SysML v2` `traceability`

</td>
</tr>
<tr>
<td><img src="agenten.webp" width="100%" alt="One coordinator sending work to four agents and a gate checking the results, drawn in LEDs"></td>
<td>

### Agent pipelines

One session plans, several agents build side by side, and fixed checks decide what gets through. Whatever fails goes back. A person signs off at the end.

`Claude Code` `multi-agent` `quality gates`

</td>
</tr>
<tr>
<td><img src="attention.webp" width="100%" alt="Arcs connecting one token to the tokens before it, drawn in LEDs"></td>
<td>

### Language models, opened up

What happens between a prompt and the next word, as 3D scenes you can step through. The numbers in them come from a real GPT-2, not from a drawing.

`transformers` `GPT-2` `local models`

</td>
</tr>
<tr>
<td><img src="kontext.webp" width="100%" alt="A context window filled with coloured blocks between grey ones, drawn in LEDs"></td>
<td>

### Context engineering

A model only knows what is in its window, and the window fills up fast. So the work is in choosing: what goes in, what gets summarised, what stays out.

`context windows` `memory` `skills`

</td>
</tr>
<tr>
<td><img src="eisstadt.webp" width="100%" alt="Snowy city with a TV tower under northern lights, drawn in LEDs"></td>
<td>

### Worlds to wander around in

A frozen city, far in the future. Nothing to fight and no timer, just streets to explore and people to talk to.

`Three.js` `Blender` `Python`

</td>
</tr>
<tr>
<td><img src="chip.webp" width="100%" alt="Wafer being exposed die by die, drawn in LEDs"></td>
<td>

### From sand to chip

Photolithography as one long camera move: quartz goes in, a packaged chip comes out. The whole scene is built by script, not by hand.

`Blender` `Python`

</td>
</tr>
<tr>
<td><img src="zuhause.webp" width="100%" alt="House at dusk with lit rooms and a small server, drawn in LEDs"></td>
<td>

### A house that keeps its data

Dashboards, documents, backups and a hallway mirror, all running on a Raspberry Pi at home instead of in someone else's cloud.

`Raspberry Pi` `Django` `CircuitPython`

</td>
</tr>
</table>

### Take something home

Most of the workshop is private. These two are open:

- **[CircuitpyRGBMatrixS3](https://github.com/sweady-labs/CircuitpyRGBMatrixS3)** runs the real LED matrix: clock, messages, games that play themselves, and a web page to control it from your phone.
- **[JobMatchAI](https://github.com/sweady-labs/JobMatchAI)** is an n8n workflow that drafts a cover letter from your profile and a job posting.

Questions, or building something similar? [Find me on LinkedIn](https://www.linkedin.com/in/enrico-schmidt/).

<sub>The board is 5,120 simulated LEDs, drawn by <a href="../tools/led_tafel.py">one Python script</a>.</sub>
